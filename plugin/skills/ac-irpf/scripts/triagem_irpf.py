#!/usr/bin/env python3
"""Triagem do cliente de IRPF (POPs FIS-20, FIS-51, FIS-52 e COM-31).

As regras vêm de dados/irpf-<exercício>.json: irpf-2026.json (ano-calendário 2025) e
irpf-2027.json (ano-calendário 2026, primeiro ano da Lei 15.270). Sem --dados, o
script escolhe pelo ano_calendario do questionário.

Lê o questionário respondido pelo cliente e devolve, em JSON (e em Markdown, se
pedido):
  1. o perfil do cliente (assalariado, autônomo, aluguel, investimentos, ganho
     de capital, rural, exterior, dependentes, saúde, educação, bens...);
  2. a obrigatoriedade de declarar, com a regra e a fonte de cada critério.
     Critério sem fonte na base (LACUNA DE FONTE OFICIAL, ver
     dados/irpf-2026.json) não é decidido: o script conclui "nao_da_para_afirmar"
     e pede a conferência da contadora no site da Receita;
  3. a lista de documentos por perfil (POP FIS-52), sem duplicar item;
  4. a classe de complexidade (simples, media, complexa) com os motivos, para o
     COM-31 escolher o pacote. Preço NÃO é calculado: o pacote e o valor vêm do
     POP COM-31, do FIN-03 e da contadora.

Nunca decide regra de memória. A contadora pode preencher uma lacuna num
arquivo de limites (modelo --tipo limites) com a fonte escrita e a data; sem
fonte, o valor é ignorado e o aviso aparece. Só biblioteca padrão.

Uso:
  python3 triagem_irpf.py modelo --saida questionario.json
  python3 triagem_irpf.py modelo --tipo limites --saida limites.json
  python3 triagem_irpf.py triar --questionario questionario.json --saida triagem.json
        [--md triagem.md] [--limites limites.json] [--dados dados/irpf-2027.json]

Sai com 0 quando gerou a triagem e com 2 se o questionário não pôde ser lido.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path

PASTA_DADOS = Path(__file__).resolve().parent.parent / "dados"
DADOS_PADRAO = PASTA_DADOS / "irpf-2026.json"
LACUNA = "LACUNA DE FONTE OFICIAL"
CLASSES = ("simples", "media", "complexa")
# Nomes dos pacotes do COM-31. Só o nome: o valor vem do FIN-03 e da contadora.
PACOTE_POR_CLASSE = {"simples": "IRPF Simples", "media": "IRPF Intermediário", "complexa": "IRPF Completo"}


class ErroTriagem(Exception):
    pass


# ---------------------------------------------------------------- utilidades

def so_digitos(texto) -> str:
    return re.sub(r"\D", "", str(texto or ""))


def cpf_valido(cpf) -> bool:
    d = so_digitos(cpf)
    if len(d) != 11 or len(set(d)) == 1:
        return False
    for tam in (9, 10):
        soma = sum(int(d[i]) * (tam + 1 - i) for i in range(tam))
        digito = (soma * 10) % 11 % 10
        if digito != int(d[tam]):
            return False
    return True


def mascarar_cpf(cpf) -> str:
    d = so_digitos(cpf)
    return f"***.***.***-{d[-2:]}" if len(d) >= 2 else "(sem CPF)"


def para_decimal(valor):
    """Número do questionário para Decimal. None, vazio ou ilegível voltam None."""
    if valor is None or isinstance(valor, bool):
        return None
    if isinstance(valor, (int, float)):
        return Decimal(str(valor))
    texto = str(valor).strip().replace("R$", "").replace(" ", "")
    if not texto:
        return None
    if "," in texto:
        texto = texto.replace(".", "").replace(",", ".")
    try:
        return Decimal(texto)
    except InvalidOperation:
        return None


def dinheiro(valor: Decimal) -> str:
    return f"{valor.quantize(Decimal('0.01')):.2f}"


def sha256_bytes(dado: bytes) -> str:
    return hashlib.sha256(dado).hexdigest()


def agora(em: str | None = None) -> str:
    return em or datetime.now().astimezone().isoformat(timespec="seconds")


def sim(valor) -> bool:
    return valor is True


# ---------------------------------------------------------------- modelos

def modelo_questionario() -> dict:
    return {
        "versao": 1,
        "aviso": "Cliente fictício. CPF inválido de propósito. Copie, preencha com as respostas do cliente real "
                 "e guarde só na pasta do escritório. true ou false; null quando o cliente ainda não respondeu.",
        "ano_calendario": 2026,
        "contribuinte": {
            "nome": "Maria Fictícia da Silva",
            "cpf": "000.000.000-00",
            "data_nascimento": "1985-03-10",
            "ocupacao": "Analista de sistemas (CLT)"
        },
        "fontes_de_renda": {
            "salario_clt": True,
            "autonomo": False,
            "aluguel_recebido": True,
            "aposentadoria_pensao": False,
            "socio_empresa": False,
            "investimentos": True,
            "previdencia_privada": False,
            "criptoativos": False,
            "apostas": False,
            "numero_fontes_pagadoras": 1
        },
        "fatos_do_ano": {
            "ganho_capital": False,
            "operacoes_bolsa": False,
            "rural": False,
            "exterior": False,
            "residente_mudanca": False,
            "venda_imovel_reinvestimento": False,
            "lucros_acima_50mil_mes": False,
            "cripto_fora_de_corretora_nacional": False
        },
        "dependentes": [
            {"nome": "Filho Fictício da Silva", "cpf": "000.000.001-91", "parentesco": "filho", "data_nascimento": "2015-06-01"}
        ],
        "despesas": {
            "saude": True,
            "educacao": True,
            "pensao_alimenticia_paga": False,
            "doacoes": False,
            "livro_caixa": False
        },
        "bens": {
            "imoveis": True,
            "veiculos": True,
            "contas_e_aplicacoes": True,
            "participacoes_societarias": False,
            "dividas_e_financiamentos": True
        },
        "valores_do_ano": {
            "rendimentos_tributaveis": "98000.00",
            "rendimentos_isentos": "4200.00",
            "bens_total_31_12": "310000.00",
            "rural_receita_bruta": "0.00",
            "renda_total_ano": "102200.00"
        },
        "declaracao_anterior": True,
        "pre_preenchida_disponivel": None,
        "autorizou_uso_de_ia": None
    }


def modelo_limites() -> dict:
    return {
        "aviso": "Preencha só o que você conferiu no site da Receita Federal (ou em ato oficial). Sem 'fonte' e "
                 "'verificado_em' escritos, o script ignora o critério e continua dizendo 'nao_da_para_afirmar'. "
                 "Os valores abaixo estão vazios de propósito: a IA não escreve limite de memória.",
        "criterios": {
            "OBR-01": {"limite": None, "operador": "maior", "fonte": "", "vigencia": "", "verificado_em": ""},
            "OBR-02": {"limite": None, "operador": "maior", "fonte": "", "vigencia": "", "verificado_em": ""},
            "OBR-03": {"limite": None, "operador": "maior", "fonte": "", "vigencia": "", "verificado_em": ""},
            "OBR-04": {"limite": None, "operador": "maior", "fonte": "", "vigencia": "", "verificado_em": ""},
            "OBR-05": {"vale": None, "fonte": "", "vigencia": "", "verificado_em": ""},
            "OBR-06": {"vale": None, "fonte": "", "vigencia": "", "verificado_em": ""},
            "OBR-07": {"vale": None, "fonte": "", "vigencia": "", "verificado_em": ""},
            "OBR-08": {"vale": None, "fonte": "", "vigencia": "", "verificado_em": ""},
            "OBR-09": {"vale": None, "fonte": "", "vigencia": "", "verificado_em": ""}
        }
    }


# ---------------------------------------------------------------- leitura

def ler_json(caminho: Path, o_que: str) -> dict:
    try:
        dado = json.loads(Path(caminho).read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ErroTriagem(f"{o_que} não encontrado: {caminho}")
    except json.JSONDecodeError as erro:
        raise ErroTriagem(f"{o_que} não é JSON válido ({caminho}): {erro}")
    if not isinstance(dado, dict):
        raise ErroTriagem(f"{o_que} precisa ser um objeto JSON")
    return dado


def carregar_regras(caminho: Path | None = None) -> dict:
    return ler_json(caminho or DADOS_PADRAO, "dados das regras do IRPF")


def regras_do_ano(ano_calendario) -> Path:
    """Arquivo de regras do exercício seguinte ao ano-calendário; sem ele, o padrão (irpf-2026)."""
    try:
        caminho = PASTA_DADOS / f"irpf-{int(ano_calendario) + 1}.json"
    except (TypeError, ValueError):
        return DADOS_PADRAO
    return caminho if caminho.is_file() else DADOS_PADRAO


def limites_validos(limites: dict | None) -> tuple[dict, list[str]]:
    """Filtra o arquivo de limites da contadora: só vale com fonte e data escritas."""
    validos, avisos = {}, []
    for ident, item in ((limites or {}).get("criterios") or {}).items():
        if not isinstance(item, dict):
            continue
        tem_valor = item.get("limite") not in (None, "") or item.get("vale") is True
        if not tem_valor:
            continue
        fonte = str(item.get("fonte") or "").strip()
        data = str(item.get("verificado_em") or "").strip()
        if not fonte or not data:
            avisos.append(f"{ident}: limite informado sem fonte ou sem data de verificação; ignorado "
                          f"(continua {LACUNA})")
            continue
        if item.get("limite") not in (None, "") and para_decimal(item.get("limite")) is None:
            avisos.append(f"{ident}: limite '{item.get('limite')}' não é número; ignorado")
            continue
        validos[ident] = item
    return validos, avisos


# ---------------------------------------------------------------- obrigatoriedade

def resposta_do_criterio(q: dict, campo: str):
    for bloco in ("valores_do_ano", "fatos_do_ano"):
        if campo in (q.get(bloco) or {}):
            return q[bloco][campo]
    return None


def avaliar_criterio(crit: dict, q: dict, limites: dict) -> dict:
    ident, campo = crit["id"], crit["campo"]
    bruto = resposta_do_criterio(q, campo)
    saida = {"id": ident, "descricao": crit["descricao"], "campo": campo, "tipo": crit["tipo"]}
    regra = None
    if crit.get("status") != LACUNA and crit.get("fonte"):
        regra = {"limite": crit.get("limite"), "operador": "maior", "vale": crit.get("vale"),
                 "fonte": crit["fonte"], "vigencia": crit.get("vigencia"), "verificado_em": crit.get("verificado_em"),
                 "origem": "base"}
    elif ident in limites:
        item = limites[ident]
        regra = {"limite": item.get("limite"), "operador": item.get("operador") or "maior", "vale": item.get("vale"),
                 "fonte": item["fonte"], "vigencia": item.get("vigencia"), "verificado_em": item["verificado_em"],
                 "origem": "contadora"}
    if regra is None:
        saida.update({"situacao": "lacuna", "regra": LACUNA, "fonte": None,
                      "fonte_a_conferir": crit.get("fonte_a_conferir", []),
                      "resposta": bruto,
                      "texto": f"{LACUNA}: a base não traz esta regra. A contadora confere no site da Receita e "
                               f"informa no arquivo de limites."})
        return saida
    saida.update({"regra": regra, "fonte": regra["fonte"], "origem_da_regra": regra["origem"]})
    if crit["tipo"] == "valor":
        limite = para_decimal(regra["limite"])
        valor = para_decimal(bruto)
        saida["resposta"] = None if valor is None else dinheiro(valor)
        if valor is None:
            saida.update({"situacao": "pergunta", "texto": f"Falta o valor: {crit['pergunta']}"})
            return saida
        maior_ou_igual = regra["operador"] == "maior_ou_igual"
        atingido = valor >= limite if maior_ou_igual else valor > limite
        simbolo = ">=" if maior_ou_igual else ">"
        saida["situacao"] = "atingido" if atingido else "nao_atingido"
        saida["texto"] = f"{dinheiro(valor)} {simbolo} {dinheiro(limite)}: {'atinge' if atingido else 'não atinge'} o critério"
    else:
        saida["resposta"] = bruto
        if bruto is None:
            saida.update({"situacao": "pergunta", "texto": f"Falta a resposta: {crit['pergunta']}"})
            return saida
        if regra["vale"] is True:
            saida["situacao"] = "atingido" if bruto is True else "nao_atingido"
            saida["texto"] = "o fato ocorreu: atinge o critério" if bruto is True else "o fato não ocorreu"
        else:
            saida.update({"situacao": "lacuna", "texto": f"{LACUNA}: falta confirmar se o fato obriga"})
    return saida


def obrigatoriedade(q: dict, regras: dict, limites: dict) -> dict:
    criterios = [avaliar_criterio(c, q, limites) for c in regras["obrigatoriedade"]]
    atingidos = [c for c in criterios if c["situacao"] == "atingido"]
    abertos = [c for c in criterios if c["situacao"] in ("lacuna", "pergunta")]
    if atingidos:
        conclusao = "obrigado"
        mensagem = ("Obrigado a declarar por: " + ", ".join(c["id"] for c in atingidos) +
                    ". A contadora confirma a regra na fonte antes de comunicar o cliente.")
    elif abertos:
        conclusao = "nao_da_para_afirmar"
        lacunas = [c["id"] for c in abertos if c["situacao"] == "lacuna"]
        perguntas = [c["id"] for c in abertos if c["situacao"] == "pergunta"]
        partes = []
        if lacunas:
            partes.append(f"{len(lacunas)} critério(s) sem fonte na base ({', '.join(lacunas)}): {LACUNA}")
        if perguntas:
            partes.append(f"{len(perguntas)} critério(s) sem resposta do cliente ({', '.join(perguntas)})")
        mensagem = ("Não dá para afirmar se o cliente é obrigado a declarar. " + "; ".join(partes) +
                    ". Peça a conferência da contadora no site da Receita (fonte a abrir: fiscal:FIS-KB-036).")
    else:
        conclusao = "nao_obrigado"
        mensagem = ("Nenhum critério conferido obriga o cliente. Ele ainda pode declarar por opção "
                    "(por exemplo, para pedir restituição); a contadora decide.")
    return {"conclusao": conclusao, "criterios": criterios, "mensagem": mensagem,
            "conferencia_da_contadora": conclusao != "obrigado" or any(c.get("origem_da_regra") != "base" for c in atingidos)}


# ---------------------------------------------------------------- perfil e documentos

def _limite_triagem(regras: dict | None, chave: str):
    """Limite da triagem com fonte (dados/irpf-<ano>.json, bloco 'triagem'); None se o ano não tem a regra."""
    item = ((regras or {}).get("triagem") or {}).get(chave) or {}
    if not item.get("fonte"):
        return None
    return para_decimal(item.get("valor"))


def perfis_do_cliente(q: dict, regras: dict | None = None) -> list[str]:
    renda, fatos = q.get("fontes_de_renda") or {}, q.get("fatos_do_ano") or {}
    desp, bens = q.get("despesas") or {}, q.get("bens") or {}
    perfis = []

    def add(nome, cond):
        if cond and nome not in perfis:
            perfis.append(nome)

    add("assalariado", sim(renda.get("salario_clt")))
    add("autonomo", sim(renda.get("autonomo")))
    add("aluguel", sim(renda.get("aluguel_recebido")))
    add("aposentado_pensionista", sim(renda.get("aposentadoria_pensao")))
    add("socio_empresa", sim(renda.get("socio_empresa")))
    add("investimentos", sim(renda.get("investimentos")))
    add("previdencia_privada", sim(renda.get("previdencia_privada")))
    add("criptoativos", sim(renda.get("criptoativos")))
    add("ganho_capital", sim(fatos.get("ganho_capital")) or sim(fatos.get("venda_imovel_reinvestimento")))
    add("bolsa", sim(fatos.get("operacoes_bolsa")))
    add("rural", sim(fatos.get("rural")))
    add("exterior", sim(fatos.get("exterior")))
    add("mudanca_residencia", sim(fatos.get("residente_mudanca")))
    add("dependentes", bool(q.get("dependentes")))
    add("saude", sim(desp.get("saude")))
    add("educacao", sim(desp.get("educacao")))
    add("pensao_alimenticia", sim(desp.get("pensao_alimenticia_paga")))
    add("doacoes", sim(desp.get("doacoes")))
    add("livro_caixa", sim(desp.get("livro_caixa")))
    add("bens", any(sim(bens.get(k)) for k in ("imoveis", "veiculos", "contas_e_aplicacoes", "participacoes_societarias")))
    add("dividas", sim(bens.get("dividas_e_financiamentos")))
    add("apostas", sim(renda.get("apostas")))
    add("cripto_decripto", sim(renda.get("criptoativos")) and sim(fatos.get("cripto_fora_de_corretora_nacional")))
    # Lei 15.270: só nos anos em que o arquivo de regras traz o limite com fonte (ano-calendário 2026 em diante)
    if _limite_triagem(regras, "lucros_mensais_mesma_pj") is not None:
        add("lucros_com_retencao", sim(fatos.get("lucros_acima_50mil_mes")))
    limite_renda = _limite_triagem(regras, "renda_total_altas_rendas")
    renda_total = para_decimal((q.get("valores_do_ano") or {}).get("renda_total_ano"))
    if limite_renda is not None and renda_total is not None:
        add("altas_rendas", renda_total > limite_renda)
    return perfis


# (id, descrição, perfis que pedem; "base" = todo cliente, essencial = sem ele não segue)
DOCUMENTOS = [
    ("DOC-001", "CPF, título de eleitor e data de nascimento do contribuinte", ["base"], False),
    ("DOC-002", "Endereço completo, e-mail, telefone e profissão", ["base"], False),
    ("DOC-003", "Dados bancários (agência e conta) para a restituição", ["base"], False),
    ("DOC-004", "Declaração do ano anterior com o recibo, se não foi feita por nós", ["base"], False),
    ("DOC-005", "Autorização para consultar a pré-preenchida (o cliente entra no gov.br e autoriza; nunca enviar senha)", ["base"], False),
    ("DOC-010", "Informe de rendimentos de cada fonte pagadora (empregador)", ["assalariado"], True),
    ("DOC-011", "Recibos de autônomo (RPA) e comprovantes dos rendimentos de pessoa física e jurídica", ["autonomo"], True),
    ("DOC-012", "DARFs do carnê-leão pagos no ano", ["autonomo", "aluguel"], False),
    ("DOC-013", "Informe de rendimentos do INSS, do regime próprio ou da previdência de cada aposentadoria ou pensão", ["aposentado_pensionista"], True),
    ("DOC-014", "Informe de pró-labore e de distribuição de lucros emitido pela empresa", ["socio_empresa"], True),
    ("DOC-020", "Informe de aluguéis da imobiliária ou recibos de aluguel e contratos de locação", ["aluguel"], True),
    ("DOC-030", "Informe de rendimentos de todos os bancos e corretoras em que o CPF tem conta", ["investimentos", "bens"], True),
    ("DOC-031", "Informe de previdência privada (PGBL ou VGBL) com contribuições e saldo", ["previdencia_privada"], True),
    ("DOC-032", "Extrato com saldo em 31/12 e movimentações de cada corretora de criptoativos", ["criptoativos"], True),
    ("DOC-033", "Recibos de entrega da DeCripto (IN RFB 2.291/2025, desde 07/2026) de cada mês em que operou em corretora no exterior, P2P ou carteira própria; se faltar entrega, avisar a contadora", ["cripto_decripto"], True),
    ("DOC-034", "Extrato ou informe de cada plataforma de apostas com os prêmios do ano, o saldo em 31/12 e o comprovante da devolução do saldo (as bets foram proibidas pela MP 1.394/2026 em 25/09/2026)", ["apostas"], True),
    ("DOC-015", "Informe de rendimentos de cada empresa que pagou lucros, com o IRRF de 10% retido nos meses acima de R$ 50 mil (Lei 15.270), e as atas ou alterações que aprovaram a distribuição", ["lucros_com_retencao", "altas_rendas"], True),
    ("DOC-016", "Lista de todos os rendimentos do ano, inclusive isentos e tributados na fonte (lucros, aplicações, aluguéis), e demonstrações financeiras das empresas de que é sócio, para o IRPF mínimo e o redutor da Lei 15.270", ["altas_rendas"], True),
    ("DOC-040", "Contrato, escritura ou recibo de compra e de venda do bem vendido, com valores, datas e dados da outra parte", ["ganho_capital"], True),
    ("DOC-041", "DARF do imposto sobre o ganho de capital pago, se houver", ["ganho_capital"], False),
    ("DOC-042", "Informe da corretora, relatório de operações e DARFs pagos nas operações em bolsa", ["bolsa"], True),
    ("DOC-050", "Livro-caixa rural, notas e comprovantes de receitas e despesas da atividade rural", ["rural"], True),
    ("DOC-060", "Extratos com saldo em 31/12, comprovantes de bens e rendimentos e impostos pagos no exterior", ["exterior"], True),
    ("DOC-061", "Datas de entrada ou de saída do Brasil e comprovantes", ["mudanca_residencia"], False),
    ("DOC-070", "Dependentes: nome completo, CPF e data de nascimento de cada um", ["dependentes"], True),
    ("DOC-071", "Informe de rendimentos do dependente que teve renda, se houver", ["dependentes"], False),
    ("DOC-080", "Recibos e informes de despesas médicas, com nome, CPF ou CNPJ do prestador, valor e data", ["saude"], True),
    ("DOC-081", "Informe do plano de saúde com o valor pago no ano, por beneficiário", ["saude"], False),
    ("DOC-090", "Comprovantes de mensalidades escolares e cursos, com CNPJ da instituição e nome do aluno", ["educacao"], False),
    ("DOC-100", "Decisão judicial ou escritura da pensão alimentícia e comprovantes dos pagamentos", ["pensao_alimenticia"], False),
    ("DOC-101", "Recibos de doações e contribuições deduzíveis", ["doacoes"], False),
    ("DOC-102", "Livro-caixa e comprovantes das despesas do autônomo", ["livro_caixa"], False),
    ("DOC-110", "Documentos de compra ou venda dos bens (imóvel, terreno, veículo); veículo com RENAVAM", ["bens"], True),
    ("DOC-111", "Contrato social e participação em empresas, se for sócio", ["socio_empresa"], False),
    ("DOC-120", "Saldo devedor em 31/12 de financiamentos e empréstimos (contrato e extrato)", ["dividas"], False),
]


def documentos_por_perfil(perfis: list[str]) -> list[dict]:
    """Lista sem duplicar: um item pedido por dois perfis aparece uma vez, com os dois perfis."""
    ativos = set(perfis) | {"base"}
    lista = []
    for ident, descricao, pedem, essencial in DOCUMENTOS:
        motivos = [p for p in pedem if p in ativos]
        if motivos:
            lista.append({"id": ident, "descricao": descricao, "perfis": motivos, "essencial": essencial})
    return lista


# ---------------------------------------------------------------- complexidade

def complexidade(q: dict, perfis: list[str]) -> dict:
    renda = q.get("fontes_de_renda") or {}
    fatos = q.get("fatos_do_ano") or {}
    desp = q.get("despesas") or {}
    motivos_fiscal = []
    for perfil, texto in (("ganho_capital", "ganho de capital na venda de bem"),
                          ("bolsa", "operações em bolsa (renda variável)"),
                          ("exterior", "bens ou rendimentos no exterior"),
                          ("rural", "atividade rural"),
                          ("criptoativos", "criptoativos"),
                          ("mudanca_residencia", "mudança de residência fiscal"),
                          ("lucros_com_retencao", "lucros acima de R$ 50 mil no mês com IRRF retido (Lei 15.270)"),
                          ("altas_rendas", "renda total acima de R$ 600 mil no ano: IRPF mínimo e redutor (Lei 15.270)")):
        if perfil in perfis:
            motivos_fiscal.append(texto)
    motivos_complexa = [t for p, t in (("aluguel", "aluguel recebido (carnê-leão e informe)"),
                                       ("investimentos", "investimentos e vários informes"),
                                       ("autonomo", "renda de autônomo"),
                                       ("socio_empresa", "sócio de empresa (pró-labore e lucros)"),
                                       ("apostas", "ganhos com apostas (rendimento e saldo na bet)")) if p in perfis]
    n_fontes_pagadoras = para_decimal(renda.get("numero_fontes_pagadoras"))
    n_fontes_pagadoras = int(n_fontes_pagadoras) if n_fontes_pagadoras is not None else None
    n_tipos = sum(1 for k in ("salario_clt", "autonomo", "aluguel_recebido", "aposentadoria_pensao", "socio_empresa",
                              "investimentos") if sim(renda.get(k)))
    if (n_fontes_pagadoras or 0) >= 3:
        motivos_complexa.append(f"{n_fontes_pagadoras} fontes pagadoras")
    motivos_media = [t for p, t in (("dependentes", "dependentes"), ("saude", "despesas médicas"),
                                    ("educacao", "despesas com educação"),
                                    ("previdencia_privada", "previdência privada"),
                                    ("pensao_alimenticia", "pensão alimentícia"), ("doacoes", "doações"),
                                    ("aposentado_pensionista", "aposentadoria ou pensão"),
                                    ("dividas", "dívidas e financiamentos")) if p in perfis]
    if n_fontes_pagadoras == 2 or n_tipos == 2:
        motivos_media.append("mais de uma fonte de renda")
    if sim(desp.get("livro_caixa")):
        motivos_media.append("livro-caixa")
    if motivos_fiscal or motivos_complexa:
        classe = "complexa"
    elif motivos_media:
        classe = "media"
    else:
        classe = "simples"
    motivos = motivos_fiscal + motivos_complexa if classe == "complexa" else (motivos_media if classe == "media" else
              ["salário como fonte principal, poucas fontes e baixa complexidade documental"])
    return {
        "classe": classe,
        "motivos": motivos,
        "exige_analise_fiscal": bool(motivos_fiscal),
        "motivos_analise_fiscal": motivos_fiscal,
        "pacote_do_pop_com31": PACOTE_POR_CLASSE[classe],
        "preco": None,
        "nota": "Preço não é calculado aqui: o pacote e o valor vêm do COM-31, do FIN-03 e da contadora. "
                + ("COM-31, pare_se: caso que exige análise do Fiscal pode não caber no pacote; a contadora decide."
                   if motivos_fiscal else "A classe é sugestão; a contadora confirma antes da proposta."),
    }


# ---------------------------------------------------------------- triagem

def validar_questionario(q: dict) -> tuple[list[str], list[str]]:
    """(erros que impedem a triagem, avisos e perguntas em aberto)."""
    erros, avisos = [], []
    contribuinte = q.get("contribuinte")
    if not isinstance(contribuinte, dict):
        erros.append("falta o bloco 'contribuinte'")
        return erros, avisos
    if not contribuinte.get("nome"):
        erros.append("falta o nome do contribuinte")
    if not so_digitos(contribuinte.get("cpf")):
        erros.append("falta o CPF do contribuinte")
    elif not cpf_valido(contribuinte.get("cpf")):
        avisos.append("CPF do contribuinte não confere nos dígitos verificadores: corrigir antes de seguir")
    for i, dep in enumerate(q.get("dependentes") or [], start=1):
        if not so_digitos(dep.get("cpf")):
            avisos.append(f"dependente {i} sem CPF: peça o CPF")
        elif not cpf_valido(dep.get("cpf")):
            avisos.append(f"dependente {i}: CPF não confere nos dígitos verificadores")
    for bloco in ("fontes_de_renda", "fatos_do_ano", "despesas", "bens"):
        if not isinstance(q.get(bloco), dict):
            avisos.append(f"bloco '{bloco}' ausente: o cliente ainda não respondeu")
            continue
        for campo, valor in q[bloco].items():
            if valor is None:
                avisos.append(f"sem resposta: {bloco}.{campo}")
    if q.get("autorizou_uso_de_ia") is not True:
        avisos.append("cliente não autorizou o uso de IA nos documentos (FIS-20, pare_se): defina a regra de LGPD antes")
    if q.get("declaracao_anterior") is None:
        avisos.append("sem resposta: há declaração do ano anterior?")
    return erros, avisos


def triar(q: dict, regras: dict, limites_brutos: dict | None = None, em: str | None = None,
          hash_questionario: str | None = None) -> dict:
    erros, avisos = validar_questionario(q)
    if erros:
        raise ErroTriagem("; ".join(erros))
    limites, avisos_limites = limites_validos(limites_brutos)
    perfis = perfis_do_cliente(q, regras)
    obrig = obrigatoriedade(q, regras, limites)
    docs = documentos_por_perfil(perfis)
    compl = complexidade(q, perfis)
    contrib = q["contribuinte"]
    ano = q.get("ano_calendario")
    if ano is not None and ano != regras.get("ano_calendario"):
        avisos.append(f"questionário é do ano-calendário {ano}; as regras carregadas são do {regras.get('ano_calendario')}")
    return {
        "versao": 1,
        "gerado_em": agora(em),
        "exercicio": regras.get("exercicio"),
        "ano_calendario": regras.get("ano_calendario"),
        "contribuinte": {"nome": contrib["nome"], "cpf_mascarado": mascarar_cpf(contrib.get("cpf")),
                         "cpf_valido": cpf_valido(contrib.get("cpf"))},
        "questionario_sha256": hash_questionario,
        "perfis": perfis,
        "obrigatoriedade": obrig,
        "documentos": docs,
        "documentos_essenciais": [d["id"] for d in docs if d["essencial"]],
        "complexidade": compl,
        "avisos": avisos + avisos_limites,
        "regras_com_lacuna": sorted(c["id"] for c in obrig["criterios"] if c["situacao"] == "lacuna"),
        "fonte_das_regras": f"dados/{regras.get('id', 'irpf')}.json",
        "proximo_passo": "A contadora lê a triagem, confere as lacunas e os avisos e aprova o envio da lista de "
                         "documentos ao cliente (FIS-52). A IA não envia nada ao cliente.",
    }


def para_markdown(t: dict) -> str:
    c = t["contribuinte"]
    linhas = [f"# Triagem IRPF {t['exercicio']} (ano-calendário {t['ano_calendario']})", "",
              f"Contribuinte: {c['nome']} (CPF {c['cpf_mascarado']}{'' if c['cpf_valido'] else ', dígitos NÃO conferem'})",
              f"Gerada em {t['gerado_em']}", "",
              "## Perfil", ", ".join(t["perfis"]) or "(sem perfil informado)", "",
              "## Obrigatoriedade de declarar", f"**{t['obrigatoriedade']['conclusao']}**: {t['obrigatoriedade']['mensagem']}", "",
              "| Critério | Situação | Regra e fonte |", "|---|---|---|"]
    for crit in t["obrigatoriedade"]["criterios"]:
        regra = crit["regra"] if crit["regra"] == LACUNA else f"{crit.get('fonte')} ({crit.get('origem_da_regra')})"
        linhas.append(f"| {crit['id']} {crit['descricao']} | {crit['situacao']} | {regra} |")
    linhas += ["", "## Documentos a pedir (FIS-52)"]
    for d in t["documentos"]:
        linhas.append(f"- [ ] {d['descricao']}{' (essencial)' if d['essencial'] else ''} [{d['id']}; {', '.join(d['perfis'])}]")
    comp = t["complexidade"]
    linhas += ["", "## Complexidade (para o COM-31)", f"Classe **{comp['classe']}**: " + "; ".join(comp["motivos"]),
               f"Pacote do POP: {comp['pacote_do_pop_com31']}. Preço: não calculado.", comp["nota"]]
    if t["avisos"]:
        linhas += ["", "## Avisos e perguntas em aberto"] + [f"- {a}" for a in t["avisos"]]
    linhas += ["", t["proximo_passo"], ""]
    return "\n".join(linhas)


# ---------------------------------------------------------------- linha de comando

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Triagem do cliente de IRPF")
    sub = ap.add_subparsers(dest="comando", required=True)
    p_mod = sub.add_parser("modelo", help="grava um modelo para copiar e preencher")
    p_mod.add_argument("--saida", required=True, type=Path)
    p_mod.add_argument("--tipo", choices=("questionario", "limites"), default="questionario")
    p_tri = sub.add_parser("triar", help="gera a triagem do cliente")
    p_tri.add_argument("--questionario", required=True, type=Path)
    p_tri.add_argument("--saida", required=True, type=Path)
    p_tri.add_argument("--md", type=Path)
    p_tri.add_argument("--limites", type=Path, help="limites conferidos pela contadora, com fonte")
    p_tri.add_argument("--dados", type=Path, help="tabela de regras (padrão: dados/irpf-<ano-calendário + 1>.json)")
    args = ap.parse_args(argv)
    try:
        if args.comando == "modelo":
            dado = modelo_questionario() if args.tipo == "questionario" else modelo_limites()
            args.saida.write_text(json.dumps(dado, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f"modelo gravado em {args.saida}")
            return 0
        q = ler_json(args.questionario, "questionário")
        limites = ler_json(args.limites, "arquivo de limites") if args.limites else None
        triagem = triar(q, carregar_regras(args.dados or regras_do_ano(q.get("ano_calendario"))), limites,
                        hash_questionario=sha256_bytes(args.questionario.read_bytes()))
    except ErroTriagem as erro:
        print(f"erro: {erro}", file=sys.stderr)
        return 2
    args.saida.write_text(json.dumps(triagem, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.md:
        args.md.write_text(para_markdown(triagem), encoding="utf-8")
    obrig, comp = triagem["obrigatoriedade"], triagem["complexidade"]
    print(f"obrigatoriedade: {obrig['conclusao']} | complexidade: {comp['classe']} | "
          f"documentos: {len(triagem['documentos'])} | avisos: {len(triagem['avisos'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
