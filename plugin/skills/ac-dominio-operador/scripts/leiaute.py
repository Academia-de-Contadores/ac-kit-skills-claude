#!/usr/bin/env python3
"""Lê o leiaute de importação do Domínio (leiautes/<COD>-<slug>.md) e devolve a especificação.

O leiaute é um arquivo Markdown escrito pela equipe: frontmatter com `arquivo:`
(formato, separador, extensao, encoding, quebra_linha, cabecalho) e `importacao:`
(menu do Domínio), mais uma tabela de campos
`| Ordem | Campo | Tipo | Tamanho | Obrigatório | Formato | De onde vem |`.
A leitura é tolerante: cabeçalho com ou sem acento, maiúsculas, colunas extras e
frontmatter ausente não quebram. O que falta aparece em `falta` e em `problemas`.

Leiaute com o texto "LACUNA DE FONTE" volta com `utilizavel: false`: o gerador
recusa. O script não inventa campo, tamanho nem menu do Domínio.

Uso:
  python3 leiaute.py ler <leiaute.md> [--saida spec.json]
  python3 leiaute.py validar <leiaute.md ou pasta> [--estrito]

`ler` imprime a especificação em JSON (sai 0 se utilizável, 3 se não).
`validar` lista problemas por arquivo; sai 1 se houver erro de estrutura (com
--estrito, também quando houver leiaute com LACUNA) e 0 caso contrário.

Valores aceitos:
  arquivo.formato   txt_delimitado | txt_posicional | csv | xml_lote
  Tipo              texto | numero | valor | data
  Tamanho           "10" (máximo ou largura) ou "15,2" (15 no total, 2 casas)
  Obrigatório       sim | não
  Formato (data)    padrão com dd, mm, aaaa (ex.: dd/mm/aaaa, ddmmaaaa, aaaa-mm-dd)
  Formato (valor)   virgula | ponto | centavos | "N casas" (padrão: 2 casas)

Só biblioteca padrão.
"""
from __future__ import annotations

import argparse
import codecs
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pacote_entrega import ErroYaml, ler_yaml, separar_frontmatter  # noqa: E402

FORMATOS = ("txt_delimitado", "txt_posicional", "csv", "xml_lote")
TIPOS = ("texto", "numero", "valor", "data")
QUEBRAS = {"lf": "\n", "crlf": "\r\n", "cr": "\r"}
SINAL_LACUNA = "lacuna de fonte"

# Nomes de coluna aceitos (já normalizados) para cada coluna da tabela.
COLUNAS = {
    "ordem": ("ordem", "n", "no", "num", "numero", "seq", "sequencia", "posicao"),
    "campo": ("campo", "nome", "nome do campo"),
    "tipo": ("tipo", "tipo de dado"),
    "tamanho": ("tamanho", "tam", "largura", "comprimento"),
    "obrigatorio": ("obrigatorio", "obrig", "obrigatoriedade", "obg"),
    "formato": ("formato", "mascara", "picture"),
    "de_onde_vem": ("de onde vem", "origem", "fonte", "de onde"),
}
SIM = {"sim", "s", "x", "obrigatorio", "obrigatoria", "true", "1", "y", "yes"}
NAO = {"nao", "n", "", "-", "opcional", "false", "0", "no", "facultativo"}
TIPO_ALIAS = {
    "texto": "texto", "string": "texto", "alfa": "texto", "alfanumerico": "texto", "caractere": "texto",
    "char": "texto", "x": "texto",
    "numero": "numero", "numerico": "numero", "inteiro": "numero", "int": "numero", "n": "numero",
    "valor": "valor", "decimal": "valor", "moeda": "valor", "monetario": "valor", "dinheiro": "valor",
    "data": "data", "date": "data",
}
FORMATO_ALIAS = {
    "delimitado": "txt_delimitado", "txt_delimitado": "txt_delimitado", "txt delimitado": "txt_delimitado",
    "posicional": "txt_posicional", "txt_posicional": "txt_posicional", "txt posicional": "txt_posicional",
    "csv": "csv", "xml_lote": "xml_lote", "xml lote": "xml_lote", "xml": "xml_lote",
}


