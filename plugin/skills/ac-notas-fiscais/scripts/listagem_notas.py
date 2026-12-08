#!/usr/bin/env python3
"""Confere a listagem mensal de notas a emitir (POP FIS-55) e gera o pedido do FIS-63.

A listagem é a planilha COMPETENCIA do modelo da Day, com 7 colunas:
CLIENTE, CPF/CNPJ, ENDEREÇO, EMAIL, DESCRIÇÃO, VALOR R$, QUER NOTA?
e a linha TOTAL embaixo da coluna VALOR R$. A contadora (ou a IA) salva a
planilha como CSV (vírgula ou ponto e vírgula) e roda:

  conferir --planilha listagem.csv --competencia 2026-11 [--total-informado 9800,00]
           [--cliente "Tech Fictícia Ltda"] [--servico suporte-ti]
           [--saida conferencia.json] [--pedido pedido.json]

Cada linha vira uma situação:
  ok          tem documento, descrição, valor e "quer nota" = sim
  sem_nota    o cliente disse que não quer nota (fica fora do pedido, entra no total)
  pergunta    "quer nota" em branco ou linha duplicada (mesmo documento e mesmo valor)
  incompleta  falta CPF ou CNPJ, descrição ou valor, ou o documento não tem 11 ou 14 dígitos

O script soma o total, compara com o TOTAL da planilha (ou --total-informado)
e lista o que pedir ao cliente. O pedido.json sai só com as linhas "ok", no
formato de montar_lote.py (FIS-63). O script não escolhe serviço, código de
tributação, local da prestação nem retenção: isso vem da ficha do cliente e da
contadora no FIS-63. Não confere dígito verificador (o emissor confere). Só
biblioteca padrão.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import re
import sys
import unicodedata
from decimal import Decimal, InvalidOperation
from pathlib import Path

POP = "FIS-55"
LINHAS_DO_MODELO = 28
COLUNAS = {
    "cliente": "CLIENTE",
    "documento": "CPF/CNPJ",
    "endereco": "ENDEREÇO",
    "email": "EMAIL",
    "descricao": "DESCRIÇÃO",
    "valor": "VALOR R$",
    "quer_nota": "QUER NOTA?",
}
SIM = {"sim", "s", "yes", "x", "quer"}
NAO = {"nao", "n", "no", "nao quer"}


class ErroListagem(Exception):
    pass


def _chave(texto: str) -> str:
    """Normaliza o cabeçalho: sem acento, minúsculo, só letras."""
    texto = unicodedata.normalize("NFKD", str(texto or "")).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z]", "", texto.lower())


CABECALHO = {_chave(v): k for k, v in COLUNAS.items()}
CABECALHO.update({"cpfcnpj": "documento", "cnpjcpf": "documento", "valor": "valor", "valorr": "valor",
                  "querenota": "quer_nota", "quernota": "quer_nota", "email": "email", "endereco": "endereco"})


def so_digitos(texto) -> str:
    return re.sub(r"\D", "", str(texto or ""))


def dinheiro(texto) -> Decimal | None:
    """Aceita 1.234,56 · 1234,56 · 1234.56 · R$ 1.234,56. Devolve None se vazio ou inválido."""
    bruto = str(texto or "").replace("R$", "").replace(" ", "").strip()
    if not bruto:
        return None
    if "," in bruto:
        bruto = bruto.replace(".", "").replace(",", ".")
    elif bruto.count(".") > 1:
        bruto = bruto.replace(".", "")
    try:
        return Decimal(bruto).quantize(Decimal("0.01"))
    except InvalidOperation:
        return None


def _quer_nota(texto) -> bool | None:
    valor = _chave(texto)
    if not valor:
        return None
    if valor in {_chave(s) for s in SIM}:
        return True
    if valor in {_chave(n) for n in NAO}:
        return False
    return None


def ler_planilha(texto: str) -> tuple[list[dict], Decimal | None, list[str]]:
    """Lê o CSV. Devolve (linhas preenchidas, total da linha TOTAL, avisos)."""
    avisos: list[str] = []
    amostra = texto[:2000]
    delim = ";" if amostra.count(";") > amostra.count(",") else ","
    leitor = csv.reader(io.StringIO(texto), delimiter=delim)
    linhas_csv = [l for l in leitor]
    inicio = None
    for i, linha in enumerate(linhas_csv):
        chaves = {_chave(c) for c in linha}
        if "cliente" in chaves and ("cpfcnpj" in chaves or "valorr" in chaves):
            inicio = i
            break
    if inicio is None:
        raise ErroListagem("cabeçalho do modelo não encontrado (CLIENTE, CPF/CNPJ, ..., VALOR R$, QUER NOTA?)")
    mapa = {}
    for j, nome in enumerate(linhas_csv[inicio]):
        campo = CABECALHO.get(_chave(nome))
        if campo and campo not in mapa:
            mapa[campo] = j
    faltam = [COLUNAS[c] for c in COLUNAS if c not in mapa]
    if faltam:
        raise ErroListagem("faltam colunas do modelo: " + ", ".join(faltam))
    linhas: list[dict] = []
    total = None
    for n, bruta in enumerate(linhas_csv[inicio + 1:], start=1):
        celulas = [c.strip() for c in bruta]
        if not any(celulas):
            continue
        if any(_chave(c) == "total" for c in celulas):
            numeros = [dinheiro(c) for c in celulas if _chave(c) != "total" and dinheiro(c) is not None]
            total = numeros[0] if numeros else None
            continue
        item = {campo: (celulas[j] if j < len(celulas) else "") for campo, j in mapa.items()}
        item["linha"] = n
        linhas.append(item)
    if len(linhas) > LINHAS_DO_MODELO:
        avisos.append(f"{len(linhas)} linhas preenchidas: o modelo tem {LINHAS_DO_MODELO}; a planilha foi estendida")
    return linhas, total, avisos


def conferir(linhas: list[dict], competencia: str, total_informado: Decimal | None = None) -> dict:
    if not re.match(r"^\d{4}-(0[1-9]|1[0-2])$", competencia or ""):
        raise ErroListagem("competência precisa ser AAAA-MM")
    resultado = []
    vistos: dict[tuple[str, str], int] = {}
    soma = Decimal("0.00")
    soma_nota = Decimal("0.00")
    for item in linhas:
        doc = so_digitos(item.get("documento"))
        valor = dinheiro(item.get("valor"))
        quer = _quer_nota(item.get("quer_nota"))
        motivos_incompleta, perguntas = [], []
        if not doc:
            motivos_incompleta.append("falta CPF ou CNPJ")
        elif len(doc) not in (11, 14):
            motivos_incompleta.append(f"CPF ou CNPJ com {len(doc)} dígitos (esperado 11 ou 14)")
        if not str(item.get("descricao") or "").strip():
            motivos_incompleta.append("falta descrição do serviço")
        if valor is None:
            motivos_incompleta.append("falta valor ou valor ilegível")
        elif valor <= 0:
            motivos_incompleta.append("valor zero ou negativo")
        if quer is None:
            perguntas.append("o cliente não informou se quer nota" if not str(item.get("quer_nota") or "").strip()
                             else f"'QUER NOTA?' com resposta não reconhecida: {item.get('quer_nota')}")
        if doc and valor is not None:
            chave = (doc, str(valor))
            if chave in vistos:
                perguntas.append(f"duplicada com a linha {vistos[chave]} (mesmo documento e mesmo valor)")
            else:
                vistos[chave] = item["linha"]
        if valor is not None and valor > 0:
            soma += valor
            if quer is True:
                soma_nota += valor
        if motivos_incompleta:
            situacao = "incompleta"
        elif perguntas:
            situacao = "pergunta"
        elif quer is False:
            situacao = "sem_nota"
        else:
            situacao = "ok"
        resultado.append({
            "linha": item["linha"],
            "cliente": item.get("cliente") or None,
            "documento": doc or None,
            "tipo_documento": "CNPJ" if len(doc) == 14 else "CPF" if len(doc) == 11 else None,
            "endereco": item.get("endereco") or None,
            "email": item.get("email") or None,
            "descricao": item.get("descricao") or None,
            "valor": None if valor is None else str(valor),
            "quer_nota": quer,
            "situacao": situacao,
            "motivos": motivos_incompleta + perguntas,
        })
    confere = None if total_informado is None else (total_informado == soma)
    pendencias = [f"linha {r['linha']} ({r['cliente'] or 'sem nome'}): {m}"
                  for r in resultado if r["situacao"] in ("incompleta", "pergunta") for m in r["motivos"]]
    if confere is False:
        pendencias.append(f"total da planilha R$ {formatar(total_informado)} não bate com a soma das linhas "
                          f"R$ {formatar(soma)} (diferença R$ {formatar(total_informado - soma)})")
    contagem = {s: sum(1 for r in resultado if r["situacao"] == s) for s in ("ok", "sem_nota", "pergunta", "incompleta")}
    pode_seguir = contagem["pergunta"] == 0 and contagem["incompleta"] == 0 and confere is not False
    return {
        "pop": POP,
        "competencia": competencia,
        "linhas": resultado,
        "contagem": contagem,
        "totais": {
            "soma_das_linhas": str(soma),
            "soma_com_nota": str(soma_nota),
            "total_informado": None if total_informado is None else str(total_informado),
            "confere": confere,
        },
        "pendencias": pendencias,
        "pode_seguir_para_emissao": pode_seguir,
    }


def formatar(valor: Decimal) -> str:
    texto = f"{valor:,.2f}"
    return texto.replace(",", "X").replace(".", ",").replace("X", ".")


def montar_pedido(conferencia: dict, cliente: str | None, servico: str | None) -> dict:
    """Pedido no formato de montar_lote.py: só as linhas ok."""
    notas = []
    for r in conferencia["linhas"]:
        if r["situacao"] != "ok":
            continue
        nota = {
            "id": f"L{r['linha']}",
            "acao": "emitir",
            "tomador": {"documento": r["documento"], "nome": r["cliente"]},
            "servico": servico,
            "valor": r["valor"],
            "descricao": r["descricao"],
        }
        notas.append(nota)
    return {
        "_origem": f"listagem_notas.py ({POP}); local da prestação fica com a sede da ficha até a contadora dizer outro",
        "cliente": cliente,
        "competencia": conferencia["competencia"],
        "recebido_de": "listagem do mês (FIS-55)",
        "servico_definido_por": "contadora" if servico else None,
        "notas": notas,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("conferir", help="confere a listagem e gera o pedido do FIS-63")
    c.add_argument("--planilha", required=True, type=Path)
    c.add_argument("--competencia", required=True)
    c.add_argument("--total-informado", help="total que o cliente informou (senão, a linha TOTAL da planilha)")
    c.add_argument("--cliente", help="nome do cliente (igual ao da ficha do FIS-63)")
    c.add_argument("--servico", help="chave do serviço na ficha do cliente (a contadora escolhe)")
    c.add_argument("--saida", type=Path, help="grava a conferência em JSON")
    c.add_argument("--pedido", type=Path, help="grava o pedido.json do FIS-63 (só linhas ok)")
    args = ap.parse_args(argv)
    try:
        linhas, total_planilha, avisos = ler_planilha(args.planilha.read_text(encoding="utf-8-sig"))
        informado = dinheiro(args.total_informado) if args.total_informado else total_planilha
        res = conferir(linhas, args.competencia, informado)
    except (ErroListagem, OSError) as erro:
        print(f"erro: {erro}", file=sys.stderr)
        return 2
    res["avisos"] = avisos
    if not args.servico:
        res["avisos"].append("serviço não informado: no FIS-63 cada nota fica 'fora' até a contadora escolher o "
                             "serviço da ficha (--servico)")
    texto = json.dumps(res, ensure_ascii=False, indent=2) + "\n"
    if args.saida:
        args.saida.write_text(texto, encoding="utf-8")
    if args.pedido:
        pedido = montar_pedido(res, args.cliente, args.servico)
        args.pedido.write_text(json.dumps(pedido, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(texto if not args.saida else
          f"{res['contagem']} · soma R$ {res['totais']['soma_das_linhas']} · "
          f"confere: {res['totais']['confere']} · pode seguir: {res['pode_seguir_para_emissao']}")
    return 0 if res["pode_seguir_para_emissao"] else 1


if __name__ == "__main__":
    sys.exit(main())
