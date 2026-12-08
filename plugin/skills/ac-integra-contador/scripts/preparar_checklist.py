#!/usr/bin/env python3
"""Modo "preparar" da ac-integra-contador: a IA prepara, a contadora faz no portal da RFB, a IA confere.

Vale até a AC decidir a tarefa T02 (ligar o modo api). Nenhum login, senha, token
ou certificado passa por aqui. Só biblioteca padrão.

Fluxo:
  1. montar     lê o checklist do POP, preenche com o cadastro do cliente e os dados do mês,
                lista as pendências e escreve o roteiro que a contadora segue no portal.
  2. aprovar    guarda o ok da contadora com hash do conteúdo. Sem ele, ou se o conteúdo
                mudou depois dele, registrar e a API recusam.
  3. registrar  lê o recibo ou a guia que a contadora gerou e confere os campos lidos
                (número, valor, vencimento, período, CNPJ) contra o preparado. DIVERGE
                vira pendência.
  4. relatorio  mostra a situação e o que falta.

Uso:
  modelo     --saida dados.json [--formato json|csv] [--tipo dados|notas]
  montar     --checklist checklists/FIS-36.md --cliente Clientes/x/cliente.json --competencia 2026-11
             [--dados dados.json] --saida preparo.json [--md preparo.md] [--refazer]
  aprovar    --preparo preparo.json --por "Nome da contadora" --texto "pode transmitir"
  registrar  --preparo preparo.json --arquivo recibo.pdf --campos campos-lidos.json
  relatorio  --preparo preparo.json [--saida relatorio.md]

Dados do mês (--dados): JSON com um objeto, ou CSV com as colunas chave,valor. Uma lista de
notas (CSV com numero_nota e valor, ou "notas" no JSON) vira receita_bruta_mes pela soma.
Campos lidos do recibo ou da guia (--campos): numero_recibo, valor, vencimento,
linha_digitavel, periodo, cnpj.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import sys
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pacote_entrega import ErroYaml, ler_yaml, separar_frontmatter  # noqa: E402
import cliente as cadastro  # noqa: E402

VERSAO = 1
HASH_CAMPOS = ("versao", "pop", "checklist", "cliente", "competencia", "dados", "esperado", "integra", "passos")
CHAVES_VALOR = ("valor_apurado", "valor_guia", "valor_total", "valor")
CHAVES_VENCIMENTO = ("vencimento", "data_vencimento")
GATILHOS = ("transmit", "emit", "gere a guia", "gerar a guia", "gere guia", "gerar guia", "pagar", "pague",
            "protocol", "enviar", "envie", "finalize", "finalizar", "assine", "assinar")
PLACEHOLDER = re.compile(r"\{\{\s*([\w.]+)\s*\}\}|\{\s*([\w.]+)\s*\}")


class ErroPreparo(Exception):
    pass


# ---------------------------------------------------------------- utilidades

def agora(texto: str | None = None) -> str:
    return texto or datetime.now().astimezone().isoformat(timespec="seconds")


def so_digitos(texto) -> str:
    return re.sub(r"\D", "", str(texto or ""))


def sha256_arquivo(caminho) -> str:
    return hashlib.sha256(Path(caminho).read_bytes()).hexdigest()


def ler_json(caminho) -> dict:
    try:
        return json.loads(Path(caminho).read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ErroPreparo(f"arquivo não encontrado: {caminho}")
    except json.JSONDecodeError as erro:
        raise ErroPreparo(f"JSON inválido em {caminho}: {erro}")


def gravar_json(caminho, dados) -> None:
    Path(caminho).write_text(json.dumps(dados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def para_decimal(valor) -> Decimal | None:
    """Aceita 1234.56, "1234.56" e "1.234,56". Devolve None se não for número."""
    if valor is None or isinstance(valor, bool):
        return None
    if isinstance(valor, (int, float, Decimal)):
        return Decimal(str(valor))
    texto = str(valor).strip().replace("R$", "").replace(" ", "")
    if not texto:
        return None
    if "," in texto:
        texto = texto.replace(".", "").replace(",", ".")
    try:
        return Decimal(texto)
    except InvalidOperation:
        return None


def formatar_brl(valor: Decimal) -> str:
    inteiro, _, frac = f"{valor.quantize(Decimal('0.01')):f}".partition(".")
    sinal = "-" if inteiro.startswith("-") else ""
    inteiro = inteiro.lstrip("-")
    partes = []
    while len(inteiro) > 3:
        partes.insert(0, inteiro[-3:])
        inteiro = inteiro[:-3]
    partes.insert(0, inteiro)
    return f"{sinal}{'.'.join(partes)},{frac}"


def normalizar_competencia(texto) -> str | None:
    t = str(texto or "").strip()
    m = re.fullmatch(r"(\d{4})[-/]?(\d{2})", t)
    if m:
        ano, mes = m.groups()
    else:
        m = re.fullmatch(r"(\d{2})[-/](\d{4})", t)
        if not m:
            return None
        mes, ano = m.groups()
    return f"{ano}-{mes}" if 1 <= int(mes) <= 12 else None


def normalizar_data(texto) -> str | None:
    t = str(texto or "").strip()
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", t)
    if m:
        return t
    m = re.fullmatch(r"(\d{2})/(\d{2})/(\d{4})", t)
    if m:
        d, mm, a = m.groups()
        return f"{a}-{mm}-{d}"
    return None


# ---------------------------------------------------------------- checklist

def ler_checklist(caminho) -> tuple[dict, list[dict]]:
    """Devolve (frontmatter, passos). Passo: ordem, texto, detalhes."""
    arq = Path(caminho)
    if not arq.exists():
        raise ErroPreparo(f"checklist não encontrado: {caminho}")
    texto = arq.read_text(encoding="utf-8")
    bruto, corpo = separar_frontmatter(texto)
    meta: dict = {}
    if bruto is not None:
        try:
            lido = ler_yaml(bruto) or {}
        except ErroYaml as erro:
            raise ErroPreparo(f"frontmatter do checklist com erro: {erro}")
        meta = lido if isinstance(lido, dict) else {}
    passos: list[dict] = []
    for linha in corpo.splitlines():
        m = re.match(r"^\s{0,3}(\d+)[.)]\s+(.+?)\s*$", linha)
        if m:
            passos.append({"ordem": len(passos) + 1, "texto": m.group(2), "detalhes": []})
            continue
        if not passos or not linha.strip():
            continue
        if re.match(r"^\s+[-*]\s+", linha):
            passos[-1]["detalhes"].append(re.sub(r"^\s+[-*]\s+", "", linha).strip())
        elif linha.startswith((" ", "\t")) and not linha.lstrip().startswith(("#", "|")):
            passos[-1]["texto"] += " " + linha.strip()
    if not passos:
        raise ErroPreparo(f"o checklist {arq.name} não tem passos numerados (1. ..., 2. ...)")
    return meta, passos


def ler_integra(meta: dict) -> dict | None:
    bloco = meta.get("integra")
    if not isinstance(bloco, dict):
        return None
    saida = {
        "id_sistema": bloco.get("id_sistema") or bloco.get("idSistema"),
        "id_servico": bloco.get("id_servico") or bloco.get("idServico"),
    }
    for chave in ("tipo", "versao"):
        if bloco.get(chave):
            saida[chave] = bloco[chave]
    return saida if (saida["id_sistema"] or saida["id_servico"]) else None


def eh_gate(texto: str) -> bool:
    t = texto.lower()
    return any(g in t for g in GATILHOS)


# ---------------------------------------------------------------- dados do mês

def ler_dados(caminho) -> dict:
    """JSON (objeto) ou CSV chave,valor. Lista de notas vira receita_bruta_mes pela soma."""
    if not caminho:
        return {}
    arq = Path(caminho)
    if not arq.exists():
        raise ErroPreparo(f"arquivo de dados não encontrado: {caminho}")
    texto = arq.read_text(encoding="utf-8-sig")
    if arq.suffix.lower() == ".csv":
        dados = _ler_csv(texto)
    else:
        try:
            dados = json.loads(texto)
        except json.JSONDecodeError as erro:
            raise ErroPreparo(f"JSON inválido em {caminho}: {erro}")
        if not isinstance(dados, dict):
            raise ErroPreparo("o arquivo de dados precisa ser um objeto JSON (chave: valor)")
    dados = {k: v for k, v in dados.items() if not str(k).startswith("_")}
    notas = dados.get("notas")
    if isinstance(notas, list) and notas and "receita_bruta_mes" not in dados:
        total = Decimal("0")
        for n in notas:
            v = para_decimal(n.get("valor") if isinstance(n, dict) else None)
            if v is None:
                raise ErroPreparo("uma nota da lista está sem valor numérico")
            total += v
        dados["receita_bruta_mes"] = f"{total:.2f}"
        dados["receita_bruta_mes_origem"] = f"soma de {len(notas)} notas (script)"
    return dados


def _ler_csv(texto: str) -> dict:
    linhas = [l for l in csv.reader(io.StringIO(texto), delimiter=";" if texto.count(";") > texto.count(",") else ",")
              if any(c.strip() for c in l)]
    if not linhas:
        return {}
    cab = [c.strip().lower() for c in linhas[0]]
    if "valor" in cab and ("numero_nota" in cab or "numero" in cab):
        i = cab.index("valor")
        notas = [{"valor": l[i]} for l in linhas[1:] if len(l) > i and l[i].strip()]
        return {"notas": notas}
    inicio = 1 if cab[0] in ("chave", "campo") else 0
    return {l[0].strip(): l[1].strip() for l in linhas[inicio:] if len(l) >= 2 and l[0].strip()}


# ---------------------------------------------------------------- montar

def buscar(chave: str, ctx: dict):
    """Resolve cliente.x, dados.x, competencia e nomes soltos. Devolve (valor, origem) ou (None, None)."""
    if chave.startswith("cliente."):
        atual = ctx["cliente"]
        for parte in chave.split(".")[1:]:
            if not isinstance(atual, dict) or parte not in atual:
                return None, None
            atual = atual[parte]
        return (atual, chave) if atual not in (None, "", []) else (None, None)
    if chave.startswith("dados."):
        valor = ctx["dados"].get(chave[6:])
        return (valor, chave) if valor not in (None, "") else (None, None)
    derivados = {
        "competencia": ctx["competencia"],
        "competencia_br": f"{ctx['competencia'][5:]}/{ctx['competencia'][:4]}",
        "competencia_mes": ctx["competencia"][5:],
        "competencia_ano": ctx["competencia"][:4],
    }
    if chave in derivados:
        return derivados[chave], "competencia"
    if chave in ctx["cliente"] and ctx["cliente"][chave] not in (None, "", []):
        return ctx["cliente"][chave], f"cliente.{chave}"
    if chave in ctx["dados"] and ctx["dados"][chave] not in (None, ""):
        return ctx["dados"][chave], f"dados.{chave}"
    return None, None


def formatar_valor(chave: str, valor) -> str:
    nome = chave.split(".")[-1]
    if nome.startswith(("valor", "receita", "total", "saldo", "multa", "juros")):
        d = para_decimal(valor)
        if d is not None:
            return f"R$ {formatar_brl(d)}"
    return str(valor)


def preencher(texto: str, ctx: dict) -> tuple[str, list[str], list[str]]:
    faltam: list[str] = []
    origens: list[str] = []

    def troca(m):
        chave = m.group(1) or m.group(2)
        valor, origem = buscar(chave, ctx)
        if valor is None:
            faltam.append(chave)
            return m.group(0)
        origens.append(origem)
        return formatar_valor(chave, valor)

    return PLACEHOLDER.sub(troca, texto), faltam, origens


def montar(checklist, cliente_json, competencia, dados_json=None, agora_txt=None) -> dict:
    comp = normalizar_competencia(competencia)
    if not comp:
        raise ErroPreparo(f"competência inválida: {competencia} (use AAAA-MM)")
    cli = ler_json(cliente_json)
    meta, passos = ler_checklist(checklist)
    dados = ler_dados(dados_json)
    ctx = {"cliente": cli, "dados": dados, "competencia": comp}
    pendencias: list[dict] = []

    def pend(tipo, texto):
        if not any(p["texto"] == texto for p in pendencias):
            pendencias.append({"id": f"p{len(pendencias) + 1}", "tipo": tipo, "texto": texto, "aberta": True})

    for erro in cadastro.validar_cliente(cli):
        pend("cadastro", f"Cadastro do cliente: {erro}. Corrija o cliente.json e monte de novo.")
    cnpj = so_digitos(cli.get("cnpj"))
    if len(cnpj) != 14:
        pend("cadastro", "CNPJ do cliente ausente ou sem 14 dígitos no cliente.json.")

    saida_passos = []
    for p in passos:
        texto, faltam, origens = preencher(p["texto"], ctx)
        detalhes = []
        for d in p["detalhes"]:
            dt, f2, o2 = preencher(d, ctx)
            detalhes.append(dt)
            faltam += f2
            origens += o2
        for chave in dict.fromkeys(faltam):
            pend("dado", f"Falta o dado '{chave}' (passo {p['ordem']}). Peça à contadora e rode "
                         f"'preparar_checklist.py modelo' para ela ver um exemplo preenchido.")
        saida_passos.append({"ordem": p["ordem"], "texto": texto, "detalhes": detalhes,
                             "ato_externo": eh_gate(texto), "origem_dados": sorted(set(origens))})

    esperado = {"cnpj": cnpj, "periodo": comp, "valor": None, "vencimento": None}
    for chave in CHAVES_VALOR:
        d = para_decimal(dados.get(chave))
        if d is not None:
            esperado["valor"] = f"{d:.2f}"
            break
    for chave in CHAVES_VENCIMENTO:
        v = normalizar_data(dados.get(chave))
        if v:
            esperado["vencimento"] = v
            break

    integra = ler_integra(meta)
    if integra is not None and isinstance(dados.get("integra_dados"), dict):
        integra["dados"] = dados["integra_dados"]
    arq = Path(checklist)
    pop = meta.get("pop") or meta.get("codigo")
    if not pop:
        m = re.match(r"(FIS-\d+|[A-Z]{2,4}-\d+)", arq.stem)
        pop = m.group(1) if m else arq.stem
    return {
        "versao": VERSAO,
        "gerado_em": agora(agora_txt),
        "modo": "preparar",
        "pop": pop,
        "checklist": {"arquivo": arq.name, "sha256": sha256_arquivo(arq)},
        "cliente": {"id": cli.get("id"), "razao_social": cli.get("razao_social"),
                    "cnpj": cli.get("cnpj"), "regime": cli.get("regime")},
        "competencia": comp,
        "dados": dados,
        "esperado": esperado,
        "integra": integra,
        "passos": saida_passos,
        "pendencias": pendencias,
        "aprovacao": None,
        "registros": [],
    }


def roteiro_md(p: dict) -> str:
    c = p["cliente"]
    exp = p["esperado"]
    abertas = [x for x in p["pendencias"] if x["aberta"]]
    linhas = [f"# Roteiro {p['pop']}: {c.get('razao_social')} ({p['competencia']})", ""]
    linhas.append(f"Situação: {situacao(p)}")
    linhas += ["", "## Antes de abrir o portal",
               "- Você entra no portal da Receita com certificado ou gov.br. Eu não peço nem vejo senha, token ou certificado.",
               "- Captcha, dois fatores, erro ou tela diferente do passo: pare e me chame."]
    if abertas:
        linhas += ["", f"## Pendências ({len(abertas)})"] + [f"- {x['texto']}" for x in abertas]
    linhas += ["", "## Roteiro"]
    for s in p["passos"]:
        marca = " (ATO EXTERNO: só depois do meu 'aprovar' e do seu ok)" if s["ato_externo"] else ""
        linhas.append(f"{s['ordem']}. [ ] {s['texto']}{marca}")
        linhas += [f"   - {d}" for d in s["detalhes"]]
    linhas += ["", "## Confira na tela antes de confirmar",
               f"- CNPJ: {c.get('cnpj')}",
               f"- Período de apuração: {p['competencia'][5:]}/{p['competencia'][:4]}"]
    if exp.get("valor"):
        linhas.append(f"- Valor: R$ {formatar_brl(Decimal(exp['valor']))}")
    if exp.get("vencimento"):
        a, m, d = exp["vencimento"].split("-")
        linhas.append(f"- Vencimento: {d}/{m}/{a}")
    linhas += ["", "## Ao terminar",
               "- Abra o PDF do recibo (declaração) ou da guia e me mande o arquivo.",
               "- Eu leio número, valor, vencimento, período e CNPJ e confiro com este preparo.",
               "- Se alguma coisa não bater, eu abro uma pendência e você decide."]
    if p.get("integra"):
        i = p["integra"]
        linhas += ["", f"Serviço do Integra Contador deste POP (modo api, desligado até a T02): "
                       f"{i.get('id_sistema')} / {i.get('id_servico')}"]
    return "\n".join(linhas) + "\n"


# ---------------------------------------------------------------- aprovação

def hash_conteudo(p: dict) -> str:
    base = {k: p.get(k) for k in HASH_CAMPOS}
    texto = json.dumps(base, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()


def verificar_aprovacao(p: dict) -> tuple[bool, str]:
    ap = p.get("aprovacao")
    if not ap:
        return False, "sem aprovação da contadora: rode 'preparar_checklist.py aprovar'"
    if ap.get("hash") != hash_conteudo(p):
        return False, "o conteúdo mudou depois da aprovação: monte de novo e peça um novo ok"
    return True, "aprovado"


def carregar_preparo(caminho) -> dict:
    p = ler_json(caminho)
    if p.get("modo") != "preparar" or "passos" not in p:
        raise ErroPreparo(f"{caminho} não é um preparo.json desta skill")
    return p


def aprovar(p: dict, por: str, texto: str, agora_txt=None) -> dict:
    if not (por or "").strip() or not (texto or "").strip():
        raise ErroPreparo("aprovar pede --por (quem aprova) e --texto (o que a contadora escreveu)")
    abertas = [x for x in p["pendencias"] if x["aberta"]]
    if abertas:
        raise ErroPreparo(f"há {len(abertas)} pendência(s) aberta(s); resolva e monte de novo antes de aprovar: "
                          + "; ".join(x["texto"] for x in abertas))
    p["aprovacao"] = {"por": por.strip(), "quando": agora(agora_txt), "texto": texto.strip(),
                      "hash": hash_conteudo(p)}
    return p


# ---------------------------------------------------------------- registrar

ALIASES = {"competencia": "periodo", "valor_total": "valor", "valor_documento": "valor",
           "data_vencimento": "vencimento", "numero": "numero_recibo", "recibo": "numero_recibo"}


def conferir_campos(p: dict, campos: dict) -> list[dict]:
    lidos = {}
    for k, v in campos.items():
        lidos[ALIASES.get(k, k)] = v
    exp = p["esperado"]
    resultado: list[dict] = []

    def add(campo, situacao, esperado=None, lido=None, nota=""):
        resultado.append({"campo": campo, "situacao": situacao, "esperado": esperado, "lido": lido, "nota": nota})

    def vazio(v):
        return v is None or str(v).strip() == ""

    # CNPJ
    if exp.get("cnpj"):
        if vazio(lidos.get("cnpj")):
            add("cnpj", "NAO_LIDO", exp["cnpj"], None, "leia o CNPJ no documento")
        else:
            lido = so_digitos(lidos["cnpj"])
            add("cnpj", "OK" if lido == exp["cnpj"] else "DIVERGE", exp["cnpj"], lido)
    # período
    if vazio(lidos.get("periodo")):
        add("periodo", "NAO_LIDO", exp["periodo"], None, "leia o período de apuração no documento")
    else:
        lido = normalizar_competencia(lidos["periodo"])
        add("periodo", "OK" if lido == exp["periodo"] else "DIVERGE", exp["periodo"], lido or str(lidos["periodo"]))
    # valor
    if exp.get("valor") is None:
        d = para_decimal(lidos.get("valor"))
        add("valor", "NAO_CONFERIDO", None, f"{d:.2f}" if d is not None else None,
            "o preparo não tem valor de referência; a contadora confere o valor na tela")
    elif vazio(lidos.get("valor")):
        add("valor", "NAO_LIDO", exp["valor"], None, "leia o valor no documento")
    else:
        d = para_decimal(lidos["valor"])
        if d is None:
            add("valor", "DIVERGE", exp["valor"], str(lidos["valor"]), "valor lido não é número")
        else:
            add("valor", "OK" if d == Decimal(exp["valor"]) else "DIVERGE", exp["valor"], f"{d:.2f}")
    # vencimento (só se o preparo trouxe)
    if exp.get("vencimento"):
        if vazio(lidos.get("vencimento")):
            add("vencimento", "NAO_LIDO", exp["vencimento"], None, "leia o vencimento no documento")
        else:
            lido = normalizar_data(lidos["vencimento"])
            add("vencimento", "OK" if lido == exp["vencimento"] else "DIVERGE", exp["vencimento"],
                lido or str(lidos["vencimento"]))
    # identificador do documento
    ident = [k for k in ("numero_recibo", "linha_digitavel") if not vazio(lidos.get(k))]
    if ident:
        for k in ident:
            add(k, "REGISTRADO", None, str(lidos[k]))
    else:
        add("identificador", "NAO_LIDO", None, None, "falta o número do recibo ou a linha digitável")
    return resultado


def registrar(p: dict, arquivo, campos: dict, agora_txt=None) -> dict:
    ok, motivo = verificar_aprovacao(p)
    if not ok:
        raise ErroPreparo(f"registrar recusado: {motivo}")
    arq = Path(arquivo)
    if not arq.exists():
        raise ErroPreparo(f"arquivo não encontrado: {arquivo}")
    conferencia = conferir_campos(p, campos)
    diverge = [c for c in conferencia if c["situacao"] == "DIVERGE"]
    faltando = [c for c in conferencia if c["situacao"] == "NAO_LIDO"]
    if diverge:
        situacao_reg = "DIVERGE"
    elif faltando:
        situacao_reg = "INCOMPLETO"
    else:
        situacao_reg = "OK"
    registro = {
        "arquivo": arq.name,
        "sha256": sha256_arquivo(arq),
        "bytes": arq.stat().st_size,
        "registrado_em": agora(agora_txt),
        "campos_lidos": campos,
        "conferencia": conferencia,
        "situacao": situacao_reg,
    }
    p["registros"].append(registro)
    for c in diverge:
        p["pendencias"].append({
            "id": f"p{len(p['pendencias']) + 1}", "tipo": "registro", "aberta": True,
            "texto": f"DIVERGE em {c['campo']} no arquivo {arq.name}: preparado {c['esperado']}, lido {c['lido']}. "
                     "A contadora decide: corrigir no portal e gerar de novo, ou ajustar o preparo e pedir novo ok."})
    for c in faltando:
        p["pendencias"].append({
            "id": f"p{len(p['pendencias']) + 1}", "tipo": "registro", "aberta": True,
            "texto": f"Campo {c['campo']} não lido em {arq.name}: {c['nota']}."})
    return p


# ---------------------------------------------------------------- relatório

def situacao(p: dict) -> str:
    abertas = [x for x in p["pendencias"] if x["aberta"]]
    regs = p.get("registros") or []
    if abertas and not p.get("aprovacao"):
        return f"BLOQUEADO: {len(abertas)} pendência(s) antes do ok"
    ok, _ = verificar_aprovacao(p)
    if not p.get("aprovacao"):
        return "AGUARDANDO OK DA CONTADORA (aprovar)"
    if not ok:
        return "APROVAÇÃO INVÁLIDA: o conteúdo mudou depois do ok"
    if not regs:
        return "APROVADO: aguardando a contadora transmitir ou gerar a guia e mandar o PDF"
    if abertas:
        return f"COM PENDÊNCIA: {len(abertas)} aberta(s) depois do registro"
    return "CONFERIDO: documento registrado e batendo com o preparo"


def relatorio(p: dict) -> str:
    c = p["cliente"]
    ok, motivo = verificar_aprovacao(p)
    linhas = [f"Relatório {p['pop']} | {c.get('razao_social')} | {p['competencia']}",
              f"Situação: {situacao(p)}"]
    ap = p.get("aprovacao")
    linhas.append(f"Aprovação: {ap['por']} em {ap['quando']} ({motivo})" if ap else "Aprovação: nenhuma")
    abertas = [x for x in p["pendencias"] if x["aberta"]]
    linhas.append(f"Pendências abertas: {len(abertas)}")
    linhas += [f"  - {x['texto']}" for x in abertas]
    linhas.append(f"Documentos registrados: {len(p.get('registros') or [])}")
    for r in p.get("registros") or []:
        linhas.append(f"  - {r['arquivo']} ({r['situacao']}) sha256 {r['sha256'][:12]}")
        for cf in r["conferencia"]:
            linhas.append(f"      {cf['campo']}: {cf['situacao']}"
                          + (f" (preparado {cf['esperado']}, lido {cf['lido']})" if cf["situacao"] == "DIVERGE" else ""))
    return "\n".join(linhas) + "\n"


# ---------------------------------------------------------------- modelo

MODELO_DADOS = {
    "_comentario": "Exemplo da Tech Fictícia Ltda. Troque pelos dados do cliente do mês. Não há dado real aqui.",
    "receita_bruta_mes": "18500.00",
    "sem_movimento": False,
    "valor_apurado": "1295.00",
    "vencimento": "2026-12-20",
    "origem_dos_dados": "planilha de faturamento do mês enviada pelo cliente",
}
MODELO_NOTAS = [
    ("numero_nota", "data_emissao", "tomador", "valor"),
    ("101", "2026-11-05", "Cliente Fictício A", "7500.00"),
    ("102", "2026-11-12", "Cliente Fictício B", "6000.00"),
    ("103", "2026-11-26", "Cliente Fictício C", "5000.00"),
]


def gerar_modelo(formato: str, tipo: str) -> str:
    if tipo == "notas":
        if formato == "json":
            cab = MODELO_NOTAS[0]
            notas = [dict(zip(cab, l)) for l in MODELO_NOTAS[1:]]
            return json.dumps({"_comentario": "Exemplo fictício de notas do mês", "notas": notas},
                              ensure_ascii=False, indent=2) + "\n"
        buf = io.StringIO()
        csv.writer(buf, lineterminator="\n").writerows(MODELO_NOTAS)
        return buf.getvalue()
    if formato == "json":
        return json.dumps(MODELO_DADOS, ensure_ascii=False, indent=2) + "\n"
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(("chave", "valor"))
    for k, v in MODELO_DADOS.items():
        if not k.startswith("_"):
            w.writerow((k, str(v).lower() if isinstance(v, bool) else v))
    return buf.getvalue()


# ---------------------------------------------------------------- CLI

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Modo preparar da ac-integra-contador")
    sub = ap.add_subparsers(dest="cmd", required=True)

    m = sub.add_parser("montar", help="monta o preparo e o roteiro a partir do checklist")
    m.add_argument("--checklist", required=True)
    m.add_argument("--cliente", required=True)
    m.add_argument("--competencia", required=True)
    m.add_argument("--dados")
    m.add_argument("--saida", required=True)
    m.add_argument("--md")
    m.add_argument("--refazer", action="store_true", help="refaz um preparo que já tem aprovação (apaga o ok)")
    m.add_argument("--agora", help=argparse.SUPPRESS)

    a = sub.add_parser("aprovar", help="guarda o ok da contadora com hash")
    a.add_argument("--preparo", required=True)
    a.add_argument("--por", required=True)
    a.add_argument("--texto", required=True)
    a.add_argument("--agora", help=argparse.SUPPRESS)

    r = sub.add_parser("registrar", help="confere o recibo ou a guia contra o preparo")
    r.add_argument("--preparo", required=True)
    r.add_argument("--arquivo", required=True)
    r.add_argument("--campos", required=True)
    r.add_argument("--agora", help=argparse.SUPPRESS)

    rel = sub.add_parser("relatorio", help="situação e pendências")
    rel.add_argument("--preparo", required=True)
    rel.add_argument("--saida")

    mo = sub.add_parser("modelo", help="grava um exemplo preenchido (Tech Fictícia) para a contadora copiar")
    mo.add_argument("--saida", required=True)
    mo.add_argument("--formato", choices=("json", "csv"), default="json")
    mo.add_argument("--tipo", choices=("dados", "notas"), default="dados")

    args = ap.parse_args(argv)
    try:
        if args.cmd == "modelo":
            Path(args.saida).write_text(gerar_modelo(args.formato, args.tipo), encoding="utf-8")
            print(f"modelo gravado em {args.saida}")
            return 0
        if args.cmd == "montar":
            destino = Path(args.saida)
            if destino.exists() and not args.refazer:
                try:
                    antigo = json.loads(destino.read_text(encoding="utf-8"))
                except json.JSONDecodeError:
                    antigo = {}
                if antigo.get("aprovacao") or antigo.get("registros"):
                    raise ErroPreparo(f"{destino} já tem aprovação ou registro. Use --refazer para montar de novo "
                                      "(o ok antigo some e a contadora aprova outra vez).")
            p = montar(args.checklist, args.cliente, args.competencia, args.dados, args.agora)
            gravar_json(destino, p)
            if args.md:
                Path(args.md).write_text(roteiro_md(p), encoding="utf-8")
            abertas = [x for x in p["pendencias"] if x["aberta"]]
            print(f"preparo {p['pop']} {p['competencia']}: {len(p['passos'])} passos, {len(abertas)} pendência(s)")
            for x in abertas:
                print(f"  - {x['texto']}")
            return 0
        p = carregar_preparo(args.preparo)
        if args.cmd == "aprovar":
            aprovar(p, args.por, args.texto, args.agora)
            gravar_json(args.preparo, p)
            print(f"aprovado por {p['aprovacao']['por']} em {p['aprovacao']['quando']} (hash {p['aprovacao']['hash'][:12]})")
            return 0
        if args.cmd == "registrar":
            campos = ler_json(args.campos)
            registrar(p, args.arquivo, campos, args.agora)
            gravar_json(args.preparo, p)
            reg = p["registros"][-1]
            print(f"{reg['arquivo']}: {reg['situacao']} (sha256 {reg['sha256'][:12]})")
            for cf in reg["conferencia"]:
                if cf["situacao"] in ("DIVERGE", "NAO_LIDO", "NAO_CONFERIDO"):
                    print(f"  {cf['campo']}: {cf['situacao']} (preparado {cf['esperado']}, lido {cf['lido']}) {cf['nota']}".rstrip())
            return 0 if reg["situacao"] == "OK" else 1
        if args.cmd == "relatorio":
            texto = relatorio(p)
            if args.saida:
                Path(args.saida).write_text(texto, encoding="utf-8")
            print(texto, end="")
            return 0
    except ErroPreparo as erro:
        print(f"ERRO: {erro}", file=sys.stderr)
        return 2
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
