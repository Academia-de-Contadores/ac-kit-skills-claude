#!/usr/bin/env python3
"""Gera e confere o arquivo de importação do Domínio a partir de um leiaute.

O Domínio não tem API aberta (softwares:ONV-12). A IA gera o arquivo e confere
os totais; a contadora importa no Domínio e digita ou exporta os totais de volta.
Este script não fala com o Domínio.

Uso:
  python3 gerar_importacao.py modelo  --leiaute leiautes/COD-slug.md --saida dados.csv
  python3 gerar_importacao.py gerar   --leiaute leiautes/COD-slug.md --dados dados.csv|json \\
        --saida arquivo.txt [--relatorio rel.json]
  python3 gerar_importacao.py aprovar --relatorio rel.json --por "Nome da contadora" --texto "pode importar"
  python3 gerar_importacao.py conferir --relatorio rel.json --dominio totais.csv|json

`modelo` grava uma planilha de exemplo (Tech Fictícia) com as colunas do leiaute.
`gerar` valida cada campo (tipo, tamanho, obrigatório, data e valor). Com qualquer
erro, NÃO grava o arquivo: só o relatório. Leiaute com LACUNA DE FONTE é recusado.
O relatório traz linhas, totais dos campos de valor, erros por linha e o sha256.
`aprovar` guarda quem aprovou o arquivo, quando, o texto e o hash.
`conferir` compara o relatório com os totais do Domínio (OK ou DIVERGE por total e
por quantidade) e recusa se não houver aprovação ou se o arquivo mudou depois dela.
Sai 0 (ok), 1 (erro de dado ou DIVERGE), 2 (recusa: leiaute, entrada ou aprovação).

Regras de dado (colunas da planilha casam com o nome do campo, sem acento/caixa):
  texto  qualquer texto; não pode ter o separador nem quebra de linha
  numero só dígitos
  valor  1234,56 | 1.234,56 | 1234.56; não arredonda (casas a mais é erro); sem negativo
  data   dd/mm/aaaa ou aaaa-mm-dd, saída no Formato do leiaute
Posicional: texto à esquerda com espaços; numero e valor à direita com zeros;
valor sem Formato vai em centavos (sem separador); data com a largura do Tamanho.
Campo opcional vazio: delimitado fica vazio; posicional fica em espaços (texto e
data) ou zeros (numero e valor).

Só biblioteca padrão.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import sys
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from leiaute import QUEBRAS, ler_leiaute, normalizar  # noqa: E402

ENCODING_PADRAO = "utf-8"
QUEBRA_PADRAO = "lf"


class ErroEntrada(Exception):
    pass


# --------------------------------------------------------------------------
# Conversões
# --------------------------------------------------------------------------

def ler_decimal(texto) -> Decimal:
    """Aceita 1234,56 | 1.234,56 | 1234.56 | 1234. Levanta ValueError se não entender."""
    if isinstance(texto, (int, Decimal)) and not isinstance(texto, bool):
        return Decimal(texto)
    if isinstance(texto, float):
        return Decimal(str(texto))
    t = str(texto).strip().replace("R$", "").replace(" ", "")
    if not t:
        raise ValueError("vazio")
    if re.fullmatch(r"-?\d{1,3}(\.\d{3})+(,\d+)?", t):
        t = t.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"-?\d+,\d+", t):
        t = t.replace(",", ".")
    elif not re.fullmatch(r"-?\d+(\.\d+)?", t):
        raise ValueError(f"'{texto}' não é um valor")
    try:
        return Decimal(t)
    except InvalidOperation as e:
        raise ValueError(f"'{texto}' não é um valor") from e


def ler_data(texto) -> date:
    t = str(texto).strip()
    for padrao in ("%d/%m/%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(t[:10] if padrao == "%Y-%m-%d" else t, padrao).date()
        except ValueError:
            continue
    raise ValueError(f"'{texto}' não é data (use dd/mm/aaaa ou aaaa-mm-dd)")


def fmt_decimal(v: Decimal, casas: int) -> str:
    q = Decimal(1).scaleb(-casas)
    return format(v.quantize(q), "f")


# --------------------------------------------------------------------------
# Entrada de dados
# --------------------------------------------------------------------------

def ler_dados(caminho: Path) -> list[dict]:
    caminho = Path(caminho)
    if not caminho.exists():
        raise ErroEntrada(f"não achei o arquivo de dados {caminho}")
    bruto = caminho.read_bytes()
    try:
        texto = bruto.decode("utf-8-sig")
    except UnicodeDecodeError:
        texto = bruto.decode("latin-1")
    if caminho.suffix.lower() == ".json" or texto.lstrip().startswith(("[", "{")):
        try:
            j = json.loads(texto)
        except json.JSONDecodeError as e:
            raise ErroEntrada(f"JSON ilegível: {e}") from e
        if isinstance(j, dict):
            j = j.get("linhas") or j.get("dados") or j.get("registros") or []
        if not isinstance(j, list) or not all(isinstance(x, dict) for x in j):
            raise ErroEntrada("JSON de dados precisa ser uma lista de objetos (ou {\"linhas\": [...]})")
        return j
    amostra = texto[:2000]
    try:
        dialeto = csv.Sniffer().sniff(amostra, delimiters=";,\t|")
        sep = dialeto.delimiter
    except csv.Error:
        sep = ";"
    leitor = csv.DictReader(io.StringIO(texto), delimiter=sep)
    return [dict(l) for l in leitor if any((v or "").strip() for v in l.values() if isinstance(v, str))]


def _indice(campos, linha: dict) -> dict:
    """Mapeia o nome do campo do leiaute para a chave que existe na linha."""
    por_norm = {normalizar(k): k for k in linha.keys() if k is not None}
    return {c["campo"]: por_norm.get(normalizar(c["campo"])) for c in campos}


# --------------------------------------------------------------------------
# Formatação por campo
# --------------------------------------------------------------------------

def formatar_campo(c: dict, bruto, posicional: bool, separador: str | None):
    """Devolve (texto_saida, valor_decimal|None, erro|None)."""
    vazio = bruto is None or str(bruto).strip() == ""
    tam = c["tamanho"]
    tipo = c["tipo"]
    if vazio:
        if c["obrigatorio"]:
            return None, None, "campo obrigatório vazio"
        if not posicional:
            return "", None, None
        return (("0" if tipo in ("numero", "valor") else " ") * (tam or 0)), None, None
    s = str(bruto).strip()
    if tipo == "texto":
        if "\n" in s or "\r" in s:
            return None, None, "texto com quebra de linha"
        if separador and separador in s:
            return None, None, f"texto contém o separador '{separador}'"
        if tam and len(s) > tam:
            return None, None, f"texto com {len(s)} caracteres, tamanho máximo {tam}"
        return (s.ljust(tam) if posicional else s), None, None
    if tipo == "numero":
        if not re.fullmatch(r"\d+", s):
            return None, None, f"'{s}' não é número (só dígitos)"
        if tam and len(s) > tam:
            return None, None, f"número com {len(s)} dígitos, tamanho máximo {tam}"
        return (s.zfill(tam) if posicional else s), None, None
    if tipo == "valor":
        try:
            v = ler_decimal(s)
        except ValueError as e:
            return None, None, f"valor inválido: {e}"
        if v < 0:
            return None, None, "valor negativo: o leiaute não diz como representar"
        fv = c.get("valor") or {"separador": None, "casas": 2}
        casas = fv["casas"]
        if v != v.quantize(Decimal(1).scaleb(-casas)):
            return None, None, f"valor {s} tem mais de {casas} casas decimais (não arredondo)"
        sep = fv["separador"] or ("centavos" if posicional else "virgula")
        if sep == "centavos":
            out = str(int((v * (10 ** casas)).to_integral_value()))
        else:
            out = fmt_decimal(v, casas)
            if sep == "virgula":
                out = out.replace(".", ",")
        if tam and len(out) > tam:
            return None, None, f"valor formatado '{out}' tem {len(out)} caracteres, tamanho máximo {tam}"
        if separador and separador in out:
            return None, None, f"valor formatado '{out}' contém o separador '{separador}'"
        return (out.zfill(tam) if posicional else out), v, None
    if tipo == "data":
        try:
            d = ler_data(s)
        except ValueError as e:
            return None, None, str(e)
        padrao = c.get("data_padrao") or "%d/%m/%Y"
        out = d.strftime(padrao)
        if tam and len(out) != tam and (posicional or len(out) > tam):
            return None, None, f"data formatada '{out}' não cabe no tamanho {tam}"
        return out, None, None
    return None, None, "tipo do campo desconhecido"


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_arquivo(p: Path) -> str:
    return sha256_bytes(Path(p).read_bytes())


# --------------------------------------------------------------------------
# modelo
# --------------------------------------------------------------------------

def _exemplo(c: dict, n: int) -> str:
    nome = normalizar(c["campo"])
    tam = c["tamanho"] or 20
    tipo = c["tipo"]
    if tipo == "data":
        return ["01/11/2026", "30/11/2026"][n]
    if tipo == "valor":
        casas = (c.get("valor") or {}).get("casas", 2)
        base = [Decimal("1500.00"), Decimal("2350.50")][n]
        txt = fmt_decimal(base, casas).replace(".", ",")
        return txt if len(txt) <= tam else "1,00"
    if tipo == "numero":
        v = str([1, 2][n])
        if "cnpj" in nome:
            v = "11222333000100"
        elif "cpf" in nome:
            v = "00000000191"
        return v if len(v) <= tam else v[-tam:]
    if "cnpj" in nome:
        v = "11.222.333/0001-00"
        return v if len(v) <= tam else "11222333000100"
    if "cpf" in nome:
        return "000.000.000-00" if tam >= 14 else "00000000000"
    if any(k in nome for k in ("razao", "empresa", "nome", "cliente", "fornecedor")):
        return "Tech Fictícia Ltda"[:tam]
    if "historico" in nome or "descri" in nome:
        return ["Receita de serviços", "Recibo de serviço"][n][:tam]
    return ["EXEMPLO", "EXEMPLO2"][n][:tam]


def cmd_modelo(a) -> int:
    spec = ler_leiaute(Path(a.leiaute))
    if not spec["campos"]:
        print(json.dumps({"erro": "leiaute sem campos legíveis", "falta": spec["falta"]}, ensure_ascii=False))
        return 2
    cab = [c["campo"] for c in spec["campos"]]
    linhas = [[_exemplo(c, n) for c in spec["campos"]] for n in (0, 1)]
    saida = Path(a.saida)
    saida.parent.mkdir(parents=True, exist_ok=True)
    if saida.suffix.lower() == ".json":
        saida.write_text(json.dumps([dict(zip(cab, l)) for l in linhas], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    else:
        with saida.open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f, delimiter=";")
            w.writerow(cab)
            w.writerows(linhas)
    aviso = []
    if not spec["utilizavel"]:
        aviso = ["leiaute ainda não utilizável: " + "; ".join(spec["motivos_nao_utilizavel"])]
    print(json.dumps({"modelo": str(saida), "colunas": cab, "linhas_exemplo": 2, "avisos": aviso,
                      "nota": "dados de exemplo da Tech Fictícia; apague e preencha com os do cliente"},
                     ensure_ascii=False, indent=2))
    return 0


# --------------------------------------------------------------------------
# gerar
# --------------------------------------------------------------------------

def _agora() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def gerar(spec: dict, linhas: list[dict]) -> dict:
    """Valida e monta o conteúdo. Devolve {erros, avisos, texto, totais, quantidade}."""
    arq = spec["arquivo"]
    formato = arq["formato"]
    posicional = formato == "txt_posicional"
    sep = arq["separador"] if not posicional else None
    campos = spec["campos"]
    erros, avisos = [], list(spec["avisos"])
    totais = {c["campo"]: Decimal(0) for c in campos if c["tipo"] == "valor"}
    saida_linhas = []
    colunas_vistas = set()
    if linhas:
        idx0 = _indice(campos, linhas[0])
        for c in campos:
            if idx0[c["campo"]] is None:
                if c["obrigatorio"]:
                    erros.append({"linha": None, "campo": c["campo"], "erro": "coluna obrigatória ausente nos dados"})
                else:
                    avisos.append(f"coluna opcional '{c['campo']}' ausente nos dados: saiu vazia")
        extras = [k for k in linhas[0].keys() if k is not None and normalizar(k) not in {normalizar(c["campo"]) for c in campos}]
        if extras:
            avisos.append("colunas dos dados ignoradas (não estão no leiaute): " + ", ".join(map(str, extras)))
    for n, linha in enumerate(linhas, start=1):
        idx = _indice(campos, linha)
        partes = []
        for c in campos:
            chave = idx[c["campo"]]
            if chave is None and c["obrigatorio"] and linhas:
                partes.append("")
                continue  # erro de coluna já registrado uma vez
            texto, v, erro = formatar_campo(c, linha.get(chave) if chave is not None else None, posicional, sep)
            if erro:
                erros.append({"linha": n, "campo": c["campo"], "erro": erro})
                partes.append("")
                continue
            if v is not None:
                totais[c["campo"]] += v
            partes.append(texto)
        saida_linhas.append(("" if posicional else sep).join(partes))
    if not linhas:
        erros.append({"linha": None, "campo": None, "erro": "nenhuma linha de dados"})
    cab = None
    if not posicional and arq.get("cabecalho") is None and formato == "csv":
        cab = True
    elif arq.get("cabecalho"):
        cab = True
    if cab and not posicional:
        saida_linhas.insert(0, sep.join(c["campo"] for c in campos))
    return {"erros": erros, "avisos": avisos, "linhas_saida": saida_linhas, "totais": totais,
            "quantidade": len(linhas), "cabecalho": bool(cab and not posicional)}


def cmd_gerar(a) -> int:
    spec = ler_leiaute(Path(a.leiaute))
    saida = Path(a.saida)
    rel_path = Path(a.relatorio) if a.relatorio else saida.with_name(saida.name + ".relatorio.json")
    rel = {
        "leiaute": spec["leiaute"], "codigo_pop": spec["codigo"], "dados": str(a.dados),
        "saida_prevista": str(saida), "gerado_em": _agora(),
    }

    def fim(status, codigo, **extra):
        rel.update(extra)
        rel["status"] = status
        rel_path.parent.mkdir(parents=True, exist_ok=True)
        rel_path.write_text(json.dumps(rel, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({"status": status, "relatorio": str(rel_path), "arquivo": rel.get("arquivo"),
                          "quantidade": rel.get("quantidade"), "totais": rel.get("totais"),
                          "erros": rel.get("erros", [])[:20], "recusa": rel.get("recusa")},
                         ensure_ascii=False, indent=2))
        return codigo

    if not spec["utilizavel"]:
        return fim("recusado", 2, recusa=spec["motivos_nao_utilizavel"], arquivo=None, erros=[], avisos=spec["avisos"])
    try:
        linhas = ler_dados(Path(a.dados))
    except ErroEntrada as e:
        return fim("recusado", 2, recusa=[str(e)], arquivo=None, erros=[], avisos=[])
    r = gerar(spec, linhas)
    arq = spec["arquivo"]
    avisos = r["avisos"]
    enc = arq["encoding"]
    if not enc:
        enc = ENCODING_PADRAO
        avisos.append(f"leiaute não diz o encoding: usei {enc}; confirme antes de importar")
    quebra = arq["quebra_linha"]
    if not quebra:
        quebra = QUEBRA_PADRAO
        avisos.append("leiaute não diz a quebra de linha: usei LF; confirme antes de importar")
    if arq["formato"] in ("txt_delimitado", "csv") and arq.get("cabecalho") is None and arq["formato"] != "csv":
        avisos.append("leiaute não diz se há linha de cabeçalho: gerei sem cabeçalho")
    if arq["formato"] == "csv" and arq.get("cabecalho") is None:
        avisos.append("leiaute não diz se há linha de cabeçalho: gerei com cabeçalho")
    if not arq.get("extensao"):
        avisos.append("leiaute não diz a extensão do arquivo")
    elif saida.suffix.lstrip(".").lower() != arq["extensao"].lower():
        avisos.append(f"extensão da saída ({saida.suffix or 'nenhuma'}) difere da do leiaute (.{arq['extensao']})")
    totais = {k: fmt_decimal(v, (next(c for c in spec["campos"] if c["campo"] == k).get("valor") or {"casas": 2})["casas"])
              for k, v in r["totais"].items()}
    base = dict(quantidade=r["quantidade"], totais=totais, erros=r["erros"], avisos=avisos,
                encoding=enc, quebra_linha=quebra)
    if r["erros"]:
        return fim("erro", 1, arquivo=None, **base)
    if not all(_cabe(l, enc) for l in r["linhas_saida"]):
        base["erros"] = [{"linha": None, "campo": None, "erro": f"há caractere que o encoding {enc} não representa"}]
        return fim("erro", 1, arquivo=None, **base)
    conteudo = (QUEBRAS[quebra].join(r["linhas_saida"]) + QUEBRAS[quebra]).encode(enc)
    saida.parent.mkdir(parents=True, exist_ok=True)
    saida.write_bytes(conteudo)
    return fim("ok", 0, arquivo={"caminho": str(saida), "sha256": sha256_bytes(conteudo), "bytes": len(conteudo),
                                 "linhas_no_arquivo": len(r["linhas_saida"]),
                                 "cabecalho": r["cabecalho"]}, **base)


def _cabe(texto: str, enc: str) -> bool:
    try:
        texto.encode(enc)
        return True
    except UnicodeEncodeError:
        return False


# --------------------------------------------------------------------------
# aprovar e conferir
# --------------------------------------------------------------------------

def _ler_relatorio(caminho: str) -> dict:
    p = Path(caminho)
    if not p.exists():
        raise ErroEntrada(f"não achei o relatório {p}")
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise ErroEntrada(f"relatório ilegível: {e}") from e


def cmd_aprovar(a) -> int:
    try:
        rel = _ler_relatorio(a.relatorio)
    except ErroEntrada as e:
        print(json.dumps({"erro": str(e)}, ensure_ascii=False))
        return 2
    if rel.get("status") != "ok" or not rel.get("arquivo"):
        print(json.dumps({"erro": "só se aprova relatório de arquivo gerado sem erro"}, ensure_ascii=False))
        return 2
    if not a.por.strip() or not a.texto.strip():
        print(json.dumps({"erro": "informe --por e --texto (as palavras da contadora)"}, ensure_ascii=False))
        return 2
    caminho = Path(rel["arquivo"]["caminho"])
    if caminho.exists() and sha256_arquivo(caminho) != rel["arquivo"]["sha256"]:
        print(json.dumps({"erro": "o arquivo mudou depois do relatório; gere de novo"}, ensure_ascii=False))
        return 2
    rel["aprovacao"] = {"por": a.por.strip(), "em": _agora(), "texto": a.texto.strip(),
                        "sha256": rel["arquivo"]["sha256"]}
    Path(a.relatorio).write_text(json.dumps(rel, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"aprovado": True, **rel["aprovacao"]}, ensure_ascii=False, indent=2))
    return 0


CHAVES_QTD = ("quantidade", "linhas", "registros", "qtd", "total de linhas", "total de registros")


def ler_totais_dominio(caminho: Path) -> tuple[dict, int | None]:
    """Lê os totais do Domínio. Devolve ({campo_normalizado: Decimal}, quantidade|None)."""
    caminho = Path(caminho)
    if not caminho.exists():
        raise ErroEntrada(f"não achei o arquivo do Domínio {caminho}")
    texto = caminho.read_bytes().decode("utf-8-sig", errors="replace")
    pares: dict[str, object] = {}
    if caminho.suffix.lower() == ".json" or texto.lstrip().startswith(("{", "[")):
        try:
            j = json.loads(texto)
        except json.JSONDecodeError as e:
            raise ErroEntrada(f"JSON do Domínio ilegível: {e}") from e
        if isinstance(j, list):
            for it in j:
                if isinstance(it, dict) and len(it) >= 2:
                    k, v = list(it.items())[:2]
                    pares[normalizar(it.get("campo", it.get("item", k)))] = it.get("valor", v)
        elif isinstance(j, dict):
            plano = dict(j)
            if isinstance(j.get("totais"), dict):
                plano = {**{k: v for k, v in j.items() if k != "totais"}, **j["totais"]}
            for k, v in plano.items():
                pares[normalizar(k)] = v
    else:
        sep = ";" if texto.count(";") >= texto.count(",") else ","
        linhas = list(csv.reader(io.StringIO(texto), delimiter=sep))
        if len(linhas) >= 2 and len(linhas[0]) > 2:  # cabeçalho + uma linha
            for k, v in zip(linhas[0], linhas[1]):
                pares[normalizar(k)] = v
        else:
            for l in linhas:
                if len(l) >= 2 and normalizar(l[0]) not in ("campo", "item", "total"):
                    pares[normalizar(l[0])] = l[1]
    qtd = None
    totais = {}
    for k, v in pares.items():
        if k in CHAVES_QTD:
            try:
                qtd = int(str(v).strip())
            except ValueError as e:
                raise ErroEntrada(f"quantidade do Domínio inválida: {v}") from e
        else:
            try:
                totais[k] = ler_decimal(v)
            except ValueError:
                continue
    return totais, qtd


def cmd_conferir(a) -> int:
    try:
        rel = _ler_relatorio(a.relatorio)
        dom, qtd_dom = ler_totais_dominio(Path(a.dominio))
    except ErroEntrada as e:
        print(json.dumps({"erro": str(e)}, ensure_ascii=False))
        return 2
    recusas = []
    if rel.get("status") != "ok":
        recusas.append("relatório de arquivo com erro ou recusado: não há o que conferir")
    ap = rel.get("aprovacao")
    if not ap:
        recusas.append("sem aprovação da contadora no relatório (rode aprovar antes de importar)")
    elif rel.get("arquivo") and ap.get("sha256") != rel["arquivo"].get("sha256"):
        recusas.append("o conteúdo mudou depois da aprovação")
    if rel.get("arquivo") and Path(rel["arquivo"]["caminho"]).exists():
        if sha256_arquivo(Path(rel["arquivo"]["caminho"])) != rel["arquivo"]["sha256"]:
            recusas.append("o arquivo no disco não bate com o sha256 do relatório")
    if recusas:
        print(json.dumps({"resultado": "RECUSADO", "motivos": recusas}, ensure_ascii=False, indent=2))
        return 2
    itens = []
    q = rel["quantidade"]
    if qtd_dom is None:
        itens.append({"item": "quantidade", "gerado": q, "dominio": None, "situacao": "DIVERGE",
                      "motivo": "o Domínio não informou a quantidade"})
    else:
        itens.append({"item": "quantidade", "gerado": q, "dominio": qtd_dom,
                      "situacao": "OK" if qtd_dom == q else "DIVERGE"})
    for campo, total in rel["totais"].items():
        gerado = Decimal(total)
        d = dom.get(normalizar(campo))
        if d is None:
            itens.append({"item": campo, "gerado": total, "dominio": None, "situacao": "DIVERGE",
                          "motivo": "o Domínio não informou este total"})
        else:
            dif = d - gerado
            itens.append({"item": campo, "gerado": total, "dominio": format(d, "f"),
                          "diferenca": format(dif, "f"), "situacao": "OK" if dif == 0 else "DIVERGE"})
    resultado = "OK" if all(i["situacao"] == "OK" for i in itens) else "DIVERGE"
    saida = {"resultado": resultado, "leiaute": rel.get("leiaute"), "itens": itens,
             "arquivo_sha256": (rel.get("arquivo") or {}).get("sha256"), "aprovado_por": ap.get("por"),
             "conferido_em": _agora()}
    print(json.dumps(saida, ensure_ascii=False, indent=2))
    return 0 if resultado == "OK" else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Gera e confere arquivo de importação do Domínio.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("modelo")
    p.add_argument("--leiaute", required=True)
    p.add_argument("--saida", required=True)
    p = sub.add_parser("gerar")
    p.add_argument("--leiaute", required=True)
    p.add_argument("--dados", required=True)
    p.add_argument("--saida", required=True)
    p.add_argument("--relatorio")
    p = sub.add_parser("aprovar")
    p.add_argument("--relatorio", required=True)
    p.add_argument("--por", required=True)
    p.add_argument("--texto", required=True)
    p = sub.add_parser("conferir")
    p.add_argument("--relatorio", required=True)
    p.add_argument("--dominio", required=True)
    a = ap.parse_args(argv)
    if a.cmd != "modelo" and not Path(a.leiaute if a.cmd == "gerar" else a.relatorio).exists():
        print(json.dumps({"erro": "arquivo não encontrado"}, ensure_ascii=False))
        return 2
    if a.cmd == "modelo" and not Path(a.leiaute).exists():
        print(json.dumps({"erro": f"não achei {a.leiaute}"}, ensure_ascii=False))
        return 2
    return {"modelo": cmd_modelo, "gerar": cmd_gerar, "aprovar": cmd_aprovar, "conferir": cmd_conferir}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
