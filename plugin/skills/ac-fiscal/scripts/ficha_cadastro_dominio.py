#!/usr/bin/env python3
"""Monta a ficha de cadastro da empresa no Domínio, aba por aba, e cruza os documentos (POP FIS-39).

Entradas:
- o cadastro do cliente no escritório (cliente.json);
- os dados que a IA leu do cartão CNPJ e do contrato social (JSON, formato abaixo);
- o pedido da contadora (CSV campo,valor; modelo: modelos/FIS-39-pedido-cadastro.exemplo.csv
  da ac-fiscal): data de entrada, módulos, e-CNPJ, empresa transmissora.

Formato dos documentos (documentos.json):
  {"cartao_cnpj": {"cnpj", "razao_social", "nome_fantasia", "data_abertura", "natureza_juridica",
                   "cnae_principal", "cnaes_secundarios": [], "endereco", "municipio", "uf"},
   "contrato": {"cnpj", "razao_social", "objeto_social", "capital_social",
                "socios": [{"nome", "cpf", "quotas", "valor_quotas", "administrador", "estado_civil"}]}}

O cadastro no Domínio é feito pela contadora ou pela equipe, na tela (Controle > Empresas > Novo).
O script não guarda certificado nem senha: só diz se a empresa tem e-CNPJ.

uso:
  ficha_cadastro_dominio.py --cliente cliente.json --documentos documentos.json --pedido pedido.csv \
      [--saida ficha.json]
Sai 0 sem pendência, 1 com pendência, 2 em erro.
"""
import argparse
import csv
import io
import json
import re
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

MODULOS_PADRAO = ["Folha", "Escrita Fiscal", "Contabilidade", "Patrimônio"]


class ErroFicha(Exception):
    pass


def dig(texto):
    return re.sub(r"\D", "", str(texto or ""))


def dinheiro(texto, campo):
    if isinstance(texto, (int, float)):
        return Decimal(str(texto))
    t = str(texto or "").strip().replace("R$", "").replace(" ", "")
    if "," in t:
        t = t.replace(".", "").replace(",", ".")
    try:
        return Decimal(t)
    except InvalidOperation:
        raise ErroFicha(f"{campo} inválido: {texto!r}")


def ler_pedido(texto):
    pedido = {}
    for linha in csv.DictReader(io.StringIO(texto.lstrip("﻿"))):
        campo = (linha.get("campo") or "").strip()
        if campo:
            pedido[campo] = (linha.get("valor") or "").strip()
    return pedido


