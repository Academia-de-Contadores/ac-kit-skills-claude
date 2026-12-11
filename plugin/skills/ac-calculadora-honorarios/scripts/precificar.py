#!/usr/bin/env python3
"""Precificação de honorários pelo método da Planilha de Precificação V2.0 (Day).

    custo hora      = (custo da equipe + despesas fixas) / (horas de quem produz x tempo produtivo)
    preço calculado = custo das horas do cliente / (1 - deduções - margem)
    sugerido        = maior entre preço calculado e piso do regime, arredondado para cima de 10 em 10
    adicionais      = horas x custo hora / (1 - deduções - margem), para cima de 10 em 10, sem piso

Os tempos, pisos e fatores vêm de dados/planilha-v2-2026.json (valores de exemplo da
planilha). A entrada pode trocar qualquer um deles pelos do escritório da contadora.

Uso:
    python3 scripts/precificar.py proposta --entrada entrada.json [--csv pasta]
    python3 scripts/precificar.py carteira --entrada entrada.json [--csv pasta]
    python3 scripts/precificar.py desconto --entrada entrada.json --preco 300
    python3 scripts/precificar.py modelo            # imprime um JSON de entrada para preencher
    python3 scripts/precificar.py tabela --faturamento 42000 --funcionarios 3   # tabela praticada do Simples (aula A5)
    python3 scripts/precificar.py urgencia --base 197 [--nivel 3dias]           # régua de urgência do IRPF
    python3 scripts/precificar.py extras [--servico rescisao-extra --quantidade 2 --urgente]
    python3 scripts/precificar.py projeto-6x1 --funcionarios 12 [--convencoes 2] [--implantacao]

Saída: JSON com a conta completa (--saida grava em arquivo) e um resumo em texto no stderr.
Com --csv <pasta>, grava também planilhas (separador ponto e vírgula, decimal com ponto):
    proposta: tabela-precos.csv (cliente, horas_mes, honorario_sugerido, total_proposta)
    carteira: carteira.csv (cliente, regime, horas_mes, honorario_sugerido, honorario_atual, diferenca,
              situacao) e tabela-precos.csv (o mesmo da proposta, sem adicionais: total = sugerido)
Exemplo de entrada em evaluations/exemplos/manual-v2.json.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from decimal import ROUND_CEILING, ROUND_HALF_UP, Decimal
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
DADOS = SKILL / "dados" / "planilha-v2-2026.json"
UM = Decimal("1")
ZERO = Decimal("0")


class ErroEntrada(ValueError):
    pass


def dec(valor, campo: str) -> Decimal:
    if valor is None or valor == "":
        raise ErroEntrada(f"falta o campo {campo}")
    if isinstance(valor, float):
        valor = repr(valor)
    try:
        d = Decimal(str(valor).replace(",", "."))
    except Exception as exc:  # noqa: BLE001
        raise ErroEntrada(f"{campo}: valor inválido ({valor!r})") from exc
    if d < 0:
        raise ErroEntrada(f"{campo}: não pode ser negativo")
    return d


def taxa(valor, campo: str) -> Decimal:
    """Aceita 0.25 ou 25 (por cento)."""
    d = dec(valor, campo)
    return d / 100 if d > 1 else d


def reais(d: Decimal) -> str:
    return str(d.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def para_cima(valor: Decimal, passo: Decimal) -> Decimal:
    return (valor / passo).to_integral_value(rounding=ROUND_CEILING) * passo


def carregar_parametros(entrada: dict) -> dict:
    p = json.loads(DADOS.read_text(encoding="utf-8"))
    troca = entrada.get("parametros") or {}
    for chave in ("piso", "fator_atividade", "fator_complexidade", "adicionais_horas"):
        p[chave].update(troca.get(chave, {}))
    for tarefa, regimes in (troca.get("minutos") or {}).items():
        if tarefa not in p["minutos"]:
            raise ErroEntrada(f"parametros.minutos: tarefa desconhecida {tarefa!r}")
        p["minutos"][tarefa].update(regimes)
    p["_trocados"] = sorted(troca)
    return p


# ------------------------------------------------------------------ custos

def custo_escritorio(entrada: dict, p: dict) -> dict:
    """Custo hora e deduções. Aceita a aba Custos inteira ou custo_hora e deducoes prontos."""
    premissas = []
    if "custo_hora" in entrada:
        custo_hora = dec(entrada["custo_hora"], "custo_hora")
        if "deducoes" not in entrada:
            raise ErroEntrada("com custo_hora pronto, informe também deducoes (imposto + comissões + inadimplência + reserva)")
        deducoes = taxa(entrada["deducoes"], "deducoes")
        horas_prod = dec(entrada["horas_produtivas"], "horas_produtivas") if "horas_produtivas" in entrada else None
        return {"custo_hora": custo_hora, "deducoes": deducoes, "horas_produtivas": horas_prod,
                "custo_total_mensal": None, "ponto_equilibrio": None, "premissas": premissas}

    c = entrada.get("custos")
    if not c:
        raise ErroEntrada("informe custos (equipe, despesas_fixas, percentuais) ou custo_hora e deducoes")
    equipe = c.get("equipe") or []
    if not equipe:
        raise ErroEntrada("custos.equipe vazia: inclua uma linha por pessoa, inclusive a sócia")
    custo_equipe = ZERO
    horas = ZERO
    for i, pessoa in enumerate(equipe):
        nome = f"custos.equipe[{i}]"
        salario = dec(pessoa.get("salario", 0), f"{nome}.salario")
        encargos = taxa(pessoa.get("encargos", 0), f"{nome}.encargos")
        beneficios = dec(pessoa.get("beneficios", 0), f"{nome}.beneficios")
        custo_equipe += salario * (UM + encargos) + beneficios
        if pessoa.get("producao", True):
            horas += dec(pessoa.get("horas_mes"), f"{nome}.horas_mes")
    fixas = c.get("despesas_fixas", 0)
    fixas = sum((dec(v, "custos.despesas_fixas") for v in fixas.values()), ZERO) if isinstance(fixas, dict) \
        else dec(fixas, "custos.despesas_fixas")
    perc = c.get("percentuais") or {}
    if "imposto" not in perc:
        raise ErroEntrada("custos.percentuais.imposto: informe a alíquota efetiva (último DAS / faturamento do mês)")
    if "inadimplencia" not in perc:
        premissas.append("inadimplência 3% (padrão do método)")
    deducoes = (taxa(perc["imposto"], "imposto") + taxa(perc.get("comissoes", 0), "comissoes")
                + taxa(perc.get("inadimplencia", p["padroes_custos"]["inadimplencia"]), "inadimplencia")
                + taxa(perc.get("reserva", 0), "reserva"))
    if "tempo_produtivo" not in c:
        premissas.append("tempo produtivo 75% (padrão do método)")
    produtivo = taxa(c.get("tempo_produtivo", p["padroes_custos"]["tempo_produtivo"]), "tempo_produtivo")
    horas_prod = horas * produtivo
    if horas_prod == 0:
        raise ErroEntrada("ninguém da equipe está como producao=true com horas_mes: sem horas não há custo hora")
    total = custo_equipe + fixas
    pe = total / (UM - deducoes) if deducoes < UM else None
    return {"custo_equipe": custo_equipe, "despesas_fixas": fixas, "custo_total_mensal": total,
            "horas_disponiveis": horas, "tempo_produtivo": produtivo, "horas_produtivas": horas_prod,
            "custo_hora": total / horas_prod, "deducoes": deducoes, "ponto_equilibrio": pe,
            "premissas": premissas}


# ------------------------------------------------------------------ cliente

def norm(texto, campo, opcoes):
    t = str(texto or "").strip().lower()
    t = (t.replace("ç", "c").replace("ú", "u").replace("é", "e").replace("á", "a")
          .replace("simples nacional", "simples").replace("lucro ", ""))
    if t not in opcoes:
        raise ErroEntrada(f"{campo}: use um de {', '.join(opcoes)} (veio {texto!r})")
    return t


def horas_cliente(cli: dict, p: dict) -> dict:
    regime = norm(cli.get("regime"), "regime", p["regimes"])
    atividade = norm(cli.get("atividade", "servicos"), "atividade", list(p["fator_atividade"]))
    complexidade = norm(cli.get("complexidade", "normal"), "complexidade", list(p["fator_complexidade"]))
    deps = {"fiscal": cli.get("fiscal", True), "contabil": cli.get("contabil", True), "dp": cli.get("dp", True)}
    qtd = {
        "apuracao": 1, "obrigacoes_acessorias": 1,
        "notas_emitidas": dec(cli.get("notas_emitidas", 0), "notas_emitidas"),
        "notas_recebidas": dec(cli.get("notas_recebidas", 0), "notas_recebidas"),
        "lancamentos": 1, "fechamento": 1,
        "conciliacao": dec(cli.get("contas", 0), "contas"),
        "prolabore": 1 if cli.get("prolabore", True) else 0,
        "folha": dec(cli.get("funcionarios", 0), "funcionarios"),
        "atendimento": 1,
    }
    fa = Decimal(p["fator_atividade"][atividade])
    fc = Decimal(p["fator_complexidade"][complexidade])
    linhas, total_min = [], ZERO
    for tarefa, par in p["minutos"].items():
        dep = par["departamento"]
        if dep != "gestao" and not deps[dep]:
            continue
        q = Decimal(qtd[tarefa])
        if q == 0:
            continue
        minutos = Decimal(str(par[regime])) * q * fc * (fa if dep == "fiscal" else UM)
        total_min += minutos
        linhas.append({"tarefa": tarefa, "departamento": dep, "quantidade": str(q),
                       "minutos": str(minutos.quantize(Decimal("0.01")))})
    return {"regime": regime, "atividade": atividade, "complexidade": complexidade,
            "horas": total_min / 60, "linhas": linhas}


def preco(custo_horas: Decimal, deducoes: Decimal, margem: Decimal, p: dict) -> Decimal:
    teto = Decimal(p["metodo"]["teto_deducoes_mais_margem"])
    if deducoes + margem >= teto:
        raise ErroEntrada(f"deduções ({reais(deducoes * 100)}%) + margem ({reais(margem * 100)}%) chegam a "
                          f"{reais((deducoes + margem) * 100)}%, acima de 90%: a margem pedida é impossível, use uma menor")
    return custo_horas / (UM - deducoes - margem)


def precificar_cliente(cli: dict, esc: dict, margem: Decimal, p: dict) -> dict:
    h = horas_cliente(cli, p)
    passo = Decimal(p["metodo"]["arredondar_para_cima_de"])
    custo_horas = h["horas"] * esc["custo_hora"]
    calculado = preco(custo_horas, esc["deducoes"], margem, p)
    piso = dec(p["piso"][h["regime"]], f"piso.{h['regime']}")
    usou_piso = calculado < piso
    sugerido = para_cima(max(calculado, piso), passo)
    horas_ad, itens = ZERO, []
    for nome in cli.get("adicionais", []):
        if nome not in p["adicionais_horas"]:
            raise ErroEntrada(f"adicional desconhecido {nome!r}; informe as horas em parametros.adicionais_horas")
        hh = Decimal(p["adicionais_horas"][nome])
        horas_ad += hh
        itens.append({"servico": nome, "horas": str(hh)})
    valor_ad = para_cima(preco(horas_ad * esc["custo_hora"], esc["deducoes"], margem, p), passo) if horas_ad else ZERO
    total = sugerido + valor_ad
    horas_tot = h["horas"] + horas_ad
    lucro = total - total * esc["deducoes"] - horas_tot * esc["custo_hora"]
    deps = {}
    for linha in h["linhas"]:
        deps[linha["departamento"]] = deps.get(linha["departamento"], ZERO) + Decimal(linha["minutos"]) / 60
    return {
        "cliente": cli.get("cliente", "cliente"), "regime": h["regime"], "atividade": h["atividade"],
        "complexidade": h["complexidade"],
        "horas_mes": reais(h["horas"]), "horas_por_departamento": {k: reais(v) for k, v in deps.items()},
        "linhas": h["linhas"], "custo_das_horas": reais(custo_horas), "preco_calculado": reais(calculado),
        "piso_regime": reais(piso), "aplicou_piso": usou_piso, "honorario_sugerido": reais(sugerido),
        "adicionais": itens, "valor_adicionais": reais(valor_ad), "total_proposta": reais(total),
        "demonstrativo": {
            "receita": reais(total), "deducoes": reais(total * esc["deducoes"]),
            "custo_horas": reais(horas_tot * esc["custo_hora"]), "lucro": reais(lucro),
            "margem_real_pct": reais(lucro / total * 100) if total else "0.00",
            "valor_hora_vendida": reais(total / horas_tot) if horas_tot else "0.00",
        },
        "_sugerido": sugerido,
    }


def situacao(atual: Decimal, sugerido: Decimal, p: dict) -> str:
    if atual >= sugerido:
        return "Adequado"
    if atual >= sugerido * Decimal(p["metodo"]["limite_atencao"]):
        return "Atenção"
    return "Abaixo"


# ------------------------------------------------------------------ comandos

def base(entrada: dict) -> tuple[dict, dict, Decimal]:
    p = carregar_parametros(entrada)
    esc = custo_escritorio(entrada, p)
    if "margem" not in entrada:
        raise ErroEntrada("informe margem (margem de lucro desejada; faixa saudável ensinada 15% a 30%)")
    margem = taxa(entrada["margem"], "margem")
    return p, esc, margem


def resumo_escritorio(esc: dict, p: dict, margem: Decimal) -> dict:
    fracoes = {"deducoes", "tempo_produtivo"}
    out = {k: (str(v.quantize(Decimal("0.0001"))) if k in fracoes and isinstance(v, Decimal)
               else reais(v) if isinstance(v, Decimal) else v) for k, v in esc.items()}
    lo, hi = (Decimal(x) for x in p["metodo"]["margem_saudavel"])
    out["margem"] = reais(margem * 100)
    out["alertas"] = []
    if margem > hi:
        out["alertas"].append("margem acima de 30%: confira se o cálculo não está errado antes de usar")
    if margem < lo:
        out["alertas"].append("margem abaixo de 15%: abaixo da faixa saudável ensinada")
    if p["_trocados"]:
        out["parametros_do_escritorio"] = p["_trocados"]
    else:
        out["premissas"] = out.get("premissas", []) + [
            "tempos, pisos e fatores são os valores de exemplo da Planilha V2.0: cronometre 3 clientes típicos e troque"]
    return out


def cmd_proposta(entrada: dict) -> dict:
    p, esc, margem = base(entrada)
    clientes = entrada.get("clientes") or ([entrada["cliente"]] if "cliente" in entrada else [])
    if not clientes:
        raise ErroEntrada("informe cliente (ou clientes) com regime, atividade, complexidade e volumes")
    res = []
    for cli in clientes:
        r = precificar_cliente(cli, esc, margem, p)
        r.pop("_sugerido")
        res.append(r)
    return {"comando": "proposta", "escritorio": resumo_escritorio(esc, p, margem), "propostas": res,
            "fonte": "Planilha de Precificação V2.0 (Day)"}


def cmd_carteira(entrada: dict) -> dict:
    p, esc, margem = base(entrada)
    linhas, horas_tot, atual_tot, sug_tot = [], ZERO, ZERO, ZERO
    for cli in entrada.get("clientes") or []:
        if "honorario_atual" not in cli:
            raise ErroEntrada(f"{cli.get('cliente', 'cliente')}: falta honorario_atual")
        r = precificar_cliente({**cli, "adicionais": []}, esc, margem, p)
        atual = dec(cli["honorario_atual"], "honorario_atual")
        sug = r["_sugerido"]
        horas_tot += Decimal(r["horas_mes"])
        atual_tot += atual
        sug_tot += sug
        linhas.append({"cliente": r["cliente"], "regime": r["regime"], "horas_mes": r["horas_mes"],
                       "honorario_sugerido": reais(sug), "honorario_atual": reais(atual),
                       "diferenca": reais(atual - sug), "situacao": situacao(atual, sug, p)})
    if not linhas:
        raise ErroEntrada("informe clientes com o perfil e o honorario_atual")
    ordem = {"Abaixo": 0, "Atenção": 1, "Adequado": 2}
    linhas.sort(key=lambda l: (ordem[l["situacao"]], Decimal(l["diferenca"])))
    resumo = {"clientes": len(linhas), "horas_carteira": reais(horas_tot), "faturamento_atual": reais(atual_tot),
              "faturamento_sugerido": reais(sug_tot), "diferenca_mes": reais(atual_tot - sug_tot),
              "diferenca_ano": reais((atual_tot - sug_tot) * 12),
              "contagem": {s: sum(1 for l in linhas if l["situacao"] == s) for s in ordem}}
    if esc.get("horas_produtivas"):
        oc = horas_tot / esc["horas_produtivas"]
        resumo["ocupacao_pct"] = reais(oc * 100)
        if oc > UM:
            resumo["alerta_ocupacao"] = "acima de 100%: a carteira consome mais horas do que a equipe tem"
        elif oc > Decimal(p["metodo"]["ocupacao_limite"]):
            resumo["alerta_ocupacao"] = "acima de 85%: equipe no limite, reajustar ou contratar antes de vender mais"
    return {"comando": "carteira", "escritorio": resumo_escritorio(esc, p, margem), "resumo": resumo,
            "clientes": linhas, "regua": "Adequado = paga o sugerido ou mais; Atenção = até 15% abaixo; "
                                         "Abaixo = mais de 15% abaixo", "fonte": "Planilha de Precificação V2.0 (Day)"}


def cmd_desconto(entrada: dict, preco_ofertado: Decimal) -> dict:
    p, esc, margem = base(entrada)
    cli = entrada.get("cliente") or (entrada.get("clientes") or [None])[0]
    if not cli:
        raise ErroEntrada("informe o cliente")
    r = precificar_cliente({**cli, "adicionais": cli.get("adicionais", [])}, esc, margem, p)
    horas = Decimal(r["horas_mes"]) + sum((Decimal(a["horas"]) for a in r["adicionais"]), ZERO)
    custo = horas * esc["custo_hora"]
    lucro = preco_ofertado - preco_ofertado * esc["deducoes"] - custo
    margem_real = lucro / preco_ofertado if preco_ofertado else Decimal("-1")
    total = Decimal(r["total_proposta"])
    piso = Decimal(r["piso_regime"])
    if lucro < 0:
        veredito = "prejuízo: o preço não paga as horas e as deduções"
    elif preco_ofertado < piso:
        veredito = "abaixo do piso do regime"
    elif margem_real < Decimal(p["metodo"]["margem_saudavel"][0]):
        veredito = "cobre o custo, mas a margem fica abaixo de 15%"
    else:
        veredito = "aceitável pela margem"
    return {"comando": "desconto", "cliente": r["cliente"], "preco_ofertado": reais(preco_ofertado),
            "total_sugerido": reais(total), "desconto_pct": reais((UM - preco_ofertado / total) * 100) if total else "0",
            "lucro_mes": reais(lucro), "margem_real_pct": reais(margem_real * 100), "veredito": veredito,
            "piso_regime": reais(piso)}


def gravar_csv(pasta: Path, saida: dict) -> list[str]:
    """Grava as planilhas do comando em `pasta` e devolve os nomes gravados."""
    pasta.mkdir(parents=True, exist_ok=True)

    def escrever(nome: str, cabecalho: list[str], linhas: list[list]) -> None:
        with open(pasta / nome, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, delimiter=";", lineterminator="\n")
            w.writerow(cabecalho)
            w.writerows(linhas)

    if saida["comando"] == "proposta":
        escrever("tabela-precos.csv", ["cliente", "horas_mes", "honorario_sugerido", "total_proposta"],
                 [[r["cliente"], r["horas_mes"], r["honorario_sugerido"], r["total_proposta"]]
                  for r in saida["propostas"]])
        return ["tabela-precos.csv"]
    cli = saida["clientes"]
    escrever("carteira.csv",
             ["cliente", "regime", "horas_mes", "honorario_sugerido", "honorario_atual", "diferenca", "situacao"],
             [[c["cliente"], c["regime"], c["horas_mes"], c["honorario_sugerido"], c["honorario_atual"],
               c["diferenca"], c["situacao"]] for c in cli])
    escrever("tabela-precos.csv", ["cliente", "horas_mes", "honorario_sugerido", "total_proposta"],
             [[c["cliente"], c["horas_mes"], c["honorario_sugerido"], c["honorario_sugerido"]] for c in cli])
    return ["carteira.csv", "tabela-precos.csv"]


MODELO = {
    "custos": {
        "equipe": [
            {"nome": "sócia", "salario": 6000, "encargos": 0, "beneficios": 0, "producao": True, "horas_mes": 120},
            {"nome": "analista", "salario": 3200, "encargos": 0.32, "beneficios": 650, "producao": True, "horas_mes": 176}
        ],
        "despesas_fixas": {"aluguel": 1800, "sistemas": 900, "outras": 1000},
        "percentuais": {"imposto": 0.06, "comissoes": 0, "inadimplencia": 0.03, "reserva": 0},
        "tempo_produtivo": 0.75
    },
    "margem": 0.25,
    "parametros": {"piso": {"simples": 497}},
    "cliente": {"cliente": "Cliente Fictício", "regime": "simples", "atividade": "servicos", "complexidade": "normal",
                "fiscal": True, "contabil": True, "dp": True, "notas_emitidas": 20, "notas_recebidas": 10,
                "contas": 1, "funcionarios": 0, "prolabore": True, "adicionais": []}
}


# ---------------------------------------------------------------------------
# Tabelas da área de membros (referências com data, não tabela de mercado)
# ---------------------------------------------------------------------------
TABELAS = SKILL / "dados" / "tabelas-area-membros-2026.json"


def carregar_tabelas() -> dict:
    return json.loads(TABELAS.read_text(encoding="utf-8"))


def cmd_tabela(faturamento: Decimal, funcionarios: int, regime: str = "simples") -> dict:
    """Honorário pela tabela praticada do Simples (aula A5): base da faixa + R$ 47 por funcionário a partir do 2º."""
    t = carregar_tabelas()["tabela_simples"]
    if faturamento < 0 or funcionarios < 0:
        raise ErroEntrada("faturamento e funcionários não podem ser negativos")
    out = {"fonte": t["fonte"], "inclui": t["inclui"], "faturamento_mes": str(faturamento),
           "funcionarios": funcionarios}
    if regime.strip().lower() != "simples":
        out.update(situacao="fora_da_tabela",
                   aviso="A tabela da aula só cobre o Simples Nacional. Calcule pelo custo (subcomando proposta).")
        return out
    extras = max(0, funcionarios - t["funcionarios_incluidos"])
    adicional = Decimal(extras) * Decimal(str(t["adicional_por_funcionario"]))
    faixa = next((f for f in t["faixas"] if Decimal(f["de"]) <= faturamento <= Decimal(f["ate"])), None)
    out.update(funcionarios_extras=extras, adicional_funcionarios=reais(adicional))
    if faixa is None:
        teto = Decimal(t["faixas"][-1]["ate"])
        vizinhas = [f["rotulo"] for f in t["faixas"]
                    if Decimal(f["ate"]) < faturamento][-1:] + [f["rotulo"] for f in t["faixas"] if Decimal(f["de"]) > faturamento][:1]
        out.update(situacao="fora_da_tabela" if faturamento > teto else "entre_faixas",
                   faixas_vizinhas=vizinhas,
                   aviso=("Faturamento acima da última faixa da aula." if faturamento > teto
                          else "Faturamento entre duas faixas da aula; o material não diz qual usar.")
                   + " Calcule pelo custo (subcomando proposta) e use a tabela só para comparar.")
        return out
    base_min, base_max = Decimal(faixa["min"]), Decimal(faixa["max"])
    out.update(situacao="na_tabela", faixa=faixa["rotulo"], base_min=reais(base_min), base_max=reais(base_max),
               honorario_min=reais(base_min + adicional), honorario_max=reais(base_max + adicional))
    return out


def cmd_urgencia(base: Decimal, nivel: str | None = None) -> dict:
    """Régua de urgência do IRPF (Bônus IRPF Sem Surto): honorário = base x (1 + acréscimo)."""
    t = carregar_tabelas()["urgencia_irpf"]
    if base <= 0:
        raise ErroEntrada("--base precisa ser maior que zero")
    niveis = t["niveis"]
    if nivel:
        niveis = [n for n in niveis if n["chave"] == nivel]
        if not niveis:
            raise ErroEntrada(f"nível desconhecido: {nivel}. Use: " + ", ".join(n["chave"] for n in t["niveis"]))
    linhas = [{"nivel": n["chave"], "quando": n["quando"], "acrescimo_pct": str(Decimal(str(n["acrescimo"])) * 100),
               "honorario": reais(base * (UM + Decimal(str(n["acrescimo"]))))} for n in niveis]
    out = {"fonte": t["fonte"], "regra": t["regra"], "base": reais(base), "tabela": linhas}
    minimo = Decimal(str(t["base_minima_recomendada"]))
    if base < minimo:
        out["aviso"] = f"Base abaixo do mínimo recomendado pelo material (R$ {reais(minimo)})."
    return out


def cmd_extras(servico: str | None, quantidade: int, urgente: bool) -> dict:
    """Serviços fora do honorário mensal (tabela de custos adicionais da Soluconte, 07/07/2026)."""
    t = carregar_tabelas()["servicos_extras"]
    if not servico:
        return {"fonte": t["fonte"], "itens": [{k: i[k] for k in ("chave", "grupo", "servico", "valor", "forma")}
                                               for i in t["itens"]]}
    item = next((i for i in t["itens"] if i["chave"] == servico), None)
    if item is None:
        raise ErroEntrada(f"serviço desconhecido: {servico}. Rode 'extras' sem --servico para ver as chaves")
    if quantidade < 1:
        raise ErroEntrada("--quantidade precisa ser 1 ou mais")
    unit = Decimal(str(item["valor"]))
    total = unit * quantidade
    acrescimo = Decimal(str(t["urgencia_acrescimo"])) if urgente else ZERO
    total = total * (UM + acrescimo)
    out = {"fonte": t["fonte"], "servico": item["servico"], "forma": item["forma"], "valor_unitario": reais(unit),
           "quantidade": quantidade, "urgencia_acrescimo_pct": str(acrescimo * 100), "total": reais(total)}
    if item["a_partir_de"]:
        out["aviso"] = "Valor 'a partir de': orce conforme complexidade, prazo e volume."
    return out


def cmd_projeto_6x1(funcionarios: int, convencoes: int = 1, implantacao: bool = False) -> dict:
    """Régua sugerida do Raio-X 6x1 (projeto pago uma vez): R$ 500 até 5 funcionários + R$ 50 a partir do 6º."""
    t = carregar_tabelas()["projeto_6x1"]
    if funcionarios < 1 or convencoes < 1:
        raise ErroEntrada("funcionários e convenções precisam ser 1 ou mais")
    regua = Decimal(t["piso"]) + Decimal(max(0, funcionarios - t["funcionarios_no_piso"])) * Decimal(t["por_funcionario_adicional"])
    valor = regua
    if convencoes > 1:
        valor = valor * (UM + Decimal(str(t["mais_de_uma_convencao_acrescimo"])))
    if implantacao:
        valor += Decimal(t["implantacao_adicional"])
    return {"fonte": t["fonte"], "tipo": t["tipo"], "funcionarios": funcionarios, "regua": reais(regua),
            "convencoes": convencoes, "implantacao": implantacao, "valor_sugerido": reais(valor),
            "acompanhamento_mensal_a_partir_de": reais(Decimal(t["acompanhamento_mensal_a_partir_de"])),
            "aviso": "Sugestão do material para começar; ajuste ao escopo, ao seu custo e aos tributos do escritório."}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for nome in ("proposta", "carteira", "desconto"):
        s = sub.add_parser(nome)
        s.add_argument("--entrada", required=True)
        s.add_argument("--saida")
        if nome in ("proposta", "carteira"):
            s.add_argument("--csv", help="pasta onde gravar carteira.csv e tabela-precos.csv")
        if nome == "desconto":
            s.add_argument("--preco", required=True)
    sub.add_parser("modelo")
    s = sub.add_parser("tabela", help="honorário pela tabela praticada do Simples (aula A5)")
    s.add_argument("--faturamento", required=True)
    s.add_argument("--funcionarios", type=int, default=0)
    s.add_argument("--regime", default="simples")
    s = sub.add_parser("urgencia", help="régua de urgência do IRPF")
    s.add_argument("--base", required=True)
    s.add_argument("--nivel")
    s = sub.add_parser("extras", help="serviços fora do honorário mensal")
    s.add_argument("--servico")
    s.add_argument("--quantidade", type=int, default=1)
    s.add_argument("--urgente", action="store_true")
    s = sub.add_parser("projeto-6x1", help="régua do projeto Raio-X 6x1")
    s.add_argument("--funcionarios", type=int, required=True)
    s.add_argument("--convencoes", type=int, default=1)
    s.add_argument("--implantacao", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "modelo":
        print(json.dumps(MODELO, ensure_ascii=False, indent=2))
        return 0
    try:
        if a.cmd in ("tabela", "urgencia", "extras", "projeto-6x1"):
            if a.cmd == "tabela":
                out = cmd_tabela(dec(a.faturamento, "--faturamento"), a.funcionarios, a.regime)
            elif a.cmd == "urgencia":
                out = cmd_urgencia(dec(a.base, "--base"), a.nivel)
            elif a.cmd == "extras":
                out = cmd_extras(a.servico, a.quantidade, a.urgente)
            else:
                out = cmd_projeto_6x1(a.funcionarios, a.convencoes, a.implantacao)
            print(json.dumps(out, ensure_ascii=False, indent=2))
            return 0
        entrada = json.loads(Path(a.entrada).read_text(encoding="utf-8"))
        if a.cmd == "proposta":
            out = cmd_proposta(entrada)
        elif a.cmd == "carteira":
            out = cmd_carteira(entrada)
        else:
            out = cmd_desconto(entrada, dec(a.preco, "--preco"))
    except ErroEntrada as e:
        print(f"ERRO: {e}", file=sys.stderr)
        return 2
    texto = json.dumps(out, ensure_ascii=False, indent=2)
    if getattr(a, "csv", None):
        for nome in gravar_csv(Path(a.csv), out):
            print(f"gravado: {Path(a.csv) / nome}", file=sys.stderr)
    if a.saida:
        Path(a.saida).write_text(texto + "\n", encoding="utf-8")
    print(texto)
    return 0


if __name__ == "__main__":
    sys.exit(main())
