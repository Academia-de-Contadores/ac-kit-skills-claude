#!/usr/bin/env python3
"""Soma os recibos do mês e monta o lançamento da nota de serviço no Domínio (POP FIS-66).

Lê a planilha dos recibos (modelo: modelos/FIS-66-recibos.exemplo.csv da ac-fiscal),
confere competência, tipo (serviço ou mercadoria), identificação do cliente e repetição, soma
o total e monta os campos da tela Movimentos > Serviços > Novo: emissão no último dia do mês,
valor dos serviços = soma dos recibos, acumulador informado pela contadora, espécie NFS-e e
cliente CLIENTES DIVERSOS. O acumulador e o anexo do Simples são decisão da contadora: sem
--acumulador o lançamento fica em pergunta.

uso:
  recibos_dominio.py --recibos recibos.csv --competencia 2026-11 [--acumulador 300] \
      [--total-informado 1.250,00] [--saida lancamento.json]

Sai 0 com o lançamento pronto, 1 com pendência, 2 em erro.
"""
import argparse
import calendar
import csv
import io
import json
import re
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

COLUNAS = ["data", "numero", "valor", "cliente", "documento_cliente", "descricao", "tipo"]


class ErroRecibos(Exception):
    pass


def valor(texto, campo):
    t = str(texto or "").strip().replace("R$", "").replace(" ", "")
    if not t:
        raise ErroRecibos(f"{campo} vazio")
    if "," in t:
        t = t.replace(".", "").replace(",", ".")
    try:
        return Decimal(t)
    except InvalidOperation:
        raise ErroRecibos(f"{campo} inválido: {texto!r}")


def ler(texto):
    leitor = csv.DictReader(io.StringIO(texto.lstrip("﻿")))
    faltam = [c for c in COLUNAS if c not in (leitor.fieldnames or [])]
    if faltam:
        raise ErroRecibos(f"faltam colunas: {', '.join(faltam)}")
    recibos = []
    for n, l in enumerate(leitor, start=2):
        if not any((v or "").strip() for v in l.values()):
            continue
        data = (l["data"] or "").strip()
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", data):
            raise ErroRecibos(f"linha {n}: data precisa ser AAAA-MM-DD")
        recibos.append({"linha": n, "data": data, "numero": (l["numero"] or "").strip(),
                        "valor": valor(l["valor"], f"linha {n}: valor"), "cliente": (l["cliente"] or "").strip(),
                        "documento_cliente": (l["documento_cliente"] or "").strip(),
                        "descricao": (l["descricao"] or "").strip(), "tipo": (l["tipo"] or "servico").strip().lower()})
    return recibos


def montar(recibos, competencia, acumulador=None, total_informado=None):
    if not re.fullmatch(r"\d{4}-\d{2}", competencia):
        raise ErroRecibos("competência precisa ser AAAA-MM")
    ano, mes = int(competencia[:4]), int(competencia[5:])
    pend, avisos, vistos = [], [], set()
    soma = Decimal("0")
    for r in recibos:
        ident = f"recibo {r['numero'] or '(sem número)'} de {r['data']}"
        if r["data"][:7] != competencia:
            pend.append(f"{ident}: fora da competência {competencia}")
            continue
        if r["tipo"] not in {"servico", "serviço"}:
            pend.append(f"{ident}: tipo {r['tipo']} (recibo de mercadoria não entra como nota de serviço)")
            continue
        chave = (r["numero"], r["valor"], r["cliente"].lower())
        if r["numero"] and chave in vistos:
            pend.append(f"{ident}: repetido")
            continue
        vistos.add(chave)
        if not r["cliente"] or not r["documento_cliente"]:
            avisos.append(f"{ident}: cliente sem nome ou sem CPF/CNPJ (a contadora decide se aceita)")
        soma += r["valor"]
    lanc = {"tela": "Movimentos > Serviços > Novo", "emissao": f"{ano:04d}-{mes:02d}-{calendar.monthrange(ano, mes)[1]:02d}",
            "valor_servicos": f"{soma:.2f}", "acumulador": acumulador, "especie": "NFS-e", "cliente": "CLIENTES DIVERSOS"}
    if not acumulador:
        pend.append("acumulador não informado: a contadora confirma (o POP usa 300, prestação de serviço à vista, Anexo III)")
    if total_informado is not None and total_informado != soma:
        pend.append(f"soma dos recibos {soma:.2f} diferente do total informado {total_informado:.2f}")
    if not recibos or soma == 0:
        pend.append("nenhum recibo de serviço na competência")
    return {"competencia": competencia, "quantidade": len(vistos), "total": f"{soma:.2f}", "lancamento": lanc,
            "pendencias": pend, "avisos": avisos, "situacao": "pendente" if pend else "pronto"}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--recibos", required=True, type=Path)
    ap.add_argument("--competencia", required=True)
    ap.add_argument("--acumulador")
    ap.add_argument("--total-informado")
    ap.add_argument("--saida", type=Path)
    a = ap.parse_args(argv)
    try:
        total = valor(a.total_informado, "total informado") if a.total_informado else None
        res = montar(ler(a.recibos.read_text(encoding="utf-8")), a.competencia, a.acumulador, total)
    except (ErroRecibos, OSError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    texto = json.dumps(res, ensure_ascii=False, indent=2)
    if a.saida:
        a.saida.write_text(texto + "\n", encoding="utf-8")
    print(texto)
    return 0 if res["situacao"] == "pronto" else 1


if __name__ == "__main__":
    sys.exit(main())
