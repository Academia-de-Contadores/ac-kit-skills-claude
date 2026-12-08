#!/usr/bin/env python3
"""Controle das parcelas de parcelamento e transação do cliente (POPs FIS-69, FIS-72 e FIS-73).

Antes de emitir a guia do mês, confere na tabela de controle (modelo:
modelos/FIS-69-parcelas.exemplo.csv) se a negociação está deferida, se há parcela vencida
sem pagamento e se a parcela do mês está lá. Depois que a contadora emite a guia, registra
valor e vencimento lidos da guia. O script não calcula juros nem vencimento: esses números
vêm do documento emitido no sistema da PGFN ou da Receita.

uso:
  controle_parcelas.py conferir --parcelas parcelas.csv --mes 2026-11 [--negociacao 1234567] [--hoje 2026-11-30] [--saida conf.json]
  controle_parcelas.py registrar --parcelas parcelas.csv --negociacao 1234567 --parcela 12 \
      --vencimento 2026-11-30 --valor 412,37 [--hoje 2026-11-30]

Colunas: negociacao, modalidade, situacao_conta, parcela, vencimento, valor, pago_em.
Sai 0 sem pendência, 1 com pendência, 2 em erro.
"""
import argparse
import csv
import io
import json
import re
import sys
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

COLUNAS = ["negociacao", "modalidade", "situacao_conta", "parcela", "vencimento", "valor", "pago_em"]


class ErroParcela(Exception):
    pass


def valor(texto, campo):
    t = str(texto or "").strip().replace("R$", "").replace(" ", "")
    if not t:
        return None
    if "," in t:
        t = t.replace(".", "").replace(",", ".")
    try:
        return Decimal(t)
    except InvalidOperation:
        raise ErroParcela(f"{campo} inválido: {texto!r}")


def data_iso(texto, campo):
    texto = str(texto or "").strip()
    if not texto:
        return None
    try:
        return date.fromisoformat(texto)
    except ValueError:
        raise ErroParcela(f"{campo} precisa ser AAAA-MM-DD: {texto!r}")


def ler(texto):
    leitor = csv.DictReader(io.StringIO(texto.lstrip("﻿")))
    faltam = [c for c in COLUNAS if c not in (leitor.fieldnames or [])]
    if faltam:
        raise ErroParcela(f"faltam colunas: {', '.join(faltam)}")
    linhas = []
    for n, l in enumerate(leitor, start=2):
        if not any((v or "").strip() for v in l.values()):
            continue
        try:
            parcela = int(str(l["parcela"]).strip())
        except ValueError:
            raise ErroParcela(f"linha {n}: parcela precisa ser número")
        linhas.append({"negociacao": (l["negociacao"] or "").strip(), "modalidade": (l["modalidade"] or "").strip(),
                       "situacao_conta": (l["situacao_conta"] or "").strip(), "parcela": parcela,
                       "vencimento": data_iso(l["vencimento"], f"linha {n}: vencimento"),
                       "valor": valor(l["valor"], f"linha {n}: valor"),
                       "pago_em": data_iso(l["pago_em"], f"linha {n}: pago_em")})
    return linhas


def escolher(linhas, negociacao):
    negs = sorted({l["negociacao"] for l in linhas})
    if negociacao:
        if negociacao not in negs:
            raise ErroParcela(f"negociação {negociacao} não está na tabela (tem: {', '.join(negs) or 'nenhuma'})")
        return negociacao
    if len(negs) != 1:
        raise ErroParcela(f"a tabela tem {len(negs)} negociações; diga qual com --negociacao")
    return negs[0]


