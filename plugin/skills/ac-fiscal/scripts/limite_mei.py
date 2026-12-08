#!/usr/bin/env python3
"""Limite de faturamento do MEI: quanto usou, quanto falta e o resumo de 4 linhas.

Usado pelo FIS-02 (diagnóstico do cliente novo) e pelo FIS-03 (rotina dos dias 5 e 25).
Os limites vêm de dados/mei-limite-2026.json (LC 123/2006, art. 18-A, com a LC 238/2026).
O alerta de 80% é regra do escritório, não da lei.

O script não decide nada: acima do limite ele só marca para a contadora decidir
(desenquadramento ou migração para ME é outro serviço).

Uso:
  python3 limite_mei.py --ano 2026 --receitas 6000,6500,7200 [--mes-inicio 3]
  python3 limite_mei.py --ano 2026 --receitas 6000,6500 --resumo --nome "Negócio" \
      --mes "11/2026" --alerta "Preparar as regras de 2027"
  python3 limite_mei.py --entrada controle.json        (lista de clientes; saída JSON)
"""
from __future__ import annotations

import argparse
import json
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
DADOS = SKILL / "dados" / "mei-limite-2026.json"
CENTAVO = Decimal("0.01")


def carregar(caminho: Path = DADOS) -> dict:
    return json.loads(Path(caminho).read_text(encoding="utf-8"))


def _dec(valor) -> Decimal:
    if isinstance(valor, Decimal):
        return valor
    texto = str(valor).strip().replace("R$", "").replace(" ", "")
    if "," in texto:  # formato brasileiro 1.234,56
        texto = texto.replace(".", "").replace(",", ".")
    return Decimal(texto)


def _reais(valor: Decimal) -> str:
    q = valor.quantize(CENTAVO, rounding=ROUND_HALF_UP)
    inteiro, _, cent = f"{q:.2f}".partition(".")
    sinal = "-" if inteiro.startswith("-") else ""
    inteiro = inteiro.lstrip("-")
    grupos = []
    while inteiro:
        grupos.insert(0, inteiro[-3:])
        inteiro = inteiro[:-3]
    return f"{sinal}R$ {'.'.join(grupos)},{cent}"


def limite_do_ano(ano: int, mes_inicio: int | None = None, dados: dict | None = None) -> tuple[Decimal, list[str]]:
    """Limite que vale para o cliente no ano. mes_inicio = mês de abertura, se abriu no próprio ano."""
    dados = dados or carregar()
    linha = (dados.get("limites") or {}).get(str(ano))
    if not linha:
        raise ValueError(f"sem limite do MEI para {ano} em {DADOS.name}: conferir a norma e acrescentar a linha")
    avisos: list[str] = []
    if mes_inicio is None:
        limite = _dec(linha["anual"])
    else:
        if not 1 <= int(mes_inicio) <= 12:
            raise ValueError("mes_inicio precisa ser de 1 a 12")
        meses = 13 - int(mes_inicio)
        limite = (_dec(linha["mensal_inicio_atividade"]) * meses).quantize(CENTAVO, rounding=ROUND_HALF_UP)
        avisos.append(f"limite proporcional: {meses} meses x {_reais(_dec(linha['mensal_inicio_atividade']))}")
    if not linha.get("conferido", False) and mes_inicio is not None:
        avisos.append(f"o limite proporcional de {ano} não foi conferido no texto da lei: a contadora confere antes de usar")
    return limite, avisos


