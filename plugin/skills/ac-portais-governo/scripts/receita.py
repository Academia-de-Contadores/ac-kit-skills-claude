#!/usr/bin/env python3
"""Lê uma receita de portal (`portais/*.md`) e devolve o roteiro dela em JSON.

A receita é um arquivo Markdown com uma tabela
`| Passo | Tela / campo | O que preencher | De onde vem |` (como em
`skills/ac-notas-fiscais/portais/emissor-nacional.md`) e, se quiser, um
frontmatter com `portal`, `url`, `modo` (navegador ou guiado), `login`
(certificado, govbr, senha_contadora) e `saidas` (arquivos esperados).

O leitor é tolerante: aceita cabeçalho com ou sem acento, em maiúsculas, com
colunas extras, mais de uma tabela e frontmatter ausente. Quando falta algo
essencial, ele não quebra: devolve o que achou e lista o que falta em
`problemas`.

O que o JSON traz:
  modo          navegador ou guiado. Sem `modo:` no frontmatter, guiado quando o
                portal é da RFB ou da PGFN (e-CAC, Portal de Serviços, Sicalc,
                DCTFWeb, Regularize...). Procuração e autorização de acesso no
                e-CAC são sempre guiado (IN RFB 2.320/2026, art. 13).
  passo_gate    passo do ato externo. Vale o passo cuja coluna "De onde vem" é
                `gate`; sem ele, o primeiro passo cujo texto pede emitir, gerar,
                transmitir, protocolar, pagar, enviar, assinar ou confirmar
                (`gate_inferido: true`).
  saidas        arquivos esperados (frontmatter `saidas`; sem ele, os passos que
                mandam baixar ou salvar).

Uso:
  python3 scripts/receita.py ler <receita.md> [--saida receita.json]
  python3 scripts/receita.py validar <receita.md ou pasta>

`validar` lista os problemas (sem tabela, passo sem tela, ato externo sem gate,
modo navegador em portal da RFB ou PGFN) e sai 1 se houver algum. Só biblioteca
padrão.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pacote_entrega import ErroYaml, ler_yaml  # noqa: E402

MODOS = ("navegador", "guiado")
LOGINS = ("certificado", "govbr", "senha_contadora")

# Portal da RFB ou da PGFN: sem automação, modo guiado (IN RFB 2.320/2026, art. 13).
_RE_RFB_PGFN = re.compile(
    r"\brfb\b|receita\s*federal|receitafederal|receita\.fazenda|\bpgfn\b|regularize|"
    r"e-?cac\b|sicalc|dctfweb|\bsal\b|pgdas|pgmei|meu imposto de renda|portal de servicos|"
    r"servicos\.receita|cav\.receita|\bcnd\b federal|certidao.*(federal|fazenda nacional)"
)
# Exceção da AC (30/11/2026): Emissor Nacional da NFS-e tem script e regras próprias.
_RE_EMISSOR_NACIONAL = re.compile(r"emissor nacional|nfse\.gov\.br")
_RE_PROCURACAO = re.compile(r"procura[cç]|autoriza[cç][aã]o de acesso")
_RE_ATO = re.compile(
    r"\b(emitir|emita|emite|emitido|gerar|gere|gera|transmitir|transmita|transmissao|protocolar|protocole|"
    r"pagar|pague|enviar|envie|assinar|assine|confirmar|confirme)\b"
)
def _sem_pergunta(texto: str) -> str:
    """Tira as perguntas da tela ("Você irá emitir esta NFS-e como?"): rótulo de campo não é ato externo."""
    return re.sub(r"[^?.!:]*\?", " ", texto or "")


_RE_SAIDA = re.compile(r"\b(baix\w+|download|salv\w+|imprim\w+|exporte?\w*)\b")
_RE_REF = re.compile(r"\b(cliente|entrada|lote)\.([A-Za-z0-9_\[\]\.]*[A-Za-z0-9_\]])")


def norm(texto) -> str:
    """Minúsculas, sem acento, sem marcas de Markdown e com espaço único."""
    s = unicodedata.normalize("NFKD", str(texto if texto is not None else ""))
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    s = re.sub(r"[*_`]+", "", s)
    return re.sub(r"\s+", " ", s).strip()


def limpar(texto) -> str:
    """Tira marcas de Markdown da célula e junta quebras."""
    s = re.sub(r"<br\s*/?>", " ", str(texto or ""), flags=re.I)
    s = re.sub(r"(\*\*|__|`)", "", s)
    return re.sub(r"\s+", " ", s).strip()


# ---------------------------------------------------------------- leitura do arquivo

def separar_frontmatter(texto: str) -> tuple[dict, str, list[str]]:
    avisos: list[str] = []
    linhas = texto.lstrip("﻿").splitlines()
    if not linhas or linhas[0].strip() != "---":
        return {}, "\n".join(linhas), avisos
    for i in range(1, len(linhas)):
        if linhas[i].strip() == "---":
            bloco = "\n".join(linhas[1:i])
            corpo = "\n".join(linhas[i + 1:])
            try:
                dados = ler_yaml(bloco) if bloco.strip() else {}
            except ErroYaml as erro:
                avisos.append(f"frontmatter não lido ({erro}); usei só a tabela")
                return {}, corpo, avisos
            if not isinstance(dados, dict):
                avisos.append("frontmatter não é um mapa; ignorei")
                return {}, corpo, avisos
            return dados, corpo, avisos
    avisos.append("frontmatter sem a linha de fechamento '---'; ignorei")
    return {}, "\n".join(linhas), avisos


def _celulas(linha: str) -> list[str]:
    s = linha.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    return [c.replace("\\|", "|").strip() for c in re.split(r"(?<!\\)\|", s)]


def _separador(celulas: list[str]) -> bool:
    return bool(celulas) and all(re.fullmatch(r":?-+:?", c.replace(" ", "")) for c in celulas)


def _blocos_de_tabela(corpo: str) -> list[list[list[str]]]:
    blocos, atual = [], []
    for linha in corpo.splitlines():
        if linha.strip().startswith("|"):
            atual.append(_celulas(linha))
        elif atual:
            blocos.append(atual)
            atual = []
    if atual:
        blocos.append(atual)
    return blocos


def _mapear_colunas(cabecalho: list[str]) -> dict[str, int]:
    """Acha as colunas passo, tela, preencher e origem pelo nome, sem exigir o texto exato."""
    mapa: dict[str, int] = {}
    for i, nome in enumerate(cabecalho):
        n = norm(nome)
        if "origem" in n or "de onde" in n or n.endswith("vem") or n == "fonte":
            chave = "origem"
        elif n in ("passo", "passos", "#", "n", "no", "n.", "etapa", "ordem", "item") or n.startswith("passo"):
            chave = "passo"
        elif "tela" in n or "campo" in n or "menu" in n:
            chave = "tela"
        elif "preench" in n or n.startswith("o que") or "acao" in n or n in ("valor", "instrucao"):
            chave = "preencher"
        else:
            continue
        mapa.setdefault(chave, i)
    return mapa


def _tabela_de_receita(cabecalho: list[str]) -> dict[str, int] | None:
    mapa = _mapear_colunas(cabecalho)
    if "tela" in mapa and ("preencher" in mapa or "origem" in mapa or "passo" in mapa):
        return mapa
    if "passo" in mapa and "preencher" in mapa:
        return mapa
    return None


# ---------------------------------------------------------------- "De onde vem"

def analisar_origem(texto: str) -> dict:
    """Entende a coluna "De onde vem".

    tipo: gate | ref | contadora | script | solta | vazio | outro
    `refs` lista cliente.x, entrada.x e lote.x (alternativas, a primeira que existir vale).
    """
    limpo = limpar(texto)
    n = norm(limpo)
    refs = [{"tipo": m.group(1), "campo": m.group(2)} for m in _RE_REF.finditer(limpo)]
    palavras = re.findall(r"[a-z]+", re.sub(r"\b(cliente|entrada|lote)\.[a-z0-9_\.\[\]]+", " ", n))
    if re.search(r"\bgate\b", n):
        tipo = "gate"
    elif refs:
        tipo = "ref"
    elif n in ("", "-", "—", "–", "n/a", "nenhuma", "nenhum") or re.fullmatch(r"[-—–\s]+", n):
        tipo = "vazio"
    elif "contadora" in palavras:
        tipo = "contadora"
    elif "script" in palavras:
        tipo = "script"
    elif set(palavras) & {"lote", "ficha", "cliente", "entrada", "cadastro", "pedido"}:
        tipo = "solta"
    else:
        tipo = "outro"
    return {"texto": limpo, "tipo": tipo, "refs": refs, "palavras": palavras}


def portal_rfb_ou_pgfn(*textos) -> bool:
    junto = norm(" ".join(str(t or "") for t in textos))
    if _RE_EMISSOR_NACIONAL.search(junto):
        return False
    return bool(_RE_RFB_PGFN.search(junto))


def _lista(valor) -> list[str]:
    if valor is None:
        return []
    if isinstance(valor, (list, tuple)):
        return [str(v).strip() for v in valor if str(v).strip()]
    return [p.strip() for p in re.split(r"[;,]", str(valor)) if p.strip()]


# ---------------------------------------------------------------- leitura da receita

def ler_receita(caminho) -> dict:
    caminho = Path(caminho)
    bruto = caminho.read_bytes()
    texto = bruto.decode("utf-8", errors="replace")
    frontmatter, corpo, avisos = separar_frontmatter(texto)
    problemas: list[dict] = []

    titulo = ""
    for linha in corpo.splitlines():
        if linha.startswith("#"):
            titulo = limpar(linha.lstrip("#"))
            break

    passos: list[dict] = []
    colunas_vistas: list[str] = []
    for bloco in _blocos_de_tabela(corpo):
        mapa = _tabela_de_receita(bloco[0])
        if not mapa:
            continue
        colunas_vistas = [limpar(c) for c in bloco[0]]
        linhas = bloco[2:] if len(bloco) > 1 and _separador(bloco[1]) else bloco[1:]
        for celulas in linhas:
            if not any(c.strip() for c in celulas) or _separador(celulas):
                continue
            celulas = celulas + [""] * (len(bloco[0]) - len(celulas))

            def pega(chave):
                i = mapa.get(chave)
                return limpar(celulas[i]) if i is not None and i < len(celulas) else ""

            ordem = len(passos) + 1
            usados = set(mapa.values())
            extras = {limpar(bloco[0][i]): limpar(c) for i, c in enumerate(celulas) if i not in usados and i < len(bloco[0])}
            origem = analisar_origem(pega("origem"))
            tela, preencher = pega("tela"), pega("preencher")
            passos.append({
                "id": f"p{ordem:02d}",
                "passo": pega("passo") or str(ordem),
                "tela": tela,
                "preencher": preencher,
                "origem": origem,
                "extras": extras,
                "ato_externo": origem["tipo"] == "gate" or bool(_RE_ATO.search(norm(f"{_sem_pergunta(tela)} {preencher}"))),
                "gate": origem["tipo"] == "gate",
            })

    if not passos:
        problemas.append({"problema": "sem_tabela", "severidade": "erro",
                          "detalhe": "não achei a tabela | Passo | Tela / campo | O que preencher | De onde vem |"})

    for p in passos:
        if not p["tela"]:
            problemas.append({"problema": "passo_sem_tela", "severidade": "erro", "passo": p["passo"],
                              "detalhe": f"o passo {p['passo']} não diz em que tela ou campo agir"})

    # ---- gate
    explicitos = [p for p in passos if p["gate"]]
    atos = [p for p in passos if p["ato_externo"]]
    passo_gate = None
    gate_inferido = False
    if explicitos:
        passo_gate = explicitos[0]["passo"]
    elif atos:
        passo_gate = atos[0]["passo"]
        gate_inferido = True
        problemas.append({"problema": "ato_externo_sem_gate", "severidade": "erro", "passo": passo_gate,
                          "detalhe": f"o passo {passo_gate} é ato externo e a coluna \"De onde vem\" não marca `gate`; "
                                     "tratei como gate, mas a receita precisa dizer"})
    fase = "antes_gate"
    for p in passos:
        if passo_gate is not None and p["passo"] == passo_gate and fase == "antes_gate":
            p["fase"] = "gate"
            fase = "depois_gate"
        else:
            p["fase"] = fase
    if passo_gate is not None:
        for p in passos:
            if p["fase"] == "gate":
                p["gate"] = True

    # ---- identificação do portal e modo
    portal = str(frontmatter.get("portal") or "").strip()
    url = str(frontmatter.get("url") or "").strip()
    nome_arquivo = caminho.stem
    juntos = (portal, url, titulo, nome_arquivo)
    contadora_sempre = bool(_RE_PROCURACAO.search(norm(" ".join(juntos))))
    rfb_pgfn = portal_rfb_ou_pgfn(*juntos)

    modo_fm = norm(frontmatter.get("modo")) if frontmatter.get("modo") else ""
    if modo_fm and modo_fm not in MODOS:
        avisos.append(f"modo '{frontmatter.get('modo')}' não existe (use navegador ou guiado); ignorei")
        modo_fm = ""
    if contadora_sempre:
        modo, origem_modo = "guiado", "procuracao_sempre_guiado"
        if modo_fm == "navegador":
            problemas.append({"problema": "modo_navegador_em_procuracao", "severidade": "erro",
                              "detalhe": "procuração e autorização de acesso no e-CAC são sempre guiadas "
                                         "(IN RFB 2.320/2026, art. 13); usei guiado"})
    elif modo_fm == "navegador" and rfb_pgfn:
        modo, origem_modo = "guiado", "forcado_rfb_pgfn"
        problemas.append({"problema": "modo_navegador_em_portal_rfb_pgfn", "severidade": "erro",
                          "detalhe": "portal da RFB ou da PGFN não tem automação: usei guiado"})
    elif modo_fm:
        modo, origem_modo = modo_fm, "frontmatter"
    elif rfb_pgfn:
        modo, origem_modo = "guiado", "inferido_rfb_pgfn"
    else:
        modo, origem_modo = "navegador", "padrao"

    login = [norm(x).replace(" ", "_") for x in _lista(frontmatter.get("login"))]
    for item in login:
        if item not in LOGINS:
            avisos.append(f"login '{item}' não é um de {', '.join(LOGINS)}")

    saidas = _lista(frontmatter.get("saidas"))
    saidas_origem = "frontmatter"
    if not saidas:
        saidas_origem = "inferidas"
        for p in passos:
            if _RE_SAIDA.search(norm(f"{p['tela']} {p['preencher']}")):
                saidas.append(f"passo {p['passo']}: {p['tela']}")

    return {
        "arquivo": caminho.name,
        "sha256": hashlib.sha256(bruto).hexdigest(),
        "titulo": titulo,
        "portal": portal or titulo or nome_arquivo,
        "url": url,
        "modo": modo,
        "modo_origem": origem_modo,
        "contadora_sempre": contadora_sempre,
        "login": login,
        "saidas": saidas,
        "saidas_origem": saidas_origem,
        "colunas": colunas_vistas,
        "passos": passos,
        "passo_gate": passo_gate,
        "gate_inferido": gate_inferido,
        "frontmatter": frontmatter,
        "avisos": avisos,
        "problemas": problemas,
    }


def validar(caminho) -> dict:
    """Valida um arquivo ou todas as receitas `.md` de uma pasta."""
    caminho = Path(caminho)
    if caminho.is_dir():
        arquivos = [a for a in sorted(caminho.rglob("*.md")) if a.name.upper() not in ("README.MD", "INDEX.MD")]
    else:
        arquivos = [caminho]
    problemas = []
    for arq in arquivos:
        r = ler_receita(arq)
        for pr in r["problemas"]:
            problemas.append({"arquivo": arq.name, **pr})
    return {"ok": not any(p["severidade"] == "erro" for p in problemas),
            "arquivos": len(arquivos), "problemas": problemas}


# ---------------------------------------------------------------- linha de comando

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Lê e valida receitas de portal (portais/*.md).")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p_ler = sub.add_parser("ler", help="devolve a receita em JSON (passos, modo, gate, saídas)")
    p_ler.add_argument("receita")
    p_ler.add_argument("--saida")
    p_val = sub.add_parser("validar", help="lista problemas de uma receita ou de uma pasta")
    p_val.add_argument("alvo")
    args = ap.parse_args(argv)

    alvo = Path(args.receita if args.cmd == "ler" else args.alvo)
    if not alvo.exists():
        print(json.dumps({"erro": f"não achei {alvo}"}, ensure_ascii=False))
        return 2
    if args.cmd == "ler":
        if alvo.is_dir():
            print(json.dumps({"erro": "ler pede um arquivo; use validar para uma pasta"}, ensure_ascii=False))
            return 2
        saida = ler_receita(alvo)
        codigo = 0
    else:
        saida = validar(alvo)
        codigo = 0 if saida["ok"] else 1
    texto = json.dumps(saida, ensure_ascii=False, indent=2)
    if args.cmd == "ler" and args.saida:
        Path(args.saida).write_text(texto + "\n", encoding="utf-8")
    print(texto)
    return codigo


if __name__ == "__main__":
    sys.exit(main())