def conferir(linhas, mes, hoje, negociacao=None):
    if not re.fullmatch(r"\d{4}-\d{2}", mes):
        raise ErroParcela("mês precisa ser AAAA-MM")
    neg = escolher(linhas, negociacao)
    da_neg = sorted((l for l in linhas if l["negociacao"] == neg), key=lambda l: l["parcela"])
    res = {"negociacao": neg, "modalidade": da_neg[0]["modalidade"], "mes": mes, "hoje": hoje.isoformat(),
           "situacao_conta": da_neg[-1]["situacao_conta"], "parcelas_pagas": 0, "em_atraso": [],
           "parcela_do_mes": None, "pendencias": [], "avisos": [], "situacao": "ok"}
    situacao = res["situacao_conta"].lower()
    if situacao and situacao not in {"deferida", "em dia", "ativa"}:
        res["pendencias"].append(f"situação da conta '{res['situacao_conta']}': emitir só se a contadora confirmar")
    vistos = set()
    for l in da_neg:
        if l["parcela"] in vistos:
            res["pendencias"].append(f"parcela {l['parcela']} repetida na tabela")
        vistos.add(l["parcela"])
        if l["pago_em"]:
            res["parcelas_pagas"] += 1
        elif l["vencimento"] and l["vencimento"] < hoje and l["vencimento"].strftime("%Y-%m") != mes:
            res["em_atraso"].append({"parcela": l["parcela"], "vencimento": l["vencimento"].isoformat(),
                                     "valor": str(l["valor"]) if l["valor"] is not None else None})
        if l["vencimento"] and l["vencimento"].strftime("%Y-%m") == mes:
            res["parcela_do_mes"] = {"parcela": l["parcela"], "vencimento": l["vencimento"].isoformat(),
                                     "valor": str(l["valor"]) if l["valor"] is not None else None,
                                     "paga": bool(l["pago_em"])}
    if res["em_atraso"]:
        nums = ", ".join(str(p["parcela"]) for p in res["em_atraso"])
        res["pendencias"].append(f"{len(res['em_atraso'])} parcela(s) vencida(s) sem pagamento ({nums}): risco de "
                                 "rescisão; a contadora decide antes de emitir a guia do mês")
    if res["parcela_do_mes"] is None:
        proxima = max(vistos) + 1 if vistos else 1
        res["avisos"].append(f"a parcela de {mes} ainda não está na tabela: a próxima esperada é a {proxima}; "
                             "registrar depois de emitir")
        res["proxima_parcela"] = proxima
    elif res["parcela_do_mes"]["paga"]:
        res["pendencias"].append(f"a parcela de {mes} já está paga: não emitir de novo")
    if res["pendencias"]:
        res["situacao"] = "pendente"
    return res


def registrar(texto, negociacao, parcela, vencimento, valor_guia):
    linhas = ler(texto)
    base = next((l for l in linhas if l["negociacao"] == negociacao), None)
    if base is None:
        raise ErroParcela(f"negociação {negociacao} não está na tabela")
    if any(l["negociacao"] == negociacao and l["parcela"] == parcela for l in linhas):
        raise ErroParcela(f"parcela {parcela} já registrada")
    saida = io.StringIO()
    w = csv.writer(saida, lineterminator="\n")
    w.writerow(COLUNAS)
    for l in linhas + [{"negociacao": negociacao, "modalidade": base["modalidade"],
                        "situacao_conta": base["situacao_conta"], "parcela": parcela,
                        "vencimento": vencimento, "valor": valor_guia, "pago_em": None}]:
        w.writerow([l["negociacao"], l["modalidade"], l["situacao_conta"], l["parcela"],
                    l["vencimento"].isoformat() if l["vencimento"] else "",
                    f"{l['valor']:.2f}" if l["valor"] is not None else "",
                    l["pago_em"].isoformat() if l["pago_em"] else ""])
    return saida.getvalue()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("conferir")
    c.add_argument("--parcelas", required=True, type=Path)
    c.add_argument("--mes", required=True)
    c.add_argument("--negociacao")
    c.add_argument("--hoje")
    c.add_argument("--saida", type=Path)
    r = sub.add_parser("registrar")
    r.add_argument("--parcelas", required=True, type=Path)
    r.add_argument("--negociacao", required=True)
    r.add_argument("--parcela", required=True, type=int)
    r.add_argument("--vencimento", required=True)
    r.add_argument("--valor", required=True)
    a = ap.parse_args(argv)
    try:
        if a.cmd == "conferir":
            hoje = data_iso(a.hoje, "hoje") if a.hoje else date.today()
            res = conferir(ler(a.parcelas.read_text(encoding="utf-8")), a.mes, hoje, a.negociacao)
            texto = json.dumps(res, ensure_ascii=False, indent=2)
            if a.saida:
                a.saida.write_text(texto + "\n", encoding="utf-8")
            print(texto)
            return 0 if res["situacao"] == "ok" else 1
        novo = registrar(a.parcelas.read_text(encoding="utf-8"), a.negociacao, a.parcela,
                         data_iso(a.vencimento, "vencimento"), valor(a.valor, "valor"))
        a.parcelas.write_text(novo, encoding="utf-8")
        print(f"parcela {a.parcela} registrada em {a.parcelas.name}")
        return 0
    except (ErroParcela, OSError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