def normalizar(texto) -> str:
    """Minúsculas, sem acento, espaços e `_` viram um espaço só."""
    t = unicodedata.normalize("NFKD", str(texto if texto is not None else ""))
    t = "".join(c for c in t if not unicodedata.combining(c)).lower()
    t = re.sub(r"[\s_]+", " ", t)
    return t.strip(" *`")


def _celulas(linha: str) -> list[str]:
    linha = linha.strip()
    if linha.startswith("|"):
        linha = linha[1:]
    if linha.endswith("|"):
        linha = linha[:-1]
    # `\|` dentro da célula não separa coluna.
    partes = re.split(r"(?<!\\)\|", linha)
    return [p.replace("\\|", "|").strip().strip("`").strip() for p in partes]


def _eh_separador(linha: str) -> bool:
    return bool(re.match(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$", linha))


def _mapa_colunas(cabecalho: list[str]) -> dict[str, int]:
    mapa: dict[str, int] = {}
    for i, c in enumerate(cabecalho):
        n = normalizar(c)
        for chave, nomes in COLUNAS.items():
            if chave not in mapa and n in nomes:
                mapa[chave] = i
                break
        else:
            for chave, nomes in COLUNAS.items():
                if chave not in mapa and any(n.startswith(x + " ") for x in nomes if len(x) > 3):
                    mapa[chave] = i
                    break
    return mapa


def achar_tabelas(corpo: str) -> list[tuple[dict[str, int], list[list[str]]]]:
    """Todas as tabelas Markdown cujo cabeçalho tem pelo menos Campo e Tipo."""
    linhas = corpo.splitlines()
    achadas = []
    i = 0
    while i < len(linhas):
        if "|" in linhas[i] and i + 1 < len(linhas) and _eh_separador(linhas[i + 1]):
            mapa = _mapa_colunas(_celulas(linhas[i]))
            j = i + 2
            corpo_tab = []
            while j < len(linhas) and "|" in linhas[j] and linhas[j].strip():
                corpo_tab.append(_celulas(linhas[j]))
                j += 1
            if "campo" in mapa and "tipo" in mapa:
                achadas.append((mapa, corpo_tab))
            i = j
        else:
            i += 1
    return achadas


def _celula(linha: list[str], mapa: dict[str, int], chave: str) -> str:
    i = mapa.get(chave)
    if i is None or i >= len(linha):
        return ""
    v = linha[i].strip()
    return "" if normalizar(v) in ("—", "-", "n/a", "nao se aplica") and chave != "obrigatorio" else v


def ler_tamanho(texto: str):
    """Devolve (largura|None, casas|None, erro|None)."""
    t = (texto or "").strip()
    if not t or t in ("-", "—"):
        return None, None, None
    m = re.fullmatch(r"(\d+)\s*(?:[,.]\s*(\d+))?", t)
    if not m:
        return None, None, f"tamanho '{texto}' não é um número (use 10 ou 15,2)"
    largura = int(m.group(1))
    casas = int(m.group(2)) if m.group(2) is not None else None
    if largura <= 0:
        return None, None, f"tamanho '{texto}' precisa ser maior que zero"
    return largura, casas, None


def interpretar_formato_valor(formato: str, casas_tamanho) -> dict:
    """{'separador': 'virgula'|'ponto'|'centavos'|None, 'casas': int, 'reconhecido': bool}."""
    n = normalizar(formato)
    sep = None
    if "centavo" in n or "sem separador" in n or "sem virgula" in n:
        sep = "centavos"
    elif "ponto" in n:
        sep = "ponto"
    elif "virgula" in n:
        sep = "virgula"
    casas = casas_tamanho
    m = re.search(r"(\d+)\s*casa", n)
    if m:
        casas = int(m.group(1))
    reconhecido = bool(sep or m or not n)
    return {"separador": sep, "casas": 2 if casas is None else casas, "reconhecido": reconhecido}


TOKENS_DATA = (("aaaa", "%Y"), ("yyyy", "%Y"), ("dd", "%d"), ("mm", "%m"), ("aa", "%y"), ("yy", "%y"))


def interpretar_formato_data(formato: str):
    """Devolve o padrão strftime ou None se não reconhecer (ex.: dd/mm/aaaa -> %d/%m/%Y)."""
    n = normalizar(formato)
    if not n:
        return None
    padrao = n
    for tok, sub in TOKENS_DATA:
        padrao = padrao.replace(tok, sub)
    if "%d" in padrao or "%m" in padrao:
        if "%Y" in padrao or "%y" in padrao:
            resto = re.sub(r"%[dmYy]", "", padrao)
            if re.fullmatch(r"[^a-z0-9%]*", resto):
                return padrao
    return None


def _ler_arquivo_meta(fm) -> tuple[dict, dict, list[str]]:
    avisos = []
    arq = fm.get("arquivo") if isinstance(fm, dict) else None
    imp = fm.get("importacao") if isinstance(fm, dict) else None
    if isinstance(arq, str):
        arq = {"formato": arq}
    if not isinstance(arq, dict):
        arq = {}
    if not isinstance(imp, dict):
        imp = {"menu": imp} if isinstance(imp, str) and imp else {}
    return arq, imp, avisos


def _bool_texto(valor):
    if isinstance(valor, bool):
        return valor
    n = normalizar(valor)
    if n in SIM:
        return True
    if n in NAO and n != "":
        return False
    return None


def ler_leiaute(caminho: Path) -> dict:
    """Lê um leiautes/*.md e devolve a especificação. Nunca levanta por conteúdo ruim."""
    caminho = Path(caminho)
    texto = caminho.read_text(encoding="utf-8", errors="replace")
    nome = caminho.stem
    m = re.match(r"^([A-Za-z]{2,4}-\d{1,3})(?:-(.*))?$", nome)
    codigo = m.group(1).upper() if m else None
    slug = (m.group(2) if m and m.group(2) else nome)
    problemas: list[str] = []
    avisos: list[str] = []
    falta: list[str] = []

    yaml_txt, corpo = separar_frontmatter(texto.replace("\r\n", "\n"))
    fm: dict = {}
    if yaml_txt is None:
        avisos.append("sem frontmatter: formato, separador e encoding não informados")
    else:
        try:
            lido = ler_yaml(yaml_txt)
            fm = lido if isinstance(lido, dict) else {}
        except ErroYaml as erro:
            problemas.append(f"frontmatter ilegível: {erro}")
    arq, imp, _ = _ler_arquivo_meta(fm)

    formato_bruto = arq.get("formato")
    formato = FORMATO_ALIAS.get(normalizar(formato_bruto)) if formato_bruto else None
    if not formato_bruto:
        falta.append("arquivo.formato")
    elif not formato:
        problemas.append(f"arquivo.formato '{formato_bruto}' desconhecido (use {', '.join(FORMATOS)})")
    separador = arq.get("separador")
    if isinstance(separador, str) and normalizar(separador) in ("tab", "tabulacao"):
        separador = "\t"
    if isinstance(separador, str) and normalizar(separador) in ("pipe", "barra vertical"):
        separador = "|"
    if isinstance(separador, str) and normalizar(separador) in ("ponto e virgula", "ponto-e-virgula"):
        separador = ";"
    if isinstance(separador, str) and normalizar(separador) == "virgula":
        separador = ","
    if separador is not None and not (isinstance(separador, str) and len(separador) == 1):
        problemas.append("arquivo.separador precisa ser um caractere só")
        separador = None
    if formato in ("txt_delimitado", "csv") and not separador:
        if formato == "csv":
            avisos.append("csv sem separador no leiaute: usei ';'")
            separador = ";"
        else:
            falta.append("arquivo.separador")
    encoding = arq.get("encoding")
    if encoding:
        try:
            codecs.lookup(str(encoding))
        except LookupError:
            problemas.append(f"arquivo.encoding '{encoding}' desconhecido")
            encoding = None
    quebra_bruta = arq.get("quebra_linha") or arq.get("quebra") or arq.get("fim_de_linha")
    quebra = None
    if quebra_bruta:
        quebra = normalizar(quebra_bruta).replace(" ", "")
        if quebra not in QUEBRAS:
            problemas.append(f"arquivo.quebra_linha '{quebra_bruta}' desconhecida (use lf, crlf ou cr)")
            quebra = None
    cabecalho = _bool_texto(arq.get("cabecalho")) if "cabecalho" in arq else None
    extensao = str(arq.get("extensao") or "").lstrip(".") or None

    tabelas = achar_tabelas(corpo)
    campos = []
    if not tabelas:
        falta.append("tabela de campos (Ordem, Campo, Tipo, Tamanho, Obrigatório, Formato, De onde vem)")
    else:
        if len(tabelas) > 1:
            avisos.append(f"{len(tabelas)} tabelas de campos no arquivo: usei só a primeira")
        mapa, linhas = tabelas[0]
        for faltante in ("ordem", "tamanho", "obrigatorio", "formato", "de_onde_vem"):
            if faltante not in mapa:
                avisos.append(f"tabela sem a coluna '{faltante}'")
        for k, lin in enumerate(linhas, start=1):
            campo = _celula(lin, mapa, "campo")
            if not campo:
                continue
            ordem_txt = _celula(lin, mapa, "ordem")
            try:
                ordem = int(re.sub(r"\D", "", ordem_txt)) if re.search(r"\d", ordem_txt) else k
            except ValueError:
                ordem = k
            tipo_bruto = _celula(lin, mapa, "tipo")
            tipo = TIPO_ALIAS.get(normalizar(tipo_bruto))
            if not tipo:
                problemas.append(f"campo '{campo}': tipo '{tipo_bruto}' desconhecido (use {', '.join(TIPOS)})")
            largura, casas, erro_tam = ler_tamanho(_celula(lin, mapa, "tamanho"))
            if erro_tam:
                problemas.append(f"campo '{campo}': {erro_tam}")
            obr_txt = _celula(lin, mapa, "obrigatorio")
            n_obr = normalizar(obr_txt)
            if n_obr in SIM:
                obrigatorio = True
            elif n_obr in NAO:
                obrigatorio = False
            else:
                obrigatorio = False
                avisos.append(f"campo '{campo}': obrigatório '{obr_txt}' não entendido; tratei como não")
            formato_campo = _celula(lin, mapa, "formato")
            item = {
                "ordem": ordem, "campo": campo, "tipo": tipo, "tamanho": largura, "casas": casas,
                "obrigatorio": obrigatorio, "formato": formato_campo or None,
                "de_onde_vem": _celula(lin, mapa, "de_onde_vem") or None,
            }
            if tipo == "valor":
                fv = interpretar_formato_valor(formato_campo, casas)
                item["valor"] = fv
                if not fv["reconhecido"]:
                    avisos.append(f"campo '{campo}': formato de valor '{formato_campo}' não reconhecido; usei padrão")
            if tipo == "data":
                padrao = interpretar_formato_data(formato_campo)
                item["data_padrao"] = padrao
                if not padrao:
                    avisos.append(f"campo '{campo}': formato de data '{formato_campo}' não reconhecido; usei dd/mm/aaaa")
            campos.append(item)
        ordens = [c["ordem"] for c in campos]
        if campos and sorted(ordens) != list(range(1, len(campos) + 1)):
            problemas.append(f"coluna Ordem precisa ir de 1 a {len(campos)} sem repetir (veio {ordens})")
        nomes = [normalizar(c["campo"]) for c in campos]
        for dup in sorted({n for n in nomes if nomes.count(n) > 1}):
            problemas.append(f"campo repetido: '{dup}'")
        campos.sort(key=lambda c: c["ordem"])
        if not campos:
            falta.append("campos na tabela")

    if formato == "txt_posicional":
        sem = [c["campo"] for c in campos if not c["tamanho"]]
        if sem:
            problemas.append(f"leiaute posicional exige Tamanho em todo campo; faltam: {', '.join(sem)}")

    lacunas = []
    if SINAL_LACUNA in normalizar(texto):
        for ln in texto.splitlines():
            if SINAL_LACUNA in normalizar(ln):
                lacunas.append(ln.strip().lstrip("#>-* ").strip()[:200])
    motivos_nao = []
    if lacunas:
        motivos_nao.append("leiaute marcado com LACUNA DE FONTE: sem fonte oficial, o gerador recusa")
    if formato == "xml_lote":
        motivos_nao.append("formato xml_lote não é gerado aqui (use organizar_xml.py para NF-e e NFS-e)")
    if falta:
        motivos_nao.append("falta: " + "; ".join(falta))
    erros_estrutura = [p for p in problemas]
    if erros_estrutura:
        motivos_nao.append("problemas de estrutura (veja `problemas`)")
    spec = {
        "leiaute": caminho.name,
        "codigo": codigo,
        "slug": slug,
        "arquivo": {
            "formato": formato, "separador": separador, "extensao": extensao, "encoding": encoding,
            "quebra_linha": quebra, "cabecalho": cabecalho,
        },
        "importacao": imp,
        "campos": campos,
        "largura_total": sum(c["tamanho"] or 0 for c in campos) if formato == "txt_posicional" else None,
        "lacunas": lacunas,
        "falta": falta,
        "problemas": problemas,
        "avisos": avisos,
        "utilizavel": not motivos_nao,
        "motivos_nao_utilizavel": motivos_nao,
    }
    return spec


def listar_leiautes(alvo: Path) -> list[Path]:
    alvo = Path(alvo)
    if alvo.is_dir():
        return sorted(p for p in alvo.glob("*.md") if p.stem.upper() not in ("README", "INDEX"))
    return [alvo]


def validar_alvo(alvo: Path) -> dict:
    arquivos = listar_leiautes(alvo)
    itens = []
    for p in arquivos:
        spec = ler_leiaute(p)
        status = "ok"
        if spec["problemas"] or (spec["falta"] and not spec["lacunas"]):
            status = "erro"
        elif spec["lacunas"]:
            status = "lacuna"
        elif spec["motivos_nao_utilizavel"]:
            status = "nao_utilizavel"
        avisos = list(spec["avisos"])
        if status == "nao_utilizavel" and spec["arquivo"]["formato"] == "xml_lote" and len(spec["motivos_nao_utilizavel"]) == 1:
            # Lote de XML é leiaute válido: quem monta é o organizar_xml.py, não o gerar_importacao.py.
            status = "ok"
            avisos.append("lote de XML: monte com organizar_xml.py (gerar_importacao.py não gera xml_lote)")
        itens.append({
            "leiaute": spec["leiaute"], "status": status, "utilizavel": spec["utilizavel"],
            "campos": len(spec["campos"]), "problemas": spec["problemas"], "falta": spec["falta"],
            "lacunas": spec["lacunas"], "avisos": avisos,
            "motivos_nao_utilizavel": spec["motivos_nao_utilizavel"],
        })
    return {
        "alvo": str(alvo),
        "total": len(itens),
        "ok": sum(1 for i in itens if i["status"] == "ok"),
        "com_erro": sum(1 for i in itens if i["status"] == "erro"),
        "com_lacuna": sum(1 for i in itens if i["status"] == "lacuna"),
        "leiautes": itens,
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Lê e valida leiautes de importação do Domínio.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("ler", help="especificação em JSON")
    p.add_argument("leiaute")
    p.add_argument("--saida")
    p = sub.add_parser("validar", help="aponta problemas num leiaute ou numa pasta")
    p.add_argument("alvo")
    p.add_argument("--estrito", action="store_true", help="LACUNA também vira falha")
    a = ap.parse_args(argv)
    alvo = Path(a.leiaute if a.cmd == "ler" else a.alvo)
    if not alvo.exists():
        print(json.dumps({"erro": f"não achei {alvo}"}, ensure_ascii=False))
        return 2
    if a.cmd == "ler":
        spec = ler_leiaute(alvo)
        texto = json.dumps(spec, ensure_ascii=False, indent=2)
        if a.saida:
            Path(a.saida).write_text(texto + "\n", encoding="utf-8")
        print(texto)
        return 0 if spec["utilizavel"] else 3
    rel = validar_alvo(alvo)
    print(json.dumps(rel, ensure_ascii=False, indent=2))
    if rel["com_erro"] or (a.estrito and rel["com_lacuna"]):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
