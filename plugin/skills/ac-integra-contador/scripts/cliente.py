#!/usr/bin/env python3
"""Cadastro único do cliente do escritório: vocabulário, validação e condições.

Todas as skills do escritório leem o mesmo arquivo do cliente,
`Clientes/<cliente>/cliente.json` na pasta do escritório (nunca no GitHub).
O modelo está em `escritorio/comum/cliente.modelo.json` e os clientes fictícios
de teste em `escritorio/clientes-ficticios/`.

O vocabulário daqui (REGIMES e CONDICOES) é o mesmo que a ficha dos POPs usa em
`aplica_a.regimes` e `aplica_a.condicoes`. Assim, o calendário do mês cruza o
cliente com os POPs sem interpretar texto.

Uso:
    python3 cliente.py validar <cliente.json>...   # sai 1 se algum tiver erro
    python3 cliente.py condicoes <cliente.json>    # imprime regime e condições verdadeiras

Sem dependências fora da biblioteca padrão.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

VERSAO = 1

REGIMES = ("mei", "simples", "presumido", "real", "imune_isenta")

# Cada condição é um sim ou não do cliente, declarado em `perfil`.
CONDICOES = {
    "presta_servico": "presta serviço (ISS)",
    "comercio": "vende mercadoria",
    "industria": "industrializa",
    "contribuinte_icms": "tem inscrição estadual ativa",
    "contribuinte_ipi": "é contribuinte do IPI",
    "emite_nfse": "emite nota de serviço",
    "emite_nfe": "emite NF-e (modelo 55)",
    "emite_nfce": "emite NFC-e (modelo 65)",
    "emite_cte": "emite CT-e",
    "retem_tributos": "retém tributo de quem presta serviço para ele (ISS, INSS, IR, CSRF)",
    "sofre_retencao": "tem tomador que retém tributo na nota dele",
    "fator_r": "atividade do Simples sujeita ao Fator R (Anexo III ou V)",
    "anexo_iv": "atividade do Anexo IV do Simples (CPP fora do DAS)",
    "tem_funcionarios": "tem empregado registrado",
    "tem_estagiario": "tem estagiário ou aprendiz",
    "tem_pro_labore": "sócio retira pró-labore",
    "distribui_lucros": "distribui lucro aos sócios",
    "tem_filial": "tem filial",
    "importa": "importa mercadoria ou serviço",
    "exporta": "exporta mercadoria ou serviço",
    "tem_parcelamento": "tem parcelamento ativo (Simples, PGFN, estado ou município)",
    "folha_no_dominio": "a folha é processada no Domínio",
    "contabil_no_dominio": "a contabilidade é feita no Domínio",
    "cliente_bpo": "o escritório faz o financeiro do cliente (BPO)",
    "procuracao_ecac": "o escritório tem autorização de acesso na Receita Federal (antiga procuração do e-CAC, IN RFB 2.320/2026)",
    "certificado_no_escritorio": "o certificado digital do cliente fica com o escritório",
}

OBRIGATORIAS = (
    "versao_cadastro", "id", "razao_social", "cnpj", "natureza_juridica", "regime",
    "municipio", "uf", "codigo_ibge", "cnaes", "perfil", "socios", "funcionarios",
    "sistemas", "acessos", "contato", "honorarios",
)
NATUREZAS = ("MEI", "EI", "SLU", "LTDA", "SS", "SA", "ASSOCIACAO", "PF")
# A EIRELI não existe mais: as que havia viraram SLU (Lei 14.195/2021, art. 41) e o
# art. 980-A do Código Civil foi revogado (Lei 14.382/2022). Fonte: societario:FED-07
# e societario:FED-08. Ela não entra como natureza de cadastro novo; o histórico vai
# em `natureza_anterior`.
NATUREZAS_LEGADO = ("EIRELI",)
# CNPJ numérico (os que já existem) ou alfanumérico (emitido a partir de julho de 2026,
# IN RFB 2.229/2024, societario:RFB-04; FAQ da Receita, comum:RFB-05): 12 primeiras posições
# com letras maiúsculas ou números e 2 dígitos verificadores sempre numéricos.
RE_CNPJ = re.compile(r"^[0-9A-Z]{2}\.[0-9A-Z]{3}\.[0-9A-Z]{3}/[0-9A-Z]{4}-\d{2}$")
PESOS_DV1 = (5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2)
PESOS_DV2 = (6,) + PESOS_DV1
RE_CPF = re.compile(r"^\d{3}\.\d{3}\.\d{3}-\d{2}$")
RE_CNAE = re.compile(r"^\d{4}-\d/\d{2}$")
RE_ID = re.compile(r"^[a-z0-9][a-z0-9-]*$")
RE_DATA = re.compile(r"^\d{4}-\d{2}-\d{2}$")
# Senha, token e chave nunca entram no cadastro: ele circula entre skills.
PALAVRAS_SEGREDO = ("senha", "password", "token", "chave_privada", "secret", "pin")


def _valor_cnpj(c: str) -> int:
    """Valor do caractere no cálculo do DV: código ASCII menos 48 (0 a 9 = 0 a 9; A = 17 ... Z = 42)."""
    return ord(c) - 48


def dv_cnpj(base: str) -> str:
    """Os 2 dígitos verificadores de um CNPJ, numérico ou alfanumérico (módulo 11).

    `base` são as 12 primeiras posições, sem máscara. Cada caractere vale o
    código ASCII menos 48; pesos 5 a 2 e 9 a 2 (1º DV) e 6 a 2 e 9 a 2 (2º DV);
    resto da divisão por 11 menor que 2 dá 0, senão 11 menos o resto.
    Fonte: FAQ do CNPJ alfanumérico da Receita (comum:RFB-05). Para CNPJ só com
    números o resultado é o mesmo do cálculo antigo.
    """
    base = base.upper()
    if len(base) != 12 or not re.match(r"^[0-9A-Z]{12}$", base):
        raise ValueError("base do CNPJ precisa ter 12 letras maiúsculas ou números")

    def digito(texto: str, pesos: tuple[int, ...]) -> str:
        resto = sum(_valor_cnpj(c) * p for c, p in zip(texto, pesos)) % 11
        return "0" if resto < 2 else str(11 - resto)

    d1 = digito(base, PESOS_DV1)
    return d1 + digito(base + d1, PESOS_DV2)


def cnpj_sem_mascara(cnpj: str) -> str:
    return re.sub(r"[./-]", "", str(cnpj)).upper()


def cnpj_alfanumerico(cnpj: str) -> bool:
    """True se o CNPJ tem alguma letra (formato emitido a partir de julho de 2026)."""
    return any(c.isalpha() for c in cnpj_sem_mascara(cnpj))


def cnpj_dv_confere(cnpj: str) -> bool:
    """True se os dígitos verificadores batem com o cálculo da Receita."""
    s = cnpj_sem_mascara(cnpj)
    if len(s) != 14 or not re.match(r"^[0-9A-Z]{12}\d{2}$", s):
        return False
    return dv_cnpj(s[:12]) == s[12:]


def _texto(v) -> bool:
    return isinstance(v, str) and bool(v.strip())


def _segredos(obj, caminho: str = "") -> list[str]:
    achados = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            atual = f"{caminho}.{k}" if caminho else k
            if any(p in k.lower() for p in PALAVRAS_SEGREDO):
                achados.append(atual)
            achados.extend(_segredos(v, atual))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            achados.extend(_segredos(v, f"{caminho}[{i}]"))
    return achados


def validar_cliente(dados: dict) -> list[str]:
    """Lista de erros do cadastro (vazia se estiver bom)."""
    erros: list[str] = []
    if not isinstance(dados, dict):
        return ["o cadastro precisa ser um objeto JSON"]
    for k in OBRIGATORIAS:
        if k not in dados:
            erros.append(f"falta '{k}'")
    if dados.get("versao_cadastro") != VERSAO:
        erros.append(f"versao_cadastro precisa ser {VERSAO}")
    if not (isinstance(dados.get("id"), str) and RE_ID.match(dados["id"])):
        erros.append("id precisa ser minúsculo, sem acento nem espaço (ex.: tech-ficticia)")
    if not _texto(dados.get("razao_social")):
        erros.append("razao_social vazia")
    if not (isinstance(dados.get("cnpj"), str) and RE_CNPJ.match(dados["cnpj"])):
        erros.append("cnpj precisa estar no formato 00.000.000/0000-00 (ou alfanumérico, como "
                     "12.ABC.345/01DE-35: letras maiúsculas nas 12 primeiras posições)")
    natureza = dados.get("natureza_juridica")
    if natureza in NATUREZAS_LEGADO:
        erros.append(f"natureza_juridica {natureza} não existe mais (virou SLU pela Lei 14.195/2021): "
                     "cadastre a natureza do cartão CNPJ atual (em geral SLU) e, se quiser guardar "
                     f"o histórico, use \"natureza_anterior\": \"{natureza}\"")
    elif natureza not in NATUREZAS:
        erros.append(f"natureza_juridica precisa ser um de: {', '.join(NATUREZAS)}")
    anterior = dados.get("natureza_anterior")
    if anterior is not None and anterior not in NATUREZAS + NATUREZAS_LEGADO:
        erros.append("natureza_anterior precisa ser uma natureza conhecida (ex.: EIRELI) ou null")
    regime = dados.get("regime")
    if regime not in REGIMES:
        erros.append(f"regime precisa ser um de: {', '.join(REGIMES)}")
    if dados.get("natureza_juridica") == "MEI" and regime != "mei":
        erros.append("natureza MEI pede regime 'mei'")
    if not (isinstance(dados.get("uf"), str) and re.match(r"^[A-Z]{2}$", dados["uf"])):
        erros.append("uf precisa ser a sigla com duas letras maiúsculas")
    if not (isinstance(dados.get("codigo_ibge"), str) and re.match(r"^\d{7}$", dados["codigo_ibge"])):
        erros.append("codigo_ibge precisa ter 7 dígitos")
    cnaes = dados.get("cnaes")
    if not isinstance(cnaes, list) or not cnaes:
        erros.append("cnaes precisa ser lista com pelo menos um CNAE")
    else:
        principais = 0
        for n, c in enumerate(cnaes, 1):
            if not isinstance(c, dict) or not RE_CNAE.match(str(c.get("codigo") or "")):
                erros.append(f"cnaes[{n}].codigo precisa estar no formato 0000-0/00")
                continue
            principais += bool(c.get("principal"))
        if principais != 1:
            erros.append("cnaes precisa ter exatamente um principal")
    perfil = dados.get("perfil")
    if not isinstance(perfil, dict):
        erros.append("perfil precisa ser um objeto com as condições (sim ou não)")
        perfil = {}
    for k, v in perfil.items():
        if k not in CONDICOES:
            erros.append(f"perfil.{k} não está no vocabulário (CONDICOES de cliente.py)")
        elif not isinstance(v, bool):
            erros.append(f"perfil.{k} precisa ser true ou false")
    faltam = [k for k in CONDICOES if k not in perfil]
    if faltam:
        erros.append(f"perfil sem as condições: {', '.join(faltam)} (declare true ou false)")
    socios = dados.get("socios")
    if not isinstance(socios, list):
        erros.append("socios precisa ser lista")
    else:
        for n, s in enumerate(socios, 1):
            if not isinstance(s, dict) or not _texto(s.get("nome")):
                erros.append(f"socios[{n}].nome vazio")
            elif s.get("cpf") is not None and not RE_CPF.match(str(s["cpf"])):
                erros.append(f"socios[{n}].cpf precisa estar no formato 000.000.000-00")
        if perfil.get("tem_pro_labore") and not any(
                isinstance(s, dict) and (s.get("pro_labore") or 0) > 0 for s in socios):
            erros.append("perfil.tem_pro_labore é true, mas nenhum sócio tem pro_labore")
    funcionarios = dados.get("funcionarios")
    if not isinstance(funcionarios, list):
        erros.append("funcionarios precisa ser lista ([] quando não há)")
    else:
        for n, f in enumerate(funcionarios, 1):
            if not isinstance(f, dict) or not _texto(f.get("nome")):
                erros.append(f"funcionarios[{n}].nome vazio")
            elif f.get("admissao") and not RE_DATA.match(str(f["admissao"])):
                erros.append(f"funcionarios[{n}].admissao precisa ser AAAA-MM-DD")
        if bool(funcionarios) != bool(perfil.get("tem_funcionarios")):
            erros.append("perfil.tem_funcionarios não bate com a lista de funcionarios")
    for k in ("sistemas", "acessos", "contato", "honorarios"):
        if k in dados and not isinstance(dados[k], dict):
            erros.append(f"{k} precisa ser um objeto")
    servicos = dados.get("servicos", [])
    if not isinstance(servicos, list):
        erros.append("servicos precisa ser lista")
    elif perfil.get("emite_nfse") and not servicos:
        erros.append("perfil.emite_nfse é true, mas falta a lista servicos (descrição e códigos da nota)")
    for caminho in _segredos(dados):
        erros.append(f"'{caminho}' parece senha ou token: o cadastro não guarda segredo, "
                     "diga só onde ele fica (ex.: 'no cofre do escritório')")
    return erros


def avisos_cliente(dados: dict) -> list[str]:
    """Avisos que não bloqueiam o cadastro, mas pedem conferência da contadora."""
    avisos: list[str] = []
    cnpj = dados.get("cnpj") if isinstance(dados, dict) else None
    if isinstance(cnpj, str) and RE_CNPJ.match(cnpj) and not cnpj_dv_confere(cnpj):
        avisos.append("o dígito verificador do cnpj não confere: se for cliente real, confira no "
                      "cartão CNPJ (os clientes fictícios de exemplo têm dígito inválido de propósito)")
    if isinstance(dados, dict) and dados.get("natureza_anterior") in NATUREZAS_LEGADO:
        avisos.append(f"natureza_anterior {dados['natureza_anterior']}: confira se o contrato social e o "
                      "cartão CNPJ já trazem a natureza atual (SLU)")
    return avisos


def condicoes(dados: dict) -> set[str]:
    """Regime e condições verdadeiras do cliente, no vocabulário da ficha (aplica_a)."""
    perfil = dados.get("perfil") or {}
    return {dados.get("regime")} | {k for k, v in perfil.items() if v is True}


def aplica(aplica_a: dict, dados: dict, mes: int | None = None) -> bool:
    """Diz se um POP com este `aplica_a` vale para o cliente (e para o mês, se dado)."""
    aplica_a = aplica_a or {}
    regimes = aplica_a.get("regimes") or []
    if regimes and dados.get("regime") not in regimes:
        return False
    tem = condicoes(dados)
    if any(c not in tem for c in aplica_a.get("condicoes") or []):
        return False
    meses = aplica_a.get("meses") or []
    if mes is not None and meses and mes not in meses:
        return False
    return True


def carregar(caminho: str | Path) -> dict:
    return json.loads(Path(caminho).read_text(encoding="utf-8"))


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) < 2 or argv[0] not in ("validar", "condicoes"):
        print(__doc__.split("Uso:")[1].split("Sem dependências")[0].strip())
        return 2
    if argv[0] == "condicoes":
        print("\n".join(sorted(condicoes(carregar(argv[1])))))
        return 0
    falhou = False
    for arq in argv[1:]:
        dados = carregar(arq)
        erros = validar_cliente(dados)
        for e in erros:
            print(f"{arq}: {e}")
        for a in avisos_cliente(dados):
            print(f"{arq}: aviso: {a}")
        falhou |= bool(erros)
        if not erros:
            print(f"{arq}: ok")
    return 1 if falhou else 0


if __name__ == "__main__":
    raise SystemExit(main())