def situacao(receitas, ano: int, mes_inicio: int | None = None, dados: dict | None = None) -> dict:
    """Acumulado do ano, limite, % usado, quanto falta e o status para o alerta."""
    dados = dados or carregar()
    valores = [_dec(r) for r in receitas]
    if any(v < 0 for v in valores):
        raise ValueError("receita negativa: conferir o lançamento (estorno vai em linha à parte)")
    acumulado = sum(valores, Decimal("0"))
    limite, avisos = limite_do_ano(ano, mes_inicio, dados)
    alerta = _dec(dados.get("alerta_escritorio", "0.80"))
    usado = (acumulado / limite) if limite else Decimal("0")
    if usado > 1:
        status = "acima_do_limite"
        avisos.append("receita acima do limite: parar e avisar a contadora (desenquadramento ou migração é decisão dela)")
    elif usado >= alerta:
        status = "atencao"
        avisos.append(f"passou de {int(alerta * 100)}% do limite: avisar a contadora e preparar o alerta do dia 25")
    else:
        status = "ok"
    return {
        "ano": ano,
        "meses_informados": len(valores),
        "acumulado": f"{acumulado.quantize(CENTAVO)}",
        "limite": f"{limite.quantize(CENTAVO)}",
        "usado_pct": f"{(usado * 100).quantize(CENTAVO, rounding=ROUND_HALF_UP)}",
        "falta": f"{max(limite - acumulado, Decimal('0')).quantize(CENTAVO)}",
        "status": status,
        "avisos": avisos,
    }


def resumo_4_linhas(nome: str, mes: str, faturado_mes, sit: dict, alerta: str) -> str:
    """Resumo do dia 25 no modelo do FIS-03 (passo 3)."""
    return "\n".join([
        f"Resumo de {mes} · {nome}",
        f"1. Faturou no mês: {_reais(_dec(faturado_mes))}",
        f"2. Acumulado no ano: {_reais(_dec(sit['acumulado']))}",
        f"3. Falta para o limite: {_reais(_dec(sit['falta']))} ({sit['usado_pct'].replace('.', ',')}% do limite usado)",
        f"4. Alerta do mês: {alerta.strip()}",
    ])


def _lista(texto: str) -> list[str]:
    separador = ";" if ";" in texto else ","
    return [x.strip() for x in texto.split(separador) if x.strip()]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--ano", type=int)
    ap.add_argument("--receitas", help="receitas do mês, separadas por vírgula (ponto decimal) ou por ';' (formato 1.234,56)")
    ap.add_argument("--mes-inicio", type=int, help="mês de abertura, se o MEI abriu no próprio ano")
    ap.add_argument("--resumo", action="store_true", help="imprime o resumo de 4 linhas do dia 25")
    ap.add_argument("--nome", default="[nome do negócio]")
    ap.add_argument("--mes", default="[mês]")
    ap.add_argument("--alerta", default="[uma frase]")
    ap.add_argument("--entrada", type=Path, help="JSON com {ano, clientes: [{nome, receitas, mes_inicio?, alerta?}]}")
    args = ap.parse_args(argv)
    try:
        if args.entrada:
            pedido = json.loads(args.entrada.read_text(encoding="utf-8"))
            saida = []
            for cli in pedido.get("clientes", []):
                sit = situacao(cli["receitas"], int(pedido["ano"]), cli.get("mes_inicio"))
                item = {"nome": cli["nome"], **sit}
                if cli.get("alerta") and cli.get("receitas"):
                    item["resumo"] = resumo_4_linhas(cli["nome"], pedido.get("mes", "[mês]"), cli["receitas"][-1],
                                                     sit, cli["alerta"])
                saida.append(item)
            print(json.dumps({"ano": pedido["ano"], "clientes": saida}, ensure_ascii=False, indent=2))
            return 0
        if args.ano is None or args.receitas is None:
            ap.error("informe --ano e --receitas, ou --entrada")
        receitas = _lista(args.receitas)
        sit = situacao(receitas, args.ano, args.mes_inicio)
        if args.resumo:
            print(resumo_4_linhas(args.nome, args.mes, receitas[-1] if receitas else "0", sit, args.alerta))
            for aviso in sit["avisos"]:
                print(f"AVISO: {aviso}", file=sys.stderr)
        else:
            print(json.dumps(sit, ensure_ascii=False, indent=2))
    except (ValueError, KeyError) as erro:
        print(f"ERRO: {erro}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
