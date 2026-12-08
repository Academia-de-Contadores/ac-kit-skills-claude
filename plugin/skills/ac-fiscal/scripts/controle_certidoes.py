#!/usr/bin/env python3
"""Registra certidões do cliente e avisa validade (POPs FIS-67 e FIS-68).

A validade vem da própria certidão (o script não calcula prazo de certidão). Ele confere
se a certidão serve para a data em que o cliente precisa dela e guarda o registro na
planilha de controle de certidões do cliente (JSON), para o aviso de vencimento.

uso:
  controle_certidoes.py registrar --tipo crf_fgts --cnpj 22.333.444/0001-00 --resultado regular \
      --numero 2026112000000000000 --emissao 2026-11-30 --validade 2026-12-29 \
      [--necessaria-em 2026-12-10] [--controle certidoes.json] [--hoje 2026-11-30]
  controle_certidoes.py vencendo --controle certidoes.json [--dias 15] [--hoje 2026-11-30]

Resultados: regular, negativa (certidão emitida); efeito_negativa (positiva com efeito de
negativa); positiva, irregular, insuficiente (não saiu: a contadora avalia).
Sai 0 quando a certidão serve, 1 com pendência, 2 em erro.
"""
import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

TIPOS = {"crf_fgts": "Certificado de Regularidade do FGTS (CRF)",
         "cnd_federal": "Certidão de Débitos Relativos a Créditos Tributários Federais e à Dívida Ativa da União"}
EMITIDA = {"regular", "negativa"}
PERGUNTA = {"efeito_negativa"}
NAO_SAIU = {"positiva", "irregular", "insuficiente"}


class ErroCertidao(Exception):
    pass


def data_iso(texto, campo):
    try:
        return date.fromisoformat(str(texto))
    except ValueError:
        raise ErroCertidao(f"{campo} precisa ser AAAA-MM-DD")


def registrar(tipo, cnpj, resultado, numero=None, emissao=None, validade=None, necessaria_em=None, hoje=None):
    if tipo not in TIPOS:
        raise ErroCertidao(f"tipo {tipo!r} (use {', '.join(TIPOS)})")
    digitos = re.sub(r"\D", "", cnpj or "")
    if len(digitos) != 14:
        raise ErroCertidao("CNPJ precisa ter 14 dígitos")
    resultado = (resultado or "").strip().lower()
    if resultado not in EMITIDA | PERGUNTA | NAO_SAIU:
        raise ErroCertidao(f"resultado {resultado!r} não reconhecido")
    hoje = hoje or date.today()
    reg = {"tipo": tipo, "nome": TIPOS[tipo], "cnpj": digitos, "resultado": resultado, "numero": numero,
           "emissao": None, "validade": None, "necessaria_em": None, "dias_para_vencer": None,
           "situacao": "ok", "pendencias": [], "registrado_em": hoje.isoformat()}
    if resultado in NAO_SAIU:
        reg["situacao"] = "pendente"
        reg["pendencias"].append(f"certidão não saiu ({resultado}): a contadora consulta a pendência e avisa o "
                                 "departamento responsável antes de qualquer envio ao cliente")
        return reg
    if not numero or not emissao or not validade:
        raise ErroCertidao("certidão emitida precisa de número, emissão e validade lidos do documento")
    em, val = data_iso(emissao, "emissao"), data_iso(validade, "validade")
    if val < em:
        raise ErroCertidao("validade antes da emissão")
    reg["emissao"], reg["validade"] = em.isoformat(), val.isoformat()
    reg["dias_para_vencer"] = (val - hoje).days
    if resultado in PERGUNTA:
        reg["situacao"] = "pergunta"
        reg["pendencias"].append("positiva com efeito de negativa: a contadora avalia se serve para o uso pedido")
    if val < hoje:
        reg["situacao"] = "pendente"
        reg["pendencias"].append(f"certidão vencida em {val.isoformat()}")
    if necessaria_em:
        nec = data_iso(necessaria_em, "necessaria_em")
        reg["necessaria_em"] = nec.isoformat()
        if val < nec:
            reg["situacao"] = "pendente"
            reg["pendencias"].append(f"validade {val.isoformat()} vence antes da data de uso {nec.isoformat()}: "
                                     "emitir de novo mais perto da data")
    return reg


def gravar(controle, reg):
    dados = json.loads(controle.read_text(encoding="utf-8")) if controle.is_file() else {"certidoes": []}
    dados["certidoes"] = [c for c in dados.get("certidoes", [])
                          if not (c.get("tipo") == reg["tipo"] and c.get("cnpj") == reg["cnpj"]
                                  and c.get("numero") == reg["numero"])]
    dados["certidoes"].append(reg)
    dados["certidoes"].sort(key=lambda c: (c.get("cnpj") or "", c.get("tipo") or "", c.get("validade") or ""))
    controle.write_text(json.dumps(dados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return dados


def vencendo(dados, dias, hoje):
    saida = []
    for c in dados.get("certidoes", []):
        if not c.get("validade"):
            continue
        falta = (date.fromisoformat(c["validade"]) - hoje).days
        if falta <= dias:
            saida.append({"tipo": c["tipo"], "cnpj": c["cnpj"], "numero": c.get("numero"),
                          "validade": c["validade"], "dias_para_vencer": falta})
    return sorted(saida, key=lambda c: c["dias_para_vencer"])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("registrar")
    r.add_argument("--tipo", required=True)
    r.add_argument("--cnpj", required=True)
    r.add_argument("--resultado", required=True)
    r.add_argument("--numero")
    r.add_argument("--emissao")
    r.add_argument("--validade")
    r.add_argument("--necessaria-em")
    r.add_argument("--controle", type=Path)
    r.add_argument("--hoje")
    v = sub.add_parser("vencendo")
    v.add_argument("--controle", required=True, type=Path)
    v.add_argument("--dias", type=int, default=15)
    v.add_argument("--hoje")
    a = ap.parse_args(argv)
    try:
        hoje = data_iso(a.hoje, "hoje") if a.hoje else date.today()
        if a.cmd == "registrar":
            reg = registrar(a.tipo, a.cnpj, a.resultado, a.numero, a.emissao, a.validade, a.necessaria_em, hoje)
            if a.controle:
                gravar(a.controle, reg)
            print(json.dumps(reg, ensure_ascii=False, indent=2))
            return 0 if reg["situacao"] == "ok" else 1
        dados = json.loads(a.controle.read_text(encoding="utf-8"))
        lista = vencendo(dados, a.dias, hoje)
        print(json.dumps(lista, ensure_ascii=False, indent=2))
        return 1 if lista else 0
    except (ErroCertidao, OSError, ValueError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
