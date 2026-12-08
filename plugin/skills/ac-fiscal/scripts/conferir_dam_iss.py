#!/usr/bin/env python3
"""Confere o DAM do ISS de Curitiba contra as NFS-e do mês (POP FIS-34).

Lê a planilha das notas da competência (modelo: modelos/FIS-34-notas-do-mes.exemplo.csv
da ac-fiscal, ou o relatório do ISS Curitiba salvo em CSV) e devolve o ISS que
entra no DAM NFS-e: soma do ISS das notas normais sem retenção. Nota com ISS retido pelo
tomador fica fora (o tomador recolhe). Cliente do Simples ou MEI não leva DAM à parte:
o ISS vai no DAS (LC 123/2006, art. 13, VIII; MEI no DAS-MEI, art. 18-A).

O script não sabe a alíquota de cada serviço: usa a que está na nota e só confere a conta
(valor do serviço x alíquota = ISS da nota). Quem decide se a alíquota está certa é a contadora.

uso:
  conferir_dam_iss.py --notas notas.csv --competencia 2026-11 --regime presumido \
      [--valor-dam 150,00] [--saida conferencia-dam.json]

Sai 0 sem pendência (ou mês sem nota), 1 com pendência ou cliente que não leva DAM, 2 em erro.
"""
import argparse
import csv
import io
import json
import sys
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

CENTAVO = Decimal("0.01")
SEM_DAM = {"simples", "mei"}
COLUNAS = ["numero", "data_emissao", "valor_servico", "aliquota", "valor_iss", "iss_retido", "situacao"]
SITUACOES = {"normal", "cancelada", "substituida"}


class ErroDam(Exception):
    pass


def valor(texto, campo="valor"):
    t = str(texto or "").strip().replace("R$", "").replace(" ", "")
    if not t:
        raise ErroDam(f"{campo} vazio")
    if "," in t:
        t = t.replace(".", "").replace(",", ".")
    try:
        return Decimal(t)
    except InvalidOperation:
        raise ErroDam(f"{campo} inválido: {texto!r}")


def sim(texto):
    return str(texto or "").strip().lower() in {"s", "sim", "true", "1", "x"}


def ler_notas(texto):
    leitor = csv.DictReader(io.StringIO(texto.lstrip("﻿")))
    faltam = [c for c in COLUNAS if c not in (leitor.fieldnames or [])]
    if faltam:
        raise ErroDam(f"faltam colunas na planilha: {', '.join(faltam)}")
    notas = []
    for n, linha in enumerate(leitor, start=2):
        if not any((v or "").strip() for v in linha.values()):
            continue
        situacao = (linha["situacao"] or "normal").strip().lower()
        if situacao not in SITUACOES:
            raise ErroDam(f"linha {n}: situacao {situacao!r} (use normal, cancelada ou substituida)")
        data = (linha["data_emissao"] or "").strip()
        if len(data) != 10 or data[4] != "-" or data[7] != "-":
            raise ErroDam(f"linha {n}: data_emissao precisa ser AAAA-MM-DD")
        notas.append({
            "linha": n,
            "numero": (linha["numero"] or "").strip(),
            "data_emissao": data,
            "valor_servico": valor(linha["valor_servico"], f"linha {n}: valor_servico"),
            "aliquota": valor(linha["aliquota"], f"linha {n}: aliquota"),
            "valor_iss": valor(linha["valor_iss"], f"linha {n}: valor_iss"),
            "iss_retido": sim(linha["iss_retido"]),
            "situacao": situacao,
        })
    return notas


def conferir(notas, competencia, regime, valor_dam=None):
    regime = (regime or "").strip().lower()
    res = {"competencia": competencia, "regime": regime, "notas": [], "pendencias": [], "avisos": [],
           "iss_dam": "0.00", "iss_retido_tomador": "0.00", "valor_dam": None, "situacao": "ok"}
    if regime in SEM_DAM:
        res["situacao"] = "nao_emitir"
        res["pendencias"].append(f"cliente do regime {regime}: o ISS vai no DAS (LC 123/2006, art. 13, VIII; MEI no DAS-MEI, art. 18-A): "
                                 "não emitir DAM NFS-e à parte")
        return res
    iss_dam = Decimal("0")
    retido = Decimal("0")
    vistos = set()
    for nota in notas:
        item = {k: (str(v) if isinstance(v, Decimal) else v) for k, v in nota.items()}
        item["entra_no_dam"] = False
        if nota["numero"] in vistos:
            res["pendencias"].append(f"nota {nota['numero']} repetida na planilha")
        vistos.add(nota["numero"])
        if nota["data_emissao"][:7] != competencia:
            res["pendencias"].append(f"nota {nota['numero']} de {nota['data_emissao']} fora da competência {competencia}")
        if nota["situacao"] != "normal":
            res["pendencias"].append(f"nota {nota['numero']} {nota['situacao']}: a contadora confere antes de emitir o DAM")
            res["notas"].append(item)
            continue
        conta = (nota["valor_servico"] * nota["aliquota"] / 100).quantize(CENTAVO, ROUND_HALF_UP)
        item["iss_calculado"] = str(conta)
        if abs(conta - nota["valor_iss"]) > CENTAVO:
            res["pendencias"].append(f"nota {nota['numero']}: ISS da nota {nota['valor_iss']} não bate com "
                                     f"{nota['valor_servico']} x {nota['aliquota']}% = {conta}")
        if nota["iss_retido"]:
            retido += nota["valor_iss"]
            res["avisos"].append(f"nota {nota['numero']} com ISS retido pelo tomador: fica fora do DAM do prestador")
        else:
            iss_dam += nota["valor_iss"]
            item["entra_no_dam"] = True
        res["notas"].append(item)
    res["iss_dam"] = str(iss_dam.quantize(CENTAVO))
    res["iss_retido_tomador"] = str(retido.quantize(CENTAVO))
    if not notas:
        res["situacao"] = "sem_dam"
        res["avisos"].append("nenhuma NFS-e na competência: não há DAM NFS-e a emitir")
        return res
    if valor_dam is not None:
        res["valor_dam"] = str(valor_dam.quantize(CENTAVO))
        if abs(valor_dam - iss_dam) > CENTAVO:
            res["pendencias"].append(f"DAM de {valor_dam} não bate com o ISS das notas, {iss_dam.quantize(CENTAVO)}")
    if res["pendencias"]:
        res["situacao"] = "pendente"
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--notas", required=True, type=Path)
    ap.add_argument("--competencia", required=True)
    ap.add_argument("--regime", required=True)
    ap.add_argument("--valor-dam")
    ap.add_argument("--saida", type=Path)
    a = ap.parse_args(argv)
    try:
        if len(a.competencia) != 7 or a.competencia[4] != "-":
            raise ErroDam("competência precisa ser AAAA-MM")
        notas = ler_notas(a.notas.read_text(encoding="utf-8"))
        dam = valor(a.valor_dam, "valor do DAM") if a.valor_dam else None
        res = conferir(notas, a.competencia, a.regime, dam)
    except (ErroDam, OSError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    texto = json.dumps(res, ensure_ascii=False, indent=2)
    if a.saida:
        a.saida.write_text(texto + "\n", encoding="utf-8")
    print(texto)
    return 0 if res["situacao"] in {"ok", "sem_dam"} else 1


if __name__ == "__main__":
    sys.exit(main())
