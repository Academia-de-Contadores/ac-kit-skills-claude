#!/usr/bin/env python3
"""Confere a retenção de INSS das notas de serviço tomado e monta o quadro do R-2010 (POP FIS-35).

Lê a planilha das notas do mês (modelo: modelos/FIS-35-notas-tomadas.exemplo.csv) e a tabela
datada dados/retencao-inss-<ano>.json. Para cada nota confere a retenção destacada contra
base de cálculo x percentual da tabela e agrupa por prestador, no formato dos campos da tela
"Retenção Contribuição Previdenciária - Serviços Tomados" da EFD-Reinf. Não transmite nada:
a contadora lança, assina e envia no e-CAC (IN RFB 2.320/2026, art. 13).

Obra de construção civil, prestador da CPRB ou do Simples: o script não decide e para.

uso:
  conferir_retencao_inss.py --notas notas.csv --competencia 2026-11 [--tomador 22.333.444/0001-00] \
      [--tabela dados/retencao-inss-2026.json] [--saida quadro-reinf.json]

Sai 0 sem pendência, 1 com pendência, 2 em erro.
"""
import argparse
import csv
import io
import json
import re
import sys
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
CENTAVO = Decimal("0.01")
COLUNAS = ["cnpj_prestador", "nome_prestador", "serie", "numero", "data_emissao", "valor_bruto",
           "base_calculo", "valor_retencao", "obra_construcao", "prestador_cprb", "prestador_simples"]


class ErroRetencao(Exception):
    pass


def valor(texto, campo):
    t = str(texto or "").strip().replace("R$", "").replace(" ", "")
    if not t:
        raise ErroRetencao(f"{campo} vazio")
    if "," in t:
        t = t.replace(".", "").replace(",", ".")
    try:
        return Decimal(t)
    except InvalidOperation:
        raise ErroRetencao(f"{campo} inválido: {texto!r}")


def sim(texto):
    return str(texto or "").strip().lower() in {"s", "sim", "true", "1", "x"}


def so_digitos(texto):
    return re.sub(r"\D", "", str(texto or ""))


def carregar_tabela(caminho=None, ano=None):
    caminho = Path(caminho) if caminho else SKILL / "dados" / f"retencao-inss-{ano}.json"
    if not caminho.is_file():
        raise ErroRetencao(f"sem tabela de retenção para {ano}: {caminho.name} não existe")
    return json.loads(caminho.read_text(encoding="utf-8"))


def ler_notas(texto):
    leitor = csv.DictReader(io.StringIO(texto.lstrip("﻿")))
    faltam = [c for c in COLUNAS if c not in (leitor.fieldnames or [])]
    if faltam:
        raise ErroRetencao(f"faltam colunas na planilha: {', '.join(faltam)}")
    notas = []
    for n, l in enumerate(leitor, start=2):
        if not any((v or "").strip() for v in l.values()):
            continue
        cnpj = so_digitos(l["cnpj_prestador"])
        if len(cnpj) != 14:
            raise ErroRetencao(f"linha {n}: cnpj_prestador precisa ter 14 dígitos")
        data = (l["data_emissao"] or "").strip()
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", data):
            raise ErroRetencao(f"linha {n}: data_emissao precisa ser AAAA-MM-DD")
        notas.append({
            "cnpj_prestador": cnpj, "nome_prestador": (l["nome_prestador"] or "").strip(),
            "serie": (l["serie"] or "").strip(), "numero": (l["numero"] or "").strip(), "data_emissao": data,
            "valor_bruto": valor(l["valor_bruto"], f"linha {n}: valor_bruto"),
            "base_calculo": valor(l["base_calculo"], f"linha {n}: base_calculo"),
            "valor_retencao": valor(l["valor_retencao"], f"linha {n}: valor_retencao"),
            "obra_construcao": sim(l["obra_construcao"]), "prestador_cprb": sim(l["prestador_cprb"]),
            "prestador_simples": sim(l["prestador_simples"]),
        })
    return notas