def montar(cliente, docs, pedido):
    cartao, contrato = docs.get("cartao_cnpj") or {}, docs.get("contrato") or {}
    if not cartao or not contrato:
        raise ErroFicha("documentos.json precisa de cartao_cnpj e contrato")
    pend, avisos = [], []
    cnpjs = {"cadastro": dig(cliente.get("cnpj")), "cartão CNPJ": dig(cartao.get("cnpj")),
             "contrato": dig(contrato.get("cnpj"))}
    if len(set(cnpjs.values())) != 1:
        pend.append("CNPJ diferente entre os documentos: " + ", ".join(f"{k} {v}" for k, v in cnpjs.items()))
    if (cartao.get("razao_social") or "").strip().lower() != (contrato.get("razao_social") or "").strip().lower():
        pend.append("razão social do cartão CNPJ diferente da do contrato")

    cnaes_cad = {dig(c.get("codigo")) for c in cliente.get("cnaes", [])}
    principal_cad = next((dig(c.get("codigo")) for c in cliente.get("cnaes", []) if c.get("principal")), None)
    cnaes_cartao = {dig(cartao.get("cnae_principal"))} | {dig(c) for c in cartao.get("cnaes_secundarios", [])}
    if principal_cad and principal_cad != dig(cartao.get("cnae_principal")):
        pend.append(f"CNAE principal do cartão ({cartao.get('cnae_principal')}) diferente do cadastro do escritório")
    if cnaes_cad != cnaes_cartao:
        pend.append("lista de CNAEs do cartão diferente do cadastro do escritório: a contadora confere com o contrato")

    socios = contrato.get("socios") or []
    if not socios:
        pend.append("contrato sem quadro societário lido")
    capital = dinheiro(contrato.get("capital_social"), "capital_social")
    soma = sum((dinheiro(s.get("valor_quotas"), "valor_quotas") for s in socios), Decimal("0"))
    if soma != capital:
        pend.append(f"soma das quotas ({soma:.2f}) diferente do capital social ({capital:.2f})")
    cpfs_contrato = {dig(s.get("cpf")) for s in socios}
    cpfs_cad = {dig(s.get("cpf")) for s in cliente.get("socios", [])}
    if cpfs_contrato != cpfs_cad:
        pend.append("sócios do contrato diferentes dos do cadastro do escritório")
    participacao = {dig(s.get("cpf")): Decimal(str(s.get("participacao"))) for s in cliente.get("socios", [])
                    if s.get("participacao") is not None}
    for s in socios:
        if capital and dig(s.get("cpf")) in participacao:
            pct = (dinheiro(s.get("valor_quotas"), "valor_quotas") * 100 / capital).quantize(Decimal("0.01"))
            if pct != participacao[dig(s.get("cpf"))].quantize(Decimal("0.01")):
                pend.append(f"participação de {s.get('nome')} no contrato ({pct}%) diferente do cadastro")
        if not s.get("estado_civil"):
            avisos.append(f"estado civil de {s.get('nome')} não lido: completar com o documento do sócio")
    admins = [s for s in socios if s.get("administrador")]
    if not admins:
        pend.append("contrato sem sócio administrador identificado (aba Responsável Legal)")

    perfil = cliente.get("perfil") or {}
    if perfil.get("presta_servico") and not cliente.get("inscricao_municipal"):
        pend.append("presta serviço e não tem inscrição municipal no cadastro")
    if perfil.get("contribuinte_icms") and not cliente.get("inscricao_estadual"):
        pend.append("contribuinte do ICMS sem inscrição estadual no cadastro")
    if not pedido.get("cliente_desde"):
        pend.append("falta a data de entrada do cliente no escritório (campo Cliente desde)")
    modulos = [m.strip() for m in (pedido.get("modulos") or "").split(";") if m.strip()] or MODULOS_PADRAO
    if not pedido.get("modulos"):
        avisos.append("módulos não informados: usada a regra geral do POP (" + ", ".join(MODULOS_PADRAO) + ")")
    e_cnpj = (pedido.get("tem_e_cnpj") or "").lower() in {"s", "sim", "true"}

    ficha = {
        "Empresa": {"CNPJ": cnpjs["cartão CNPJ"], "Apelido": pedido.get("apelido") or cliente.get("nome_fantasia"),
                    "Razão social": cartao.get("razao_social"), "Nome fantasia": cartao.get("nome_fantasia"),
                    "Natureza jurídica": cartao.get("natureza_juridica"), "Endereço": cartao.get("endereco"),
                    "Município (F2)": f"{cartao.get('municipio')}/{cartao.get('uf')}",
                    "Inscrição estadual": cliente.get("inscricao_estadual"),
                    "Inscrição municipal": cliente.get("inscricao_municipal"),
                    "Início atividades": cartao.get("data_abertura"), "Cliente desde": pedido.get("cliente_desde"),
                    "Situação": "Ativo"},
        "Atividades": {"CNAE principal": cartao.get("cnae_principal"),
                       "Atividades secundárias": cartao.get("cnaes_secundarios", []),
                       "Objeto social": contrato.get("objeto_social")},
        "Responsável Legal": [{"nome": s.get("nome"), "cpf": s.get("cpf")} for s in admins],
        "Quadro Societário": [{"nome": s.get("nome"), "cpf": s.get("cpf"), "quotas": s.get("quotas"),
                               "valor_quotas": str(dinheiro(s.get("valor_quotas"), "valor_quotas")),
                               "administrador": bool(s.get("administrador")),
                               "estado_civil": s.get("estado_civil")} for s in socios],
        "Observações": "a IA não preenche; login e senha ficam fora da ficha (a contadora decide o que registra no Domínio)",
        "Certificado Digital": ("a contadora carrega o e-CNPJ na tela, com a senha digitada por ela"
                                if e_cnpj else "sem e-CNPJ: não incluir certificado"),
        "Empresa Transmissora": pedido.get("empresa_transmissora") or "não preencher (o escritório transmite)",
        "Módulos": modulos, "Onvio": ["Portal do Cliente"],
    }
    return {"empresa": cartao.get("razao_social"), "cnpj": cnpjs["cartão CNPJ"], "capital_social": f"{capital:.2f}",
            "ficha": ficha, "pendencias": pend, "avisos": avisos,
            "situacao": "pendente" if pend else "pronta"}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--cliente", required=True, type=Path)
    ap.add_argument("--documentos", required=True, type=Path)
    ap.add_argument("--pedido", required=True, type=Path)
    ap.add_argument("--saida", type=Path)
    a = ap.parse_args(argv)
    try:
        res = montar(json.loads(a.cliente.read_text(encoding="utf-8")),
                     json.loads(a.documentos.read_text(encoding="utf-8")),
                     ler_pedido(a.pedido.read_text(encoding="utf-8")))
    except (ErroFicha, OSError, ValueError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    texto = json.dumps(res, ensure_ascii=False, indent=2)
    if a.saida:
        a.saida.write_text(texto + "\n", encoding="utf-8")
    print(texto)
    return 0 if res["situacao"] == "pronta" else 1


if __name__ == "__main__":
    sys.exit(main())
