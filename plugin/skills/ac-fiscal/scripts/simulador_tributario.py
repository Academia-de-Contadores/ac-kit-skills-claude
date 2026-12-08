#!/usr/bin/env python3
"""Simulador de tributos do Lucro Presumido e do Lucro Real (FIS-74, 75, 76, 79 e 80).

Tabela: dados/presumido-real-2026.json (Perguntão PJ 2026 e LC 224/2025). Só 2026:
em 2027 entra a CBS e o script recusa até existir a tabela de 2027.

Lucro Presumido (período de 1 a 3 meses):
  base IRPJ = receita x presunção da atividade; a parte da receita acima do limite do
              período (R$ 5 milhões por ano, proporcional aos meses) usa a presunção
              com acréscimo de 10% (LC 224/2025, IRPJ desde 01/01/2026)
  IRPJ = base x 15% + adicional de 10% sobre a base acima de R$ 20.000 x meses
  base CSLL = receita x presunção da CSLL (acréscimo de 10% só a partir de 01/04/2026)
  CSLL = base x 9%
  PIS e Cofins cumulativos = receita do mês x 0,65% e 3%
Lucro Real: IRPJ e CSLL sobre o lucro informado (da DRE, com adições e exclusões já
feitas pela contadora); PIS 1,65% e Cofins 7,6% sobre a receita menos a base de créditos.
ISS e ICMS: só com alíquota ou valor conferido pela contadora.

O lado do Simples Nacional NÃO é calculado (Anexos fora da base, LACUNA DE FONTE
OFICIAL): entra como valor do DAS tirado do PGDAS-D ou do Domínio, só para comparar.
Todo resultado é ESTIMATIVA para a contadora conferir; não é promessa de economia.

Uso:
  python3 simulador_tributario.py --entrada simulacao.json
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
DADOS = SKILL / "dados" / "presumido-real-2026.json"
CENTAVO = Decimal("0.01")


def carregar(caminho: Path = DADOS) -> dict:
    return json.loads(Path(caminho).read_text(encoding="utf-8"))


def _dec(valor, nome: str = "valor") -> Decimal:
    if valor is None or str(valor).strip() == "":
        raise ValueError(f"{nome} vazio")
    if isinstance(valor, Decimal):
        return valor
    texto = str(valor).strip().replace("R$", "").replace(" ", "")
    pct = texto.endswith("%")
    texto = texto.rstrip("%")
    if "," in texto:
        texto = texto.replace(".", "").replace(",", ".")
    numero = Decimal(texto)
    return numero / 100 if pct else numero


def _q(valor: Decimal) -> Decimal:
    return valor.quantize(CENTAVO, rounding=ROUND_HALF_UP)


def _checar_ano(inicio: date, dados: dict) -> None:
    fim = date.fromisoformat(dados["vigencia"]["fim"])
    if inicio > fim or inicio < date.fromisoformat(dados["vigencia"]["inicio"]):
        raise ValueError(f"período {inicio.isoformat()} fora da tabela {dados['arquivo']} "
                         f"(2027 tem CBS no lugar de PIS e Cofins: falta a tabela de 2027)")


def _imposto_adicional(base: Decimal, meses: int, dados: dict) -> tuple[Decimal, Decimal]:
    irpj = dados["irpj"]
    normal = _q(base * _dec(irpj["aliquota"]))
    limite = _dec(irpj["limite_adicional_mensal"]) * meses
    adicional = _q(max(base - limite, Decimal("0")) * _dec(irpj["adicional"]))
    return normal, adicional


def presumido(receitas: dict, meses: int, inicio: date, receita_mes=None, iss_aliquota=None,
              icms=None, dados: dict | None = None) -> dict:
    """receitas = {atividade: receita do período}; atividade é chave de presuncao_irpj."""
    dados = dados or carregar()
    _checar_ano(inicio, dados)
    if not 1 <= meses <= 3:
        raise ValueError("Lucro Presumido: período de 1 a 3 meses (IRPJ e CSLL são trimestrais)")
    avisos: list[str] = []
    valores = {a: _q(_dec(v, a)) for a, v in receitas.items()}
    for atividade in valores:
        if atividade not in dados["presuncao_irpj"]:
            raise ValueError(f"atividade '{atividade}' sem percentual na tabela: a contadora informa a presunção")
    total = sum(valores.values(), Decimal("0"))
    maj = dados["presuncao_majorada"]
    limite = _q(_dec(maj["limite_anual"]) * meses / 12)
    excedente = max(total - limite, Decimal("0"))
    fator_exc = (excedente / total) if total else Decimal("0")
    acrescimo = 1 + _dec(maj["acrescimo"])
    usa_irpj = inicio >= date.fromisoformat(maj["inicio_irpj"])
    usa_csll = inicio >= date.fromisoformat(maj["inicio_csll"])
    if excedente and len(valores) > 1:
        avisos.append("mais de uma atividade: o excedente do limite foi rateado pela receita de cada uma (a contadora confere)")
    base_irpj = base_csll = Decimal("0")
    detalhe = []
    for atividade, receita in valores.items():
        p_irpj = _dec(dados["presuncao_irpj"][atividade])
        p_csll = _dec(dados["presuncao_csll"][atividade])
        parte_exc = _q(receita * fator_exc) if excedente else Decimal("0")
        parte_normal = receita - parte_exc
        b_irpj = _q(parte_normal * p_irpj) + (_q(parte_exc * p_irpj * acrescimo) if usa_irpj else _q(parte_exc * p_irpj))
        b_csll = _q(parte_normal * p_csll) + (_q(parte_exc * p_csll * acrescimo) if usa_csll else _q(parte_exc * p_csll))
        base_irpj += b_irpj
        base_csll += b_csll
        detalhe.append({"atividade": atividade, "receita": f"{receita}", "ate_o_limite": f"{parte_normal}",
                        "excedente": f"{parte_exc}", "presuncao_irpj": f"{p_irpj}", "presuncao_csll": f"{p_csll}",
                        "base_irpj": f"{b_irpj}", "base_csll": f"{b_csll}"})
    if excedente and not usa_csll:
        avisos.append("período antes de 01/04/2026: a CSLL ainda não tem o acréscimo da LC 224/2025")
    irpj, adicional = _imposto_adicional(base_irpj, meses, dados)
    csll = _q(base_csll * _dec(dados["csll"]["aliquota"]))
    base_mensal = _q(_dec(receita_mes, "receita_mes")) if receita_mes is not None else total
    pis = _q(base_mensal * _dec(dados["pis_cofins"]["cumulativo"]["pis"]))
    cofins = _q(base_mensal * _dec(dados["pis_cofins"]["cumulativo"]["cofins"]))
    linhas = {"IRPJ": irpj, "IRPJ adicional": adicional, "CSLL": csll, "PIS": pis, "COFINS": cofins}
    if iss_aliquota is not None:
        linhas["ISS"] = _q(base_mensal * _dec(iss_aliquota, "iss_aliquota"))
    else:
        avisos.append("ISS fora da conta: falta a alíquota do município conferida")
    if icms is not None:
        linhas["ICMS (informado)"] = _q(_dec(icms, "icms"))
    return {
        "regime": "Lucro Presumido", "inicio": inicio.isoformat(), "meses": meses,
        "receita_periodo": f"{total}", "receita_base_mensal": f"{base_mensal}",
        "limite_majorada_periodo": f"{limite}", "excedente": f"{_q(excedente)}",
        "atividades": detalhe, "base_irpj": f"{_q(base_irpj)}", "base_csll": f"{_q(base_csll)}",
        "tributos": {k: f"{v}" for k, v in linhas.items()},
        "total": f"{_q(sum(linhas.values(), Decimal('0')))}",
        "avisos": avisos, "natureza": "ESTIMATIVA",
    }


def real(receita, lucro, meses: int, inicio: date, base_creditos="0", iss_aliquota=None, icms=None,
         dados: dict | None = None) -> dict:
    dados = dados or carregar()
    _checar_ano(inicio, dados)
    if not 1 <= meses <= 12:
        raise ValueError("Lucro Real: período de 1 a 12 meses")
    avisos = ["lucro informado pela contadora (DRE com adições, exclusões e compensação já feitas)"]
    rec = _q(_dec(receita, "receita"))
    luc = _q(_dec(lucro, "lucro"))
    cred = _q(_dec(base_creditos, "base_creditos"))
    base = max(luc, Decimal("0"))
    if luc < 0:
        avisos.append("prejuízo no período: IRPJ e CSLL zerados; compensação futura é decisão da contadora")
    irpj, adicional = _imposto_adicional(base, meses, dados)
    csll = _q(base * _dec(dados["csll"]["aliquota"]))
    nc = dados["pis_cofins"]["nao_cumulativo"]
    pis = _q(max(rec - cred, Decimal("0")) * _dec(nc["pis"]))
    cofins = _q(max(rec - cred, Decimal("0")) * _dec(nc["cofins"]))
    if cred == 0:
        avisos.append("sem base de créditos de PIS e Cofins: o valor fica acima do real se a empresa tiver créditos")
    linhas = {"IRPJ": irpj, "IRPJ adicional": adicional, "CSLL": csll, "PIS": pis, "COFINS": cofins}
    if iss_aliquota is not None:
        linhas["ISS"] = _q(rec * _dec(iss_aliquota, "iss_aliquota"))
    if icms is not None:
        linhas["ICMS (informado)"] = _q(_dec(icms, "icms"))
    return {
        "regime": "Lucro Real", "inicio": inicio.isoformat(), "meses": meses, "receita": f"{rec}",
        "lucro": f"{luc}", "base_creditos": f"{cred}", "tributos": {k: f"{v}" for k, v in linhas.items()},
        "total": f"{_q(sum(linhas.values(), Decimal('0')))}", "avisos": avisos, "natureza": "ESTIMATIVA",
    }


def comparar(simples_informado, outro: dict) -> dict:
    """Diferença entre o DAS informado (PGDAS-D ou Domínio) e o total do outro regime."""
    s = _q(_dec(simples_informado, "simples_informado"))
    t = _q(_dec(outro["total"]))
    return {"simples_informado": f"{s}", outro["regime"]: f"{t}", "diferenca_simples_menos_outro": f"{s - t}",
            "leitura": "Sob estas premissas, o regime com menor valor estimado é "
                       + ("o " + outro["regime"] if t < s else "o Simples Nacional" if s < t else "nenhum (empate)")
                       + ". Estimativa para a contadora conferir; não é promessa de economia."}


def rodar(pedido: dict) -> dict:
    inicio = date.fromisoformat(pedido["inicio"])
    meses = int(pedido.get("meses", 3))
    resultado: dict = {}
    if pedido.get("presumido"):
        p = pedido["presumido"]
        resultado["presumido"] = presumido(p["receitas"], meses, inicio, p.get("receita_mes"),
                                           p.get("iss_aliquota"), p.get("icms"))
    if pedido.get("real"):
        r = pedido["real"]
        resultado["real"] = real(r["receita"], r["lucro"], meses, inicio, r.get("base_creditos", "0"),
                                 r.get("iss_aliquota"), r.get("icms"))
    if pedido.get("simples_informado") is not None:
        for chave in ("presumido", "real"):
            if chave in resultado:
                resultado[f"comparacao_{chave}"] = comparar(pedido["simples_informado"], resultado[chave])
    if not resultado:
        raise ValueError("informe 'presumido' e/ou 'real' no pedido")
    return resultado


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--entrada", type=Path, required=True,
                    help='JSON: {"inicio": "2026-01-01", "meses": 3, "presumido": {"receitas": '
                         '{"servicos_em_geral": "..."}, "receita_mes": "...", "iss_aliquota": "0.05"}, '
                         '"real": {...}, "simples_informado": "..."}')
    args = ap.parse_args(argv)
    try:
        print(json.dumps(rodar(json.loads(args.entrada.read_text(encoding="utf-8"))), ensure_ascii=False, indent=2))
    except (ValueError, KeyError, ArithmeticError) as erro:
        print(f"ERRO: {erro}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
