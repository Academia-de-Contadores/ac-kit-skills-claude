#!/usr/bin/env python3
"""Confere a linha digitável de uma guia baixada contra o valor e o vencimento esperados.

A IA lê a linha digitável do PDF da guia e passa como texto. O script confere:
  boleto bancário (47 dígitos): dígitos verificadores dos 3 campos (módulo 10),
      dígito verificador geral (módulo 11), valor embutido (últimos 10 dígitos,
      em centavos) e vencimento pelo fator (4 dígitos).
  guia de arrecadação (48 dígitos, começa com 8): os 4 blocos de 11 dígitos mais
      DV (módulo 10 ou 11, conforme o 3º dígito), o DV geral e o valor embutido
      (quando o 3º dígito diz valor efetivo). Esta guia não tem fator de
      vencimento: o vencimento não é conferido pela linha.

Regras técnicas públicas da FEBRABAN (cobrança bancária e arrecadação de
convênios). LACUNA DE FONTE OFICIAL na base para a especificação FEBRABAN: as
constantes estão em `dados/febraban-linha-digitavel.json` e as contas em
testes independentes. Linha que não fecha os DVs vem como INVALIDA (quase
sempre erro de leitura): peça a linha de novo ou leia a guia com a contadora.

Uso:
  conferir_guia.py conferir --linha "<linha digitável>" --valor 1450,00 --vencimento 2026-12-10
                   [--vencimento-impresso 2026-12-10] [--hoje AAAA-MM-DD]
  conferir_guia.py decodificar --linha "<linha digitável>" [--hoje AAAA-MM-DD]

Saída em JSON com situacao OK, DIVERGE (DVs certos, valor ou vencimento
diferentes) ou INVALIDA; sai 0 só em OK. Só biblioteca padrão.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation
from pathlib import Path

DADOS = json.loads((Path(__file__).resolve().parent.parent / "dados" / "febraban-linha-digitavel.json")
                   .read_text(encoding="utf-8"))
_FV = DADOS["fator_vencimento"]
BASE_1 = date.fromisoformat(_FV["base_ciclo_1"])
INICIO_2 = date.fromisoformat(_FV["inicio_ciclo_2"])
FATOR_INICIO_2 = _FV["fator_inicio_ciclo_2"]
FATOR_MAX = _FV["fator_maximo"]
ARR = DADOS["arrecadacao"]


class ErroLinha(Exception):
    pass


def so_digitos(texto: str) -> str:
    return re.sub(r"\D", "", texto or "")


def modulo_10(digitos: str) -> int:
    """Pesos 2,1,2,1... da direita para a esquerda; produto maior que 9 soma os dois algarismos."""
    soma = 0
    for i, c in enumerate(reversed(digitos)):
        produto = int(c) * (2 if i % 2 == 0 else 1)
        soma += produto - 9 if produto > 9 else produto
    return (10 - soma % 10) % 10


def modulo_11_boleto(digitos: str) -> int:
    """Pesos 2 a 9 da direita para a esquerda; DV 0, 10 ou 11 vira 1."""
    soma = sum(int(c) * (2 + i % 8) for i, c in enumerate(reversed(digitos)))
    dv = 11 - soma % 11
    return 1 if dv in (0, 10, 11) else dv


def modulo_11_arrecadacao(digitos: str) -> int:
    """Pesos 2 a 9; resto 0 ou 1 dá DV 0; senão 11 menos o resto."""
    soma = sum(int(c) * (2 + i % 8) for i, c in enumerate(reversed(digitos)))
    resto = soma % 11
    return 0 if resto in (0, 1) else 11 - resto


def data_do_fator(fator: int) -> list[date]:
    """Datas possíveis do fator (um por ciclo)."""
    if fator == 0:
        return []
    achadas = []
    if 1 <= fator <= FATOR_MAX:
        achadas.append(BASE_1 + timedelta(days=fator))
    if FATOR_INICIO_2 <= fator <= FATOR_MAX:
        achadas.append(INICIO_2 + timedelta(days=fator - FATOR_INICIO_2))
    return achadas


def fator_da_data(d: date) -> int:
    if d >= INICIO_2:
        return FATOR_INICIO_2 + (d - INICIO_2).days
    return (d - BASE_1).days


def para_decimal(texto) -> Decimal:
    s = str(texto).strip().replace("R$", "").replace(" ", "")
    if "," in s:
        s = s.replace(".", "").replace(",", ".")
    try:
        v = Decimal(s)
    except InvalidOperation:
        raise ErroLinha(f"valor '{texto}' não é número")
    if v != v.quantize(Decimal("0.01")):
        raise ErroLinha(f"valor '{texto}' tem mais de 2 casas")
    return v.quantize(Decimal("0.01"))


def para_data(texto) -> date:
    s = str(texto).strip()
    m = re.fullmatch(r"(\d{2})/(\d{2})/(\d{4})", s)
    try:
        return date(int(m.group(3)), int(m.group(2)), int(m.group(1))) if m else date.fromisoformat(s)
    except ValueError:
        raise ErroLinha(f"data '{texto}' inválida (use AAAA-MM-DD ou DD/MM/AAAA)")


def _decodificar_boleto(d: str, hoje: date) -> dict:
    campos = [(d[0:9], d[9]), (d[10:20], d[20]), (d[21:31], d[31])]
    dvs = []
    for i, (corpo, dv) in enumerate(campos, 1):
        esperado = modulo_10(corpo)
        dvs.append({"campo": f"DV do campo {i}", "lido": int(dv), "calculado": esperado, "ok": esperado == int(dv)})
    livre = d[4:9] + d[10:20] + d[21:31]
    sem_dv = d[0:4] + d[33:47] + livre
    geral = modulo_11_boleto(sem_dv)
    dvs.append({"campo": "DV geral", "lido": int(d[32]), "calculado": geral, "ok": geral == int(d[32])})
    fator = int(d[33:37])
    candidatas = data_do_fator(fator)
    venc = min(candidatas, key=lambda x: abs((x - hoje).days)) if candidatas else None
    valor = Decimal(int(d[37:47])) / 100
    return {"tipo": "boleto", "banco": d[0:3], "moeda": d[3], "dvs": dvs, "fator": fator,
            "valor": valor.quantize(Decimal("0.01")) if valor else None,
            "vencimento": venc, "vencimento_candidatos": candidatas}


def _decodificar_arrecadacao(d: str) -> dict:
    ident = d[2]
    if ident in ARR["modulo_10"]:
        calc = modulo_10
    elif ident in ARR["modulo_11"]:
        calc = modulo_11_arrecadacao
    else:
        raise ErroLinha(f"3º dígito '{ident}' não indica módulo 10 (6, 7) nem módulo 11 (8, 9)")
    dvs, corpo = [], ""
    for i in range(4):
        bloco, dv = d[i * 12:i * 12 + 11], int(d[i * 12 + 11])
        esperado = calc(bloco)
        dvs.append({"campo": f"DV do bloco {i + 1}", "lido": dv, "calculado": esperado, "ok": esperado == dv})
        corpo += bloco
    sem_dv_geral = corpo[:3] + corpo[4:]
    geral = calc(sem_dv_geral)
    dvs.append({"campo": "DV geral", "lido": int(corpo[3]), "calculado": geral, "ok": geral == int(corpo[3])})
    efetivo = ident in ARR["valor_efetivo"]
    valor = (Decimal(int(corpo[4:15])) / 100).quantize(Decimal("0.01")) if efetivo else None
    return {"tipo": "arrecadacao", "segmento": d[1], "dvs": dvs, "valor": valor,
            "valor_e_referencia": not efetivo, "vencimento": None, "vencimento_candidatos": []}


def decodificar(linha: str, hoje: date | None = None) -> dict:
    d = so_digitos(linha)
    hoje = hoje or date.today()
    if len(d) == 47:
        r = _decodificar_boleto(d, hoje)
    elif len(d) == 48 and d[0] == "8":
        r = _decodificar_arrecadacao(d)
    else:
        raise ErroLinha(f"a linha tem {len(d)} dígitos; boleto tem 47 e guia de arrecadação tem 48 (começa com 8)")
    r["linha"] = d
    r["dvs_ok"] = all(x["ok"] for x in r["dvs"])
    return r


def conferir(linha: str, valor=None, vencimento=None, vencimento_impresso=None, hoje: date | None = None) -> dict:
    try:
        r = decodificar(linha, hoje)
    except ErroLinha as erro:
        return {"situacao": "INVALIDA", "motivo": str(erro), "divergencias": []}
    saida = {"linha": r["linha"], "tipo": r["tipo"], "dvs": r["dvs"],
             "valor_na_linha": str(r["valor"]) if r["valor"] is not None else None,
             "vencimento_na_linha": r["vencimento"].isoformat() if r["vencimento"] else None,
             "divergencias": [], "nao_conferido": []}
    if not r["dvs_ok"]:
        errados = [x["campo"] for x in r["dvs"] if not x["ok"]]
        return {**saida, "situacao": "INVALIDA",
                "motivo": "dígito verificador não fecha em " + ", ".join(errados)
                          + ": provável erro de leitura; leia a linha de novo"}
    try:
        esperado_valor = para_decimal(valor) if valor not in (None, "") else None
        esperado_venc = para_data(vencimento) if vencimento not in (None, "") else None
        impresso = para_data(vencimento_impresso) if vencimento_impresso not in (None, "") else None
    except ErroLinha as erro:
        return {**saida, "situacao": "INVALIDA", "motivo": str(erro)}
    div = saida["divergencias"]
    if esperado_valor is not None:
        if r["tipo"] == "arrecadacao" and r["valor_e_referencia"]:
            saida["nao_conferido"].append("valor: a linha traz valor de referência, não valor em reais")
        elif r["valor"] in (None, Decimal("0.00")):
            saida["nao_conferido"].append("valor: a linha não traz valor (paga qualquer valor ou zero)")
        elif r["valor"] != esperado_valor:
            div.append({"campo": "valor", "esperado": str(esperado_valor), "na_linha": str(r["valor"])})
    if esperado_venc is not None:
        if r["tipo"] == "boleto" and r["fator"] != 0:
            cand = r["vencimento_candidatos"]
            if esperado_venc not in cand:
                div.append({"campo": "vencimento", "esperado": esperado_venc.isoformat(),
                            "na_linha": ", ".join(c.isoformat() for c in cand),
                            "fator_esperado": fator_da_data(esperado_venc)})
        else:
            saida["nao_conferido"].append("vencimento: esta linha não traz fator; confira o vencimento impresso")
        if impresso is not None and impresso != esperado_venc:
            div.append({"campo": "vencimento impresso", "esperado": esperado_venc.isoformat(),
                        "na_linha": impresso.isoformat()})
    elif impresso is not None:
        saida["nao_conferido"].append("vencimento impresso sem vencimento esperado para comparar")
    saida["situacao"] = "DIVERGE" if div else "OK"
    return saida


def _json(o):
    if isinstance(o, (date, Decimal)):
        return str(o)
    raise TypeError(type(o))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Confere linha digitável de boleto (47) e guia de arrecadação (48).")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("conferir")
    c.add_argument("--linha", required=True)
    c.add_argument("--valor")
    c.add_argument("--vencimento")
    c.add_argument("--vencimento-impresso")
    c.add_argument("--hoje")
    d = sub.add_parser("decodificar")
    d.add_argument("--linha", required=True)
    d.add_argument("--hoje")
    args = ap.parse_args(argv)
    hoje = date.fromisoformat(args.hoje) if args.hoje else None
    if args.cmd == "conferir":
        saida = conferir(args.linha, args.valor, args.vencimento, args.vencimento_impresso, hoje)
        codigo = 0 if saida["situacao"] == "OK" else 1
    else:
        try:
            saida, codigo = decodificar(args.linha, hoje), 0
        except ErroLinha as erro:
            saida, codigo = {"situacao": "INVALIDA", "motivo": str(erro)}, 1
    print(json.dumps(saida, ensure_ascii=False, indent=2, default=_json))
    return codigo


if __name__ == "__main__":
    sys.exit(main())