def conferir(notas, competencia, tabela, tomador=None):
    ano = competencia[:4]
    linha_ano = (tabela.get("anos") or {}).get(ano)
    if not linha_ano:
        raise ErroRetencao(f"a tabela não tem o ano {ano}")
    pct = Decimal(linha_ano["percentual"])
    res = {"competencia": competencia, "tomador": so_digitos(tomador) or None, "percentual": str(pct),
           "fonte_percentual": linha_ano.get("fonte"), "tabela_verificada_em": tabela.get("verificado_em"),
           "prestadores": [], "pendencias": [], "avisos": [], "situacao": "ok"}
    if not notas:
        res["situacao"] = "sem_nota"
        res["avisos"].append("nenhuma nota com retenção na competência: não há R-2010 a enviar")
        return res
    grupos, vistos = {}, set()
    for nota in notas:
        ident = f"{nota['cnpj_prestador']} série {nota['serie']} nº {nota['numero']}"
        chave = (nota["cnpj_prestador"], nota["serie"], nota["numero"])
        if chave in vistos:
            res["pendencias"].append(f"nota repetida na planilha: {ident}")
        vistos.add(chave)
        if nota["data_emissao"][:7] != competencia:
            res["pendencias"].append(f"{ident}: emitida em {nota['data_emissao']}, fora da competência {competencia}")
        if nota["obra_construcao"]:
            res["pendencias"].append(f"{ident}: obra de construção civil (CNO e indicativo de obra): a contadora decide")
        if nota["prestador_cprb"]:
            res["pendencias"].append(f"{ident}: prestador da CPRB, percentual diferente: a contadora decide")
        if nota["prestador_simples"]:
            res["pendencias"].append(f"{ident}: prestador do Simples; conferir se a atividade sofre retenção")
        if nota["base_calculo"] > nota["valor_bruto"]:
            res["pendencias"].append(f"{ident}: base de cálculo maior que o valor bruto")
        esperado = (nota["base_calculo"] * pct / 100).quantize(CENTAVO, ROUND_HALF_UP)
        if abs(esperado - nota["valor_retencao"]) > CENTAVO:
            res["pendencias"].append(f"{ident}: retenção {nota['valor_retencao']} não bate com "
                                     f"{nota['base_calculo']} x {pct}% = {esperado}")
        if nota["base_calculo"] < nota["valor_bruto"]:
            res["avisos"].append(f"{ident}: base menor que o valor bruto (dedução de material ou equipamento?); "
                                 "a contadora confere a dedução na nota")
        g = grupos.setdefault(nota["cnpj_prestador"], {
            "cnpj_prestador": nota["cnpj_prestador"], "nome_prestador": nota["nome_prestador"],
            "tipo_inscricao": "1 - CNPJ",
            "indicativo_obra": "1 ou 2 (a contadora decide)" if nota["obra_construcao"] else "0 - Não é obra de construção civil ou não está sujeita a matrícula",
            "prestador_cprb": "1 (a contadora decide)" if nota["prestador_cprb"] else "0 - Não é contribuinte da CPRB",
            "notas": [], "total_bruto": Decimal("0"), "total_base": Decimal("0"), "total_retencao": Decimal("0")})
        g["notas"].append({"serie": nota["serie"], "numero": nota["numero"], "data_emissao": nota["data_emissao"],
                           "valor_bruto": str(nota["valor_bruto"]),
                           "tipo_servico": "a contadora escolhe na tabela da EFD-Reinf (LACUNA DE FONTE OFICIAL)",
                           "base_calculo": str(nota["base_calculo"]), "valor_retencao": str(nota["valor_retencao"]),
                           "retencao_calculada": str(esperado)})
        g["total_bruto"] += nota["valor_bruto"]
        g["total_base"] += nota["base_calculo"]
        g["total_retencao"] += nota["valor_retencao"]
    total = Decimal("0")
    for g in grupos.values():
        total += g["total_retencao"]
        for k in ("total_bruto", "total_base", "total_retencao"):
            g[k] = str(g[k].quantize(CENTAVO))
        res["prestadores"].append(g)
    res["total_retencao"] = str(total.quantize(CENTAVO))
    res["fechamento"] = {"contratou_servicos_com_retencao": "Sim", "demais_perguntas": "a contadora confere conforme o mês"}
    if res["pendencias"]:
        res["situacao"] = "pendente"
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--notas", required=True, type=Path)
    ap.add_argument("--competencia", required=True)
    ap.add_argument("--tomador")
    ap.add_argument("--tabela", type=Path)
    ap.add_argument("--saida", type=Path)
    a = ap.parse_args(argv)
    try:
        if not re.fullmatch(r"\d{4}-\d{2}", a.competencia):
            raise ErroRetencao("competência precisa ser AAAA-MM")
        tabela = carregar_tabela(a.tabela, a.competencia[:4])
        res = conferir(ler_notas(a.notas.read_text(encoding="utf-8")), a.competencia, tabela, a.tomador)
    except (ErroRetencao, OSError, ValueError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    texto = json.dumps(res, ensure_ascii=False, indent=2)
    if a.saida:
        a.saida.write_text(texto + "\n", encoding="utf-8")
    print(texto)
    return 0 if res["situacao"] in {"ok", "sem_nota"} else 1


if __name__ == "__main__":
    sys.exit(main())
