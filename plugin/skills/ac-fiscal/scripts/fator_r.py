#!/usr/bin/env python3
"""Conferência do Fator r no fechamento do Simples (FIS-32).

Faz três contas, com os números do relatório do Simples Nacional do Domínio:
1. Fator r = folha dos 12 meses anteriores / RBT12 (LC 123/2006, art. 18, § 5º-J e § 5º-M),
   e o anexo que resulta (III se igual ou acima de 28%; V se abaixo).
2. Compara com o Fator r que o Domínio mostrou e a RPA com a soma das notas do mês.
3. Folha mínima a informar ao DP = RPA x 28% (regra prática do FIS-32, passo 8).

O script não calcula o DAS: as tabelas dos Anexos não estão na base (LACUNA DE FONTE
OFICIAL). O valor a recolher vem do Domínio ou do PGDAS-D. Gravar e apurar no Domínio
fica com a contadora.

Uso:
  python3 fator_r.py --competencia 2026-11 --rpa 17710,00 --rbt12 210000,00 --folha12 60900,00 \
      [--fator-dominio 29,00] [--notas 17710,00]
  python3 fator_r.py --entrada fechamento.json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
DADOS = SKILL / "dados" / "simples-fator-r-2026.json"
CENTAVO = Decimal("0.01")
QUATRO = Decimal("0.0001")


def carregar(caminho: Path | None = None, competencia: str | None = None) -> dict:
    """Tabela pelo caminho ou pelo ano da competência (dados/simples-fator-r-<ano>.json)."""
    if caminho is None:
        ano = re.search(r"\d{4}", competencia or "")
        caminho = SKILL / "dados" / f"simples-fator-r-{ano.group()}.json" if ano else DADOS
    caminho = Path(caminho)
    if not caminho.is_file():
        raise ValueError(f"sem tabela do Fator r para a competência {competencia}: {caminho.name} não existe")
    return json.loads(caminho.read_text(encoding="utf-8"))


def _dec(valor) -> Decimal:
    if isinstance(valor, Decimal):
        return valor
    texto = str(valor).strip().replace("R$", "").replace("%", "").replace(" ", "")
    if "," in texto:
        texto = texto.replace(".", "").replace(",", ".")
    return Decimal(texto)


def fator_r(folha12, rbt12) -> Decimal:
    folha, receita = _dec(folha12), _dec(rbt12)
    if receita <= 0:
        raise ValueError("RBT12 zerada ou negativa: empresa sem 12 meses de receita, a contadora confere a regra de início")
    if folha < 0:
        raise ValueError("folha negativa: conferir o relatório do Domínio")
    return (folha / receita).quantize(QUATRO, rounding=ROUND_HALF_UP)


def anexo(fr: Decimal, dados: dict | None = None) -> str:
    dados = dados or carregar()
    return "III" if fr >= _dec(dados["limiar_fator_r"]) else "V"


def folha_minima(rpa, dados: dict | None = None) -> Decimal:
    dados = dados or carregar()
    return (_dec(rpa) * _dec(dados["folha_minima_pop"]["percentual"])).quantize(CENTAVO, rounding=ROUND_HALF_UP)


def conferir(competencia: str, rpa, rbt12, folha12, fator_dominio=None, notas=None,
             dados: dict | None = None) -> dict:
    dados = dados or carregar(competencia=competencia)
    limiar = _dec(dados["limiar_fator_r"])
    margem = _dec(dados["margem_alerta"]["pontos"])
    fr = fator_r(folha12, rbt12)
    resultado = {
        "competencia": competencia,
        "rpa": f"{_dec(rpa).quantize(CENTAVO)}",
        "rbt12": f"{_dec(rbt12).quantize(CENTAVO)}",
        "folha12": f"{_dec(folha12).quantize(CENTAVO)}",
        "fator_r": f"{fr}",
        "fator_r_pct": f"{(fr * 100).quantize(CENTAVO)}",
        "anexo": anexo(fr, dados),
        "folha_minima_dp": f"{folha_minima(rpa, dados)}",
        "conferencias": [],
        "pare": [],
        "das": "não calculado: tabelas dos Anexos fora da base; o valor vem do Domínio ou do PGDAS-D",
    }
    if fr < limiar:
        resultado["pare"].append("Fator r abaixo de 28%: a atividade vai para o Anexo V. Avisar a contadora e o DP antes de apurar")
    elif fr - limiar < margem:
        resultado["pare"].append("Fator r a menos de 1 ponto de 28%: avisar a contadora e o DP antes de apurar")
    if fator_dominio is not None:
        dom = _dec(fator_dominio)
        dif = abs(dom - fr * 100)
        situacao = "OK" if dif <= CENTAVO else "DIVERGE"
        resultado["conferencias"].append({"item": "Fator r do Domínio (%)", "documento": f"{dom}",
                                          "script": resultado["fator_r_pct"], "situacao": situacao})
        if situacao == "DIVERGE":
            resultado["pare"].append("Fator r do Domínio diferente do calculado: conferir folha e RBT12 no relatório")
    if notas is not None:
        soma = sum((_dec(n) for n in (notas if isinstance(notas, list) else [notas])), Decimal("0"))
        dif = abs(soma - _dec(rpa))
        situacao = "OK" if dif <= CENTAVO else "DIVERGE"
        resultado["conferencias"].append({"item": "RPA x soma das notas", "documento": f"{soma.quantize(CENTAVO)}",
                                          "script": resultado["rpa"], "situacao": situacao})
        if situacao == "DIVERGE":
            resultado["pare"].append("a receita do relatório não bate com as notas do mês: conferir a importação")
    return resultado


def reais(valor) -> str:
    inteiro, _, cent = f"{_dec(valor).quantize(CENTAVO, rounding=ROUND_HALF_UP):.2f}".partition(".")
    grupos = []
    while inteiro:
        grupos.insert(0, inteiro[-3:])
        inteiro = inteiro[:-3]
    return f"R$ {'.'.join(grupos)},{cent}"


def mensagem_dp(res: dict, cliente: str) -> str:
    valor = reais(res["folha_minima_dp"])
    return (f"Oi! Fechamento do Simples de {cliente}, competência {res['competencia']}: "
            f"o Fator r ficou em {res['fator_r_pct'].replace('.', ',')}% (Anexo {res['anexo']}). "
            f"Para manter o Fator r, a folha do mês precisa ser de pelo menos {valor} "
            f"(receita do mês x 28%). Valor conferido pela contadora antes do envio.")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--competencia")
    ap.add_argument("--rpa")
    ap.add_argument("--rbt12")
    ap.add_argument("--folha12")
    ap.add_argument("--fator-dominio", help="Fator r em % como aparece no relatório do Domínio")
    ap.add_argument("--notas", help="soma ou lista das notas do mês, separadas por ';'")
    ap.add_argument("--cliente", default="[cliente]")
    ap.add_argument("--entrada", type=Path, help="JSON com os mesmos campos")
    args = ap.parse_args(argv)
    try:
        if args.entrada:
            e = json.loads(args.entrada.read_text(encoding="utf-8"))
        else:
            if not all([args.competencia, args.rpa, args.rbt12, args.folha12]):
                ap.error("informe --competencia, --rpa, --rbt12 e --folha12, ou --entrada")
            e = {"competencia": args.competencia, "rpa": args.rpa, "rbt12": args.rbt12, "folha12": args.folha12,
                 "fator_dominio": args.fator_dominio, "cliente": args.cliente,
                 "notas": args.notas.split(";") if args.notas else None}
        res = conferir(e["competencia"], e["rpa"], e["rbt12"], e["folha12"], e.get("fator_dominio"), e.get("notas"))
        res["mensagem_dp"] = mensagem_dp(res, e.get("cliente", "[cliente]"))
        print(json.dumps(res, ensure_ascii=False, indent=2))
    except (ValueError, KeyError) as erro:
        print(f"ERRO: {erro}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
