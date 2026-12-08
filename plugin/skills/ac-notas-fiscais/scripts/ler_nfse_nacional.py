#!/usr/bin/env python3
"""Lê o XML da NFS-e do padrão nacional e confere cada nota com o lote aprovado.

Uso:
  python3 ler_nfse_nacional.py ler <arquivo.xml|pasta> [--saida notas.json]
  python3 ler_nfse_nacional.py conferir --xml <arquivo.xml|pasta> --lote lote.json [--saida conferencia.json]
  python3 ler_nfse_nacional.py conferir-leiaute --xsd <pasta com tiposComplexos_*.xsd>

`ler` imprime um JSON com os campos de cada nota. `conferir` devolve, para cada
XML, OK ou DIVERGE com o campo que não bate com a linha aprovada do lote, e
lista as linhas aprovadas que ficaram sem XML. Sai 0 quando tudo confere, 1
quando há divergência ou nota faltando e 2 quando nenhum XML pôde ser lido.

Só biblioteca padrão. O script não decide tributação: só lê e compara.

Leiaute conferido em 30/11/2026 nos XSD oficiais guardados na base
ac-base-conhecimento (id fiscal:FIS-KB-007, commit d272223 da base):
- fiscal/tabelas/nfse-xsd/producao-v1.01-20260209/ (leiaute 1.01 em produção;
  raiz NFSe em NFSe_v1.01.xsd, tipos em tiposComplexos_v1.01.xsd)
- fiscal/tabelas/nfse-xsd/producao-restrita-v1.01-20261124/ (já com a NT 009
  v1.01, Releases 1 e 2, que entra em produção em 07/12/2026)
- fiscal/tabelas/nfse-xsd/producao-v1.01-20260209/legado-v1.00/ (leiaute 1.00)
Namespace http://www.sped.fazenda.gov.br/nfse nas três. Os 53 caminhos de tag
lidos aqui existem com o mesmo nome nas versões 1.01 (produção e NT 009); no
1.00 só faltam os grupos IBSCBS, que o script trata como opcional.
O que a NT 009 muda e afeta a leitura: CNPJ alfanumérico (CNPJ, chave e Id
passam a aceitar letras; o script guarda letras em maiúsculas) e nome do
tomador opcional (xNome). As outras mudanças (finNFSe, destinatário, ajuste de
base no lugar de dedução/redução, verCalcIBSCBS) ficam em tags que o script
não lê. Reconferir as tags a cada nova versão do XSD na base.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from decimal import Decimal, InvalidOperation
from pathlib import Path

NS = "http://www.sped.fazenda.gov.br/nfse"
N = "{" + NS + "}"

LEIAUTE = {
    "namespace": NS,
    "raiz": "NFSe",
    "versoes_aceitas": ["1.00", "1.01"],
    "fonte": "fiscal:FIS-KB-007",
    "base_commit": "d272223a355c7ca4ad6b8c0613340a91cbe54008",
    "xsd_conferidos": [
        {
            "arquivo": "fiscal/tabelas/nfse-xsd/producao-v1.01-20260209/tiposComplexos_v1.01.xsd",
            "sha256": "e8e09d525574cc224ca6d1f8d8eb0366043ab2a3aa8d0d234058e6244d60e371",
            "uso": "produção (leiaute 1.01)",
        },
        {
            "arquivo": "fiscal/tabelas/nfse-xsd/producao-restrita-v1.01-20261124/tiposComplexos_v1.01.xsd",
            "sha256": "3e72f4d443dfefb6c9eb97c97719261e2c0bba7a1542193729a1799ac3abdb96",
            "uso": "produção restrita com a NT 009 v1.01 (produção em 07/12/2026)",
        },
    ],
    "verificado_em": "2026-11-30",
    "reverificar_em": "2026-12-07",
}

# O que o script NÃO faz (aparece na saída para a contadora saber).
LACUNAS = [
    "assinatura digital não é verificada; a prova de autenticidade é a consulta pela chave no portal",
    "eventos (cancelamento, substituição) vêm em XML próprio e não são lidos aqui",
    "a alíquota do Simples informada na tela não é comparada: a tag que a guarda não foi confirmada (candidatas: tribMun/pAliq e totTrib/pTotTribSN)",
    "valor do ISS não é comparado: o lote não calcula ISS",
]

TIPO_RET_ISS = {"1": "não retido", "2": "retido pelo tomador", "3": "retido pelo intermediário"}
AMBIENTE = {"1": "producao", "2": "homologacao"}
OPCAO_SIMPLES = {"1": "não optante", "2": "MEI", "3": "ME/EPP"}


class ErroLeitura(Exception):
    pass


# ---------------------------------------------------------------- utilidades

def sha256(caminho: Path) -> str:
    return hashlib.sha256(Path(caminho).read_bytes()).hexdigest()


def so_digitos(valor) -> str | None:
    """Documento ou código sem pontuação. Mantém letras (CNPJ alfanumérico)."""
    if valor is None:
        return None
    texto = "".join(c for c in str(valor) if c.isalnum()).upper()
    return texto or None


def decimal(valor) -> Decimal | None:
    if valor is None or str(valor).strip() == "":
        return None
    try:
        return Decimal(str(valor).strip().replace(",", "."))
    except InvalidOperation:
        raise ErroLeitura(f"valor não numérico: {valor!r}")


def dinheiro(valor) -> str | None:
    d = decimal(valor)
    return None if d is None else str(d.quantize(Decimal("0.01")))


def texto_normalizado(valor) -> str:
    return " ".join(str(valor or "").split())


def _t(no, caminho: str):
    """Texto do primeiro elemento no caminho (com prefixo do namespace)."""
    if no is None:
        return None
    alvo = no.find("/".join(N + parte for parte in caminho.split("/")))
    if alvo is None or alvo.text is None:
        return None
    return alvo.text.strip()


def _no(no, caminho: str):
    if no is None:
        return None
    return no.find("/".join(N + parte for parte in caminho.split("/")))


def _documento(no):
    if no is None:
        return None, None
    for tag in ("CNPJ", "CPF", "NIF"):
        valor = _t(no, tag)
        if valor:
            return tag, valor
    nao_nif = _t(no, "cNaoNIF")
    if nao_nif is not None:
        return "cNaoNIF", nao_nif
    return None, None


# ---------------------------------------------------------------- leitura

def ler_xml(caminho: Path) -> dict:
    caminho = Path(caminho)
    try:
        raiz = ET.parse(caminho).getroot()
    except ET.ParseError as erro:
        raise ErroLeitura(f"XML mal formado: {erro}")
    if raiz.tag != N + "NFSe":
        local = raiz.tag.split("}")[-1]
        if local == "NFSe":
            raise ErroLeitura("raiz NFSe fora do namespace do padrão nacional (" + raiz.tag + ")")
        raise ErroLeitura(f"não é NFS-e do padrão nacional (raiz {local})")
    versao = raiz.get("versao")
    inf = _no(raiz, "infNFSe")
    if inf is None:
        raise ErroLeitura("sem infNFSe")
    dps = _no(inf, "DPS/infDPS")
    if dps is None:
        raise ErroLeitura("sem DPS/infDPS")

    ident = inf.get("Id")
    chave = ident[3:] if ident and ident.startswith("NFS") else None

    tipo_emit, doc_emit = _documento(_no(inf, "emit"))
    prest = _no(dps, "prest")
    tipo_prest, doc_prest = _documento(prest)
    toma = _no(dps, "toma")
    tipo_toma, doc_toma = _documento(toma)

    tp_ret = _t(dps, "valores/trib/tribMun/tpRetISSQN")
    tp_amb = _t(dps, "tpAmb")
    op_simples = _t(prest, "regTrib/opSimpNac")

    lacunas = []
    if versao not in LEIAUTE["versoes_aceitas"]:
        lacunas.append(f"versão {versao!r} fora das conferidas ({', '.join(LEIAUTE['versoes_aceitas'])}): reconferir as tags")

    return {
        "arquivo": caminho.name,
        "sha256": sha256(caminho),
        "versao": versao,
        "id": ident,
        "chave": chave,
        "numero": _t(inf, "nNFSe"),
        "situacao_codigo": _t(inf, "cStat"),
        "ambiente": AMBIENTE.get(tp_amb, tp_amb),
        "data_processamento": _t(inf, "dhProc"),
        "data_emissao": _t(dps, "dhEmi"),
        "data_competencia": _t(dps, "dCompet"),
        "serie_dps": _t(dps, "serie"),
        "numero_dps": _t(dps, "nDPS"),
        "prestador": {
            "documento": so_digitos(doc_emit or doc_prest),
            "tipo": tipo_emit or tipo_prest,
            "documento_na_dps": so_digitos(doc_prest),
            "nome": _t(inf, "emit/xNome"),
            "inscricao_municipal": _t(inf, "emit/IM"),
            "municipio_codigo": _t(inf, "emit/enderNac/cMun"),
            "opcao_simples": op_simples,
            "opcao_simples_texto": OPCAO_SIMPLES.get(op_simples),
            "regime_apuracao_simples": _t(prest, "regTrib/regApTribSN"),
        },
        "tomador": None if toma is None else {
            "documento": so_digitos(doc_toma) if tipo_toma != "cNaoNIF" else None,
            "tipo": tipo_toma,
            "nome": _t(toma, "xNome"),
            "municipio_codigo": _t(toma, "end/endNac/cMun"),
        },
        "codigo_tributacao_nacional": _t(dps, "serv/cServ/cTribNac"),
        "descricao_tributacao_nacional": _t(inf, "xTribNac"),
        "codigo_tributacao_municipal": _t(dps, "serv/cServ/cTribMun"),
        "nbs": _t(dps, "serv/cServ/cNBS"),
        "descricao_nbs": _t(inf, "xNBS"),
        "descricao": _t(dps, "serv/cServ/xDescServ"),
        "local_prestacao": {
            "codigo_ibge": _t(dps, "serv/locPrest/cLocPrestacao"),
            "codigo_pais": _t(dps, "serv/locPrest/cPaisPrestacao"),
            "nome": _t(inf, "xLocPrestacao"),
        },
        "municipio_incidencia": {
            "codigo_ibge": _t(inf, "cLocIncid"),
            "nome": _t(inf, "xLocIncid"),
        },
        "valor_servico": dinheiro(_t(dps, "valores/vServPrest/vServ")),
        "desconto_incondicionado": dinheiro(_t(dps, "valores/vDescCondIncond/vDescIncond")),
        "desconto_condicionado": dinheiro(_t(dps, "valores/vDescCondIncond/vDescCond")),
        "base_calculo_iss": dinheiro(_t(inf, "valores/vBC")),
        "aliquota_iss_aplicada": _t(inf, "valores/pAliqAplic"),
        "aliquota_iss_informada": _t(dps, "valores/trib/tribMun/pAliq"),
        "percentual_tributos_simples": _t(dps, "valores/trib/totTrib/pTotTribSN"),
        "valor_iss": dinheiro(_t(inf, "valores/vISSQN")),
        "iss_retido": None if tp_ret is None else tp_ret in ("2", "3"),
        "tipo_retencao_iss": tp_ret,
        "tipo_retencao_iss_texto": TIPO_RET_ISS.get(tp_ret),
        "retencoes_federais": {
            "cp": dinheiro(_t(dps, "valores/trib/tribFed/vRetCP")),
            "irrf": dinheiro(_t(dps, "valores/trib/tribFed/vRetIRRF")),
            "csll": dinheiro(_t(dps, "valores/trib/tribFed/vRetCSLL")),
        },
        "valor_total_retido": dinheiro(_t(inf, "valores/vTotalRet")),
        "valor_liquido": dinheiro(_t(inf, "valores/vLiq")),
        "substitui_chave": _t(dps, "subst/chSubstda"),
        "tem_grupo_ibscbs": _no(inf, "IBSCBS") is not None or _no(dps, "IBSCBS") is not None,
        "lacunas": lacunas,
    }


def listar_xml(origem) -> list[Path]:
    origem = Path(origem)
    if origem.is_dir():
        return sorted(p for p in origem.iterdir() if p.is_file() and p.suffix.lower() == ".xml")
    if origem.is_file():
        return [origem]
    raise ErroLeitura(f"não achei {origem}")


def ler_varios(origem) -> dict:
    notas, erros = [], []
    for arquivo in listar_xml(origem):
        try:
            notas.append(ler_xml(arquivo))
        except ErroLeitura as erro:
            erros.append({"arquivo": arquivo.name, "erro": str(erro)})
    return {"leiaute": LEIAUTE, "lacunas": LACUNAS, "notas": notas, "erros": erros}


# ---------------------------------------------------------------- comparação

def _iss_da_linha(linha: dict):
    ret = linha.get("retencoes") or {}
    return ret.get("iss")


def comparar_com_linha(nota: dict, linha: dict, lote: dict | None = None) -> tuple[list, list]:
    """Compara os campos de uma nota (lida do XML ou da tela) com a linha do lote.

    Devolve (divergencias, nao_conferidos). Campo ausente na nota entra em
    nao_conferidos (nunca vira OK em silêncio). Campo ausente na linha não é
    comparado.
    """
    lote = lote or {}
    divergencias, nao_conferidos = [], []

    def diverge(campo, esperado, encontrado, motivo=None):
        item = {"campo": campo, "lote": esperado, "xml": encontrado}
        if motivo:
            item["motivo"] = motivo
        divergencias.append(item)

    def comparar(campo, esperado, encontrado, normalizar=lambda v: v):
        if esperado is None:
            return
        if encontrado is None:
            nao_conferidos.append(campo)
            return
        if normalizar(esperado) != normalizar(encontrado):
            diverge(campo, esperado, encontrado)

    prestador = (nota.get("prestador") or {}).get("documento")
    comparar("prestador_documento", so_digitos(lote.get("cnpj_prestador")), prestador, so_digitos)

    if lote.get("regime") == "simples_me_epp":
        opcao = (nota.get("prestador") or {}).get("opcao_simples")
        if opcao is None:
            nao_conferidos.append("opcao_simples")
        elif opcao != "3":
            diverge("opcao_simples", "3 (ME/EPP)", opcao)

    tom_linha = (linha.get("tomador") or {})
    tom_nota = nota.get("tomador")
    if "tomador" in nota:
        esperado = so_digitos(tom_linha.get("documento"))
        encontrado = so_digitos((tom_nota or {}).get("documento"))
        if esperado != encontrado:
            diverge("tomador_documento", esperado, encontrado)
    else:
        nao_conferidos.append("tomador_documento")

    data = nota.get("data_competencia")
    if linha.get("data_competencia"):
        comparar("data_competencia", linha["data_competencia"], data)
    elif lote.get("competencia"):
        if data is None:
            nao_conferidos.append("competencia")
        elif data[:7] != lote["competencia"]:
            diverge("competencia", lote["competencia"], data[:7],
                    "a data de competência da nota cai em outro mês: muda a apuração")

    comparar("codigo_tributacao_nacional", linha.get("codigo_tributacao_nacional"),
             nota.get("codigo_tributacao_nacional"), so_digitos)
    comparar("nbs", linha.get("nbs"), nota.get("nbs"), so_digitos)
    comparar("descricao", linha.get("descricao"), nota.get("descricao"), texto_normalizado)
    comparar("valor_servico", linha.get("valor_servico"), nota.get("valor_servico"), decimal)
    if linha.get("desconto_incondicionado") is not None:
        if "desconto_incondicionado" not in nota:
            nao_conferidos.append("desconto_incondicionado")
        else:
            # No XML a tag é opcional: ausente quer dizer desconto zero.
            esperado = decimal(linha["desconto_incondicionado"]) or Decimal("0")
            encontrado = decimal(nota["desconto_incondicionado"]) or Decimal("0")
            if esperado != encontrado:
                diverge("desconto_incondicionado", linha["desconto_incondicionado"], nota["desconto_incondicionado"])

    local = (linha.get("local_prestacao") or {}).get("codigo_ibge")
    comparar("local_prestacao", local, (nota.get("local_prestacao") or {}).get("codigo_ibge"), so_digitos)

    iss_linha = _iss_da_linha(linha)
    if iss_linha is not None:
        if nota.get("iss_retido") is None:
            nao_conferidos.append("iss_retido")
        elif bool(iss_linha) != bool(nota["iss_retido"]):
            diverge("iss_retido", iss_linha, nota["iss_retido"])

    esperado_amb = lote.get("ambiente_esperado")
    if esperado_amb:
        comparar("ambiente", esperado_amb, nota.get("ambiente"))

    # Valor líquido: só dá para conferir sem retenção (vLiq = vServ - descontos - retidos).
    retencoes = linha.get("retencoes") or {}
    if linha.get("valor_servico") is not None and not any(retencoes.values()):
        if nota.get("valor_liquido") is None:
            nao_conferidos.append("valor_liquido")
        else:
            liquido = (decimal(linha["valor_servico"])
                       - (decimal(linha.get("desconto_incondicionado")) or 0)
                       - (decimal(linha.get("desconto_condicionado")) or 0))
            if decimal(nota["valor_liquido"]) != liquido:
                diverge("valor_liquido", str(liquido.quantize(Decimal("0.01"))), nota["valor_liquido"],
                        "sem retenção, o líquido deveria ser o valor menos os descontos")
    return divergencias, nao_conferidos


# ---------------------------------------------------------------- conferência

def _linhas_emissao(lote: dict) -> list[dict]:
    return [l for l in lote.get("linhas", []) if l.get("acao", "emitir") in ("emitir", "substituir")]


def _achar_linha(nota: dict, lote: dict, usadas: set):
    linhas = _linhas_emissao(lote)
    # 1. pelo número ou chave registrados na execução
    for linha in linhas:
        exe = linha.get("execucao") or {}
        if nota.get("chave") and exe.get("chave") and so_digitos(exe["chave"]) == nota["chave"]:
            return linha, None
        if nota.get("numero") and exe.get("numero") and str(exe["numero"]) == str(nota["numero"]):
            return linha, None
    # 2. pelo tomador e, se preciso, pelo valor
    doc = so_digitos((nota.get("tomador") or {}).get("documento"))
    candidatas = [l for l in linhas if l["id"] not in usadas
                  and so_digitos((l.get("tomador") or {}).get("documento")) == doc
                  and not (l.get("execucao") or {}).get("numero")]
    if len(candidatas) > 1:
        valor = decimal(nota.get("valor_servico"))
        mesmas = [l for l in candidatas if decimal(l.get("valor_servico")) == valor]
        if len(mesmas) == 1:
            return mesmas[0], None
        ids = ", ".join(l["id"] for l in candidatas)
        return None, f"mais de uma linha possível ({ids}): registre o número da nota no lote"
    if len(candidatas) == 1:
        return candidatas[0], None
    return None, "nenhuma linha do lote corresponde a esta nota"


def conferir(origem_xml, lote: dict) -> dict:
    lidas = ler_varios(origem_xml)
    resultado, usadas = [], set()
    for nota in lidas["notas"]:
        item = {
            "arquivo": nota["arquivo"],
            "sha256": nota["sha256"],
            "numero": nota["numero"],
            "chave": nota["chave"],
            "valor_servico": nota["valor_servico"],
            "linha_lote": None,
            "situacao": "OK",
            "divergencias": [],
            "nao_conferidos": [],
        }
        linha, problema = _achar_linha(nota, lote, usadas)
        if linha is None:
            item["situacao"] = "DIVERGE"
            item["divergencias"].append({"campo": "linha_do_lote", "lote": None, "xml": nota["numero"],
                                         "motivo": problema})
            resultado.append(item)
            continue
        item["linha_lote"] = linha["id"]
        if linha["id"] in usadas:
            item["divergencias"].append({"campo": "linha_do_lote", "lote": linha["id"], "xml": nota["numero"],
                                         "motivo": "outra nota já foi conferida com esta linha (nota em duplicidade?)"})
        usadas.add(linha["id"])
        if not linha.get("aprovacao"):
            item["divergencias"].append({"campo": "aprovacao", "lote": None, "xml": nota["numero"],
                                         "motivo": "nota emitida sem o ok da contadora para esta linha"})
        div, nao = comparar_com_linha(nota, linha, lote)
        item["divergencias"].extend(div)
        item["nao_conferidos"] = nao
        item["lacunas"] = nota["lacunas"]
        if item["divergencias"]:
            item["situacao"] = "DIVERGE"
        resultado.append(item)

    sem_xml = [
        {"id": l["id"], "tomador": (l.get("tomador") or {}).get("nome"), "valor_servico": l.get("valor_servico"),
         "execucao": (l.get("execucao") or {}).get("situacao")}
        for l in _linhas_emissao(lote)
        if l.get("aprovacao") and l["id"] not in usadas
        and (l.get("execucao") or {}).get("situacao") != "parada"
    ]
    ok = sum(1 for r in resultado if r["situacao"] == "OK")
    return {
        "lote": {"cliente": lote.get("cliente"), "competencia": lote.get("competencia")},
        "leiaute": LEIAUTE,
        "lacunas": LACUNAS,
        "resumo": {"notas_lidas": len(lidas["notas"]), "ok": ok, "diverge": len(resultado) - ok,
                   "linhas_aprovadas_sem_xml": len(sem_xml), "xml_com_erro": len(lidas["erros"])},
        "notas": resultado,
        "linhas_aprovadas_sem_xml": sem_xml,
        "erros": lidas["erros"],
    }


# ---------------------------------------------------------------- leiaute

# Caminhos de tag que ler_xml usa, a partir do tipo TCNFSe (raiz NFSe).
CAMINHOS_LIDOS = (
    "infNFSe/@Id infNFSe/xLocPrestacao infNFSe/nNFSe infNFSe/cLocIncid infNFSe/xLocIncid "
    "infNFSe/xTribNac infNFSe/xNBS infNFSe/cStat infNFSe/dhProc "
    "infNFSe/emit/CNPJ infNFSe/emit/CPF infNFSe/emit/IM infNFSe/emit/xNome infNFSe/emit/enderNac/cMun "
    "infNFSe/valores/vBC infNFSe/valores/pAliqAplic infNFSe/valores/vISSQN infNFSe/valores/vTotalRet "
    "infNFSe/valores/vLiq infNFSe/IBSCBS infNFSe/DPS "
    "infNFSe/DPS/infDPS/tpAmb infNFSe/DPS/infDPS/dhEmi infNFSe/DPS/infDPS/serie infNFSe/DPS/infDPS/nDPS "
    "infNFSe/DPS/infDPS/dCompet infNFSe/DPS/infDPS/subst/chSubstda "
    "infNFSe/DPS/infDPS/prest/CNPJ infNFSe/DPS/infDPS/prest/CPF "
    "infNFSe/DPS/infDPS/prest/regTrib/opSimpNac infNFSe/DPS/infDPS/prest/regTrib/regApTribSN "
    "infNFSe/DPS/infDPS/toma/CNPJ infNFSe/DPS/infDPS/toma/CPF infNFSe/DPS/infDPS/toma/NIF "
    "infNFSe/DPS/infDPS/toma/cNaoNIF infNFSe/DPS/infDPS/toma/xNome infNFSe/DPS/infDPS/toma/end/endNac/cMun "
    "infNFSe/DPS/infDPS/serv/locPrest/cLocPrestacao infNFSe/DPS/infDPS/serv/locPrest/cPaisPrestacao "
    "infNFSe/DPS/infDPS/serv/cServ/cTribNac infNFSe/DPS/infDPS/serv/cServ/cTribMun "
    "infNFSe/DPS/infDPS/serv/cServ/xDescServ infNFSe/DPS/infDPS/serv/cServ/cNBS "
    "infNFSe/DPS/infDPS/valores/vServPrest/vServ infNFSe/DPS/infDPS/valores/vDescCondIncond/vDescIncond "
    "infNFSe/DPS/infDPS/valores/vDescCondIncond/vDescCond infNFSe/DPS/infDPS/valores/trib/tribMun/tpRetISSQN "
    "infNFSe/DPS/infDPS/valores/trib/tribMun/pAliq infNFSe/DPS/infDPS/valores/trib/tribFed/vRetCP "
    "infNFSe/DPS/infDPS/valores/trib/tribFed/vRetIRRF infNFSe/DPS/infDPS/valores/trib/tribFed/vRetCSLL "
    "infNFSe/DPS/infDPS/valores/trib/totTrib/pTotTribSN infNFSe/DPS/infDPS/IBSCBS"
).split()


def conferir_leiaute(pasta_xsd) -> dict:
    """Confere se cada caminho lido existe nos XSD de uma pasta (ex.: nova versão na base)."""
    xs = "{http://www.w3.org/2001/XMLSchema}"
    pasta = Path(pasta_xsd)
    arquivos = sorted(pasta.glob("tiposComplexos_*.xsd"))
    if not arquivos:
        raise ErroLeitura(f"sem tiposComplexos_*.xsd em {pasta}")
    raiz = ET.parse(arquivos[-1]).getroot()
    if raiz.get("targetNamespace") != NS:
        raise ErroLeitura(f"namespace do XSD é {raiz.get('targetNamespace')!r}, não {NS!r}")
    tipos = {ct.get("name"): ct for ct in raiz.iter(xs + "complexType") if ct.get("name")}

    def filho(tipo, nome):
        ct = tipos.get(tipo)
        if ct is None:
            return None
        if nome.startswith("@"):
            return next((a.get("type") or "?" for a in ct.iter(xs + "attribute") if a.get("name") == nome[1:]), None)
        return next((e.get("type") or "?" for e in ct.iter(xs + "element") if e.get("name") == nome), None)

    faltando = []
    for caminho in CAMINHOS_LIDOS:
        tipo = "TCNFSe"
        for parte in caminho.split("/"):
            tipo = filho(tipo, parte)
            if tipo is None:
                faltando.append(caminho)
                break
    return {"arquivo": arquivos[-1].name, "sha256": sha256(arquivos[-1]), "namespace": NS,
            "caminhos": len(CAMINHOS_LIDOS), "faltando": faltando, "ok": not faltando}


# ---------------------------------------------------------------- CLI

def _escrever(dados: dict, saida) -> None:
    texto = json.dumps(dados, ensure_ascii=False, indent=2) + "\n"
    if saida:
        Path(saida).write_text(texto, encoding="utf-8")
    sys.stdout.write(texto)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="comando", required=True)
    p_ler = sub.add_parser("ler", help="lê um XML ou uma pasta de XMLs")
    p_ler.add_argument("origem")
    p_ler.add_argument("--saida")
    p_conf = sub.add_parser("conferir", help="confere os XMLs com o lote aprovado")
    p_conf.add_argument("--xml", required=True)
    p_conf.add_argument("--lote", required=True)
    p_conf.add_argument("--saida")
    p_lei = sub.add_parser("conferir-leiaute", help="confere as tags lidas contra uma pasta de XSD")
    p_lei.add_argument("--xsd", required=True, help="pasta com tiposComplexos_*.xsd (ex.: da base)")
    args = parser.parse_args(argv)

    try:
        if args.comando == "ler":
            dados = ler_varios(args.origem)
            _escrever(dados, args.saida)
            return 0 if dados["notas"] and not dados["erros"] else (1 if dados["notas"] else 2)
        if args.comando == "conferir-leiaute":
            dados = conferir_leiaute(args.xsd)
            _escrever(dados, None)
            return 0 if dados["ok"] else 1
        lote = json.loads(Path(args.lote).read_text(encoding="utf-8"))
        dados = conferir(args.xml, lote)
        _escrever(dados, args.saida)
    except ErroLeitura as erro:
        sys.stderr.write(f"erro: {erro}\n")
        return 2
    r = dados["resumo"]
    if r["notas_lidas"] == 0:
        return 2
    return 0 if r["diverge"] == 0 and r["linhas_aprovadas_sem_xml"] == 0 and r["xml_com_erro"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
