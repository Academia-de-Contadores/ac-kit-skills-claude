#!/usr/bin/env python3
"""Monta o lote de NFS-e do mês (POP FIS-63) e guarda o ok da contadora.

Cada nota pedida vira uma linha em um de três estados:
  pronta    tudo veio da ficha ou do pedido; pode ir para o ok da contadora
  pergunta  algo precisa de resposta da contadora antes do ok
  fora      falta dado que a skill não pode inventar (fica fora com o motivo)

A skill NUNCA decide tributação. Código de tributação nacional, NBS, alíquota
e retenção vêm da ficha do cliente ou do pedido; o que faltar vira "fora" ou
"pergunta". Só biblioteca padrão.

Depois do ok, a IA emite no Emissor Nacional pelo navegador da contadora
(navegador integrado do app Claude ou Claude in Chrome), com o login dela, e
confere o resumo da tela com a linha aprovada antes de clicar em Emitir
(conferir-tela). O roteiro campo a campo é o modo manual de reserva: a
contadora emite sozinha seguindo o mesmo quadro. Depois, a IA lê o XML baixado
(registrar --xml e ler_nfse_nacional.py conferir).

Uso:
  montar        --ficha ficha.json --pedido pedido.json [--historico lote-anterior.json ...]
                [--anexo-viii nfse-anexo-viii-v1.02.00.csv] --saida lote.json
  aprovar       --lote lote.json --ids N1,N3 --por "Nome da contadora" --texto "pode emitir 1 e 3"
  roteiro       --lote lote.json [--ids N1,N3] [--saida roteiro.md]
  conferir-tela --lote lote.json --id N1 --tela tela.json   (resumo da tela, antes de Emitir)
  registrar     --lote lote.json --id N1 --situacao emitida --xml NFSe-42.xml   (número e chave lidos do XML)
  registrar     --lote lote.json --id N2 --situacao parada --motivo "resumo não bateu"
  relatorio     --lote lote.json

Respostas da contadora entram no pedido, na própria nota:
  "respostas": {"valor_fora_do_padrao": "confirmado com o cliente: projeto extra"}
e o lote é montado de novo. Pergunta tributária (retenção de ISS fora da sede)
só fecha com a decisão escrita no pedido ("retencoes": {"iss": true/false}) ou
na ficha ("iss_por_local"), nunca só com texto.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ler_nfse_nacional import ErroLeitura, comparar_com_linha, ler_xml, so_digitos  # noqa: E402

POP = "FIS-63"
ESTADOS = ("pronta", "pergunta", "fora")
ACOES = ("emitir", "cancelar", "substituir")
SITUACOES = ("emitida", "cancelada", "parada")
CAMPOS_ESSENCIAIS_TELA = ("valor_servico", "codigo_tributacao_nacional", "tomador_documento")
# Perguntas que fecham só com a decisão escrita (não basta texto de resposta).
SO_COM_DECISAO = {"retencao_iss_nao_definida"}


class ErroLote(Exception):
    pass


# ---------------------------------------------------------------- utilidades

def ler_json(caminho) -> dict:
    try:
        return json.loads(Path(caminho).read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ErroLote(f"arquivo não encontrado: {caminho}")
    except json.JSONDecodeError as erro:
        raise ErroLote(f"JSON inválido em {caminho}: {erro}")


def gravar_json(caminho, dados) -> None:
    Path(caminho).write_text(json.dumps(dados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def sha256(caminho) -> str:
    return hashlib.sha256(Path(caminho).read_bytes()).hexdigest()


def agora(valor=None) -> str:
    return valor or datetime.now().astimezone().isoformat(timespec="seconds")


def dinheiro(valor) -> Decimal | None:
    if valor is None or str(valor).strip() == "":
        return None
    try:
        d = Decimal(str(valor).strip().replace(",", "."))
    except InvalidOperation:
        return None
    return d.quantize(Decimal("0.01"))


def tipo_documento(doc: str | None) -> str | None:
    if not doc:
        return None
    if len(doc) == 14:
        return "CNPJ"
    if len(doc) == 11 and doc.isdigit():
        return "CPF"
    return "outro"


def mes_ano(competencia: str) -> str:
    ano, mes = competencia.split("-")
    return f"{mes}/{ano}"


def texto_retencoes(ret: dict) -> str:
    if not ret:
        return "sem retenção informada"
    partes = [f"{k.upper()} {'retido' if v else 'não retido'}" for k, v in sorted(ret.items()) if v is not None]
    return ", ".join(partes) or "sem retenção informada"


# ---------------------------------------------------------------- histórico

def carregar_historico(caminhos) -> tuple[list, list]:
    """Notas anteriores do cliente, de lotes antigos ou da saída do `ler`."""
    notas, entradas = [], []
    for caminho in caminhos or []:
        dados = ler_json(caminho)
        entradas.append({"papel": "historico", "arquivo": Path(caminho).name, "sha256": sha256(caminho)})
        if "linhas" in dados:
            for linha in dados["linhas"]:
                exe = linha.get("execucao") or {}
                if linha.get("acao", "emitir") != "emitir" or exe.get("situacao") != "emitida":
                    continue
                notas.append({
                    "competencia": dados.get("competencia"),
                    "tomador": so_digitos((linha.get("tomador") or {}).get("documento")),
                    "valor": dinheiro(linha.get("valor_servico")),
                    "retencoes": dict(linha.get("retencoes") or {}),
                    "local": so_digitos((linha.get("local_prestacao") or {}).get("codigo_ibge")),
                })
        elif "notas" in dados:
            for nota in dados["notas"]:
                notas.append({
                    "competencia": (nota.get("data_competencia") or "")[:7] or None,
                    "tomador": so_digitos((nota.get("tomador") or {}).get("documento")),
                    "valor": dinheiro(nota.get("valor_servico")),
                    "retencoes": {"iss": nota.get("iss_retido")},
                    "local": so_digitos((nota.get("local_prestacao") or {}).get("codigo_ibge")),
                })
        else:
            raise ErroLote(f"histórico sem 'linhas' nem 'notas': {caminho}")
    return [n for n in notas if n["valor"] is not None], entradas


def media(notas) -> Decimal | None:
    if not notas:
        return None
    total = sum((n["valor"] for n in notas), Decimal("0"))
    return (total / len(notas)).quantize(Decimal("0.01"))


def ultima_do_tomador(notas, doc, local=None):
    """Última nota do mesmo tomador no mesmo local (retenção depende do local)."""
    doc_notas = [n for n in notas if n["tomador"] == doc and n["competencia"]
                 and (local is None or n.get("local") in (None, local))]
    if not doc_notas:
        return None
    return sorted(doc_notas, key=lambda n: n["competencia"])[-1]


# ---------------------------------------------------------------- Anexo VIII

def carregar_anexo_viii(caminho) -> dict:
    """Anexo VIII da NFS-e (fiscal:FIS-KB-025): item da LC 116 -> NBS correlacionados.

    Lê o CSV da base sem alterar. Célula vazia em "Item LC 116" repete o item
    da linha de cima (no XLSX eram células agrupadas).
    """
    tabela, item = {}, None
    with open(caminho, encoding="utf-8", newline="") as arquivo:
        for registro in csv.DictReader(arquivo):
            if (registro.get("Item LC 116") or "").strip():
                item = registro["Item LC 116"].strip()
            nbs = so_digitos(registro.get("NBS"))
            if item and nbs:
                tabela.setdefault(item, set()).add(nbs)
    if not tabela:
        raise ErroLote(f"Anexo VIII vazio ou com colunas diferentes: {caminho}")
    return tabela


def _conferir_anexo_viii(linha, pedido_nota, anexo):
    codigo, nbs = linha.get("codigo_tributacao_nacional"), linha.get("nbs")
    if not anexo or not codigo or not nbs or len(codigo) < 4:
        return
    item = f"{codigo[:2]}.{codigo[2:4]}"
    if item not in anexo:
        linha["avisos"].append(f"item {item} não aparece no Anexo VIII (fiscal:FIS-KB-025): NBS não conferido")
        return
    if nbs not in anexo[item]:
        _pergunta(linha, pedido_nota, "nbs_fora_do_anexo_viii",
                  f"O NBS da ficha ({nbs}) não aparece no Anexo VIII v1.02.00 (fiscal:FIS-KB-025) para o item "
                  f"{item}. O anexo ainda é trabalho inicial e não rejeita nota, mas a contadora confirma o NBS.")


# ---------------------------------------------------------------- montagem

def _pergunta(linha, pedido_nota, codigo, texto, decisao_ok=False):
    respostas = pedido_nota.get("respostas") or {}
    resposta = respostas.get(codigo)
    respondida = bool(resposta and str(resposta).strip())
    if codigo in SO_COM_DECISAO:
        respondida = False
    if codigo == "local_prestacao_fora_da_sede":
        respondida = respondida and decisao_ok
    linha["perguntas"].append({
        "codigo": codigo,
        "texto": texto,
        "respondida": respondida,
        "resposta": resposta if respondida else None,
    })


def _montar_emissao(linha, pedido_nota, ficha, lote, historico, avisos_lote):
    """Preenche e confere os dados de uma nota a emitir (ou da substituta)."""
    servicos = ficha.get("servicos") or {}
    chave_servico = pedido_nota.get("servico")
    servico = servicos.get(chave_servico)
    linha["servico"] = chave_servico
    if servico is None:
        linha["motivos_fora"].append(f"serviço '{chave_servico}' não está na ficha")
        servico = {}

    codigo = servico.get("codigo_tributacao_nacional")
    nbs = servico.get("nbs")
    linha["codigo_tributacao_nacional"] = so_digitos(codigo)
    linha["nbs"] = so_digitos(nbs)
    if chave_servico in servicos:
        if not codigo:
            linha["motivos_fora"].append("falta código de tributação nacional na ficha")
        if not nbs:
            linha["motivos_fora"].append("falta NBS na ficha")
        linha["fonte_dos_dados"]["codigo_tributacao_nacional"] = "ficha"
        linha["fonte_dos_dados"]["nbs"] = "ficha"

    if ficha.get("regime") == "simples_me_epp":
        aliquota = ficha.get("aliquota_iss_simples") or {}
        linha["aliquota_iss_simples"] = aliquota.get("percentual")
        if not aliquota.get("percentual"):
            linha["motivos_fora"].append("falta alíquota do Simples na ficha")
        else:
            linha["fonte_dos_dados"]["aliquota_iss_simples"] = f"ficha: {aliquota.get('origem') or 'sem origem'}"
            if aliquota.get("competencia") != lote["competencia"]:
                _pergunta(linha, pedido_nota, "aliquota_de_outra_competencia",
                          f"A alíquota do Simples na ficha ({aliquota['percentual']}%) é da competência "
                          f"{aliquota.get('competencia') or 'não informada'}, não de {lote['competencia']}. "
                          "Confirmar a alíquota do mês na apuração.")

    valor = dinheiro(pedido_nota.get("valor"))
    if valor is None or valor <= 0:
        linha["motivos_fora"].append("valor ausente ou inválido no pedido")
    linha["valor_servico"] = None if valor is None else str(valor)
    desconto = dinheiro(pedido_nota.get("desconto_incondicionado")) or Decimal("0.00")
    linha["desconto_incondicionado"] = str(desconto)

    descricao = pedido_nota.get("descricao")
    if descricao:
        linha["fonte_dos_dados"]["descricao"] = "pedido"
    elif servico.get("descricao_padrao"):
        descricao = servico["descricao_padrao"].replace("{MM/AAAA}", mes_ano(lote["competencia"]))
        linha["fonte_dos_dados"]["descricao"] = "ficha (descrição padrão)"
    else:
        linha["motivos_fora"].append("falta descrição (nem no pedido nem padrão na ficha)")
    linha["descricao"] = descricao

    if pedido_nota.get("data_competencia"):
        linha["data_competencia"] = pedido_nota["data_competencia"]

    # Tomador
    tomadores = {so_digitos(k): v for k, v in (ficha.get("tomadores") or {}).items()}
    pedido_tom = pedido_nota.get("tomador") or {}
    doc = so_digitos(pedido_tom.get("documento"))
    cadastro = tomadores.get(doc) if doc else None
    linha["tomador"] = {
        "documento": doc,
        "tipo": tipo_documento(doc),
        "nome": (cadastro or {}).get("nome") or pedido_tom.get("nome"),
        "na_ficha": cadastro is not None,
    }
    if not doc:
        _pergunta(linha, pedido_nota, "tomador_sem_documento",
                  f"Tomador novo sem CNPJ ou CPF ({pedido_tom.get('nome') or 'sem nome'}). Pedir o documento "
                  "ao cliente, ou a contadora confirma emitir como 'Tomador não informado'.")
    elif cadastro is None:
        _pergunta(linha, pedido_nota, "tomador_novo",
                  f"Tomador novo ({doc}, {pedido_tom.get('nome') or 'sem nome'}), fora da ficha. Confirmar "
                  "CNPJ ou CPF, razão social e se ele retém algum tributo.")

    # Local da prestação
    sede = ficha.get("municipio_sede") or {}
    local = pedido_nota.get("local_prestacao")
    if not local:
        local = {"codigo_ibge": sede.get("codigo_ibge"), "nome": sede.get("nome")}
        linha["avisos"].append("local da prestação não veio no pedido: usado o da sede (ficha)")
    linha["local_prestacao"] = {"codigo_ibge": so_digitos(local.get("codigo_ibge")), "nome": local.get("nome")}
    fora_da_sede = bool(linha["local_prestacao"]["codigo_ibge"]) and \
        linha["local_prestacao"]["codigo_ibge"] != so_digitos(sede.get("codigo_ibge"))

    # Retenções: pedido manda; senão, a ficha do tomador; fora da sede, só decisão para aquele local.
    pedido_ret = pedido_nota.get("retencoes") or {}
    ret = {}
    for chave, valor_ret in ((cadastro or {}).get("retencoes") or {}).items():
        if chave != "iss" or not fora_da_sede:
            ret[chave] = valor_ret
            linha["fonte_dos_dados"][f"retencoes.{chave}"] = "ficha (tomador)"
    if fora_da_sede:
        decisao_local = ((cadastro or {}).get("iss_por_local") or {}).get(linha["local_prestacao"]["codigo_ibge"])
        if decisao_local is not None and decisao_local.get("iss_retido") is not None:
            ret["iss"] = bool(decisao_local["iss_retido"])
            linha["fonte_dos_dados"]["retencoes.iss"] = "ficha (decisão da contadora para este local)"
        else:
            if pedido_ret.get("iss") is not None:
                ret["iss"] = bool(pedido_ret["iss"])
                linha["fonte_dos_dados"]["retencoes.iss"] = "pedido"
            else:
                ret["iss"] = None
            _pergunta(linha, pedido_nota, "local_prestacao_fora_da_sede",
                      f"Serviço prestado em {linha['local_prestacao']['nome'] or linha['local_prestacao']['codigo_ibge']} "
                      f"e a sede é {sede.get('nome')}. Pode haver ISS retido no município do serviço (depende da "
                      "lei do município e do tipo de serviço). A contadora decide se há retenção e registra em "
                      "retencoes.iss no pedido.",
                      decisao_ok=ret["iss"] is not None)
    else:
        if ret.get("iss") is None and pedido_ret.get("iss") is None:
            _pergunta(linha, pedido_nota, "retencao_iss_nao_definida",
                      "Nem a ficha nem o pedido dizem se o tomador retém ISS. A contadora decide e registra "
                      "em retencoes.iss no pedido ou na ficha.")
    for chave, valor_ret in pedido_ret.items():
        if valor_ret is not None:
            ret[chave] = bool(valor_ret)
            linha["fonte_dos_dados"][f"retencoes.{chave}"] = "pedido"
    linha["retencoes"] = ret

    # Comparação com o histórico
    if historico:
        anterior = ultima_do_tomador(historico, doc, linha["local_prestacao"]["codigo_ibge"]) if doc else None
        if anterior is not None:
            mudou = {k for k in set(ret) | set(anterior["retencoes"])
                     if ret.get(k) is not None and anterior["retencoes"].get(k) is not None
                     and bool(ret[k]) != bool(anterior["retencoes"][k])}
            if mudou:
                _pergunta(linha, pedido_nota, "retencao_mudou",
                          f"A retenção mudou para este tomador: em {anterior['competencia']} "
                          f"{texto_retencoes(anterior['retencoes'])}; agora {texto_retencoes(ret)}. "
                          "Confirmar com a contadora.")
        media_cliente = media(historico)
        multiplo = Decimal(str((ficha.get("conferencia") or {}).get("multiplo_da_media_para_perguntar") or "3"))
        if valor is not None and media_cliente and valor > media_cliente * multiplo:
            vezes = (valor / media_cliente).quantize(Decimal("0.1"))
            _pergunta(linha, pedido_nota, "valor_fora_do_padrao",
                      f"Valor R$ {valor} é {vezes} vezes a média das notas anteriores do cliente "
                      f"(R$ {media_cliente}). Confirmar o valor com o cliente antes do ok.")
    elif "sem_historico" not in avisos_lote:
        avisos_lote.append("sem_historico")


def montar(ficha: dict, pedido: dict, historico: list | None = None, gerado_em: str | None = None,
           anexo_viii: dict | None = None) -> dict:
    historico = historico or []
    competencia = pedido.get("competencia")
    if not competencia or len(competencia) != 7 or competencia[4] != "-":
        raise ErroLote("pedido sem competência no formato AAAA-MM")
    if pedido.get("cliente") and ficha.get("cliente") and pedido["cliente"] != ficha["cliente"]:
        raise ErroLote(f"pedido é de '{pedido['cliente']}' e a ficha é de '{ficha['cliente']}'")

    lote = {
        "versao_lote": 1,
        "pop": POP,
        "gerado_por": "scripts/montar_lote.py",
        "gerado_em": agora(gerado_em),
        "cliente": ficha.get("cliente"),
        "cnpj_prestador": so_digitos(ficha.get("cnpj")),
        "regime": ficha.get("regime"),
        "portal": ficha.get("portal"),
        "municipio_sede": ficha.get("municipio_sede"),
        "competencia": competencia,
        "ambiente_esperado": pedido.get("ambiente_esperado"),
        "pedido_recebido_de": pedido.get("recebido_de"),
        "media_historica": None,
        "notas_no_historico": len(historico),
        "anexo_viii_conferido": bool(anexo_viii),
        "gate": "a contadora aprova antes de qualquer emissão e emite ela mesma pelo roteiro; cancelar ou substituir: uma nota por vez",
        "avisos": [],
        "resumo": {},
        "linhas": [],
        "aprovacoes": [],
    }
    m = media(historico)
    lote["media_historica"] = None if m is None else str(m)
    avisos_lote: list = []

    bloqueio_cliente = []
    if ficha.get("regime") == "mei":
        bloqueio_cliente.append("cliente MEI: usar a receita do MEI (POP FIS-59, portais/emissor-nacional-mei.md)")
    if ficha.get("portal") not in (None, "emissor_nacional"):
        bloqueio_cliente.append(f"portal da ficha é '{ficha.get('portal')}', não o Emissor Nacional")
    if not ficha.get("cnpj"):
        bloqueio_cliente.append("falta CNPJ do prestador na ficha")

    ids_vistos = set()
    for i, pedido_nota in enumerate(pedido.get("notas") or [], start=1):
        ident = str(pedido_nota.get("id") or f"N{i}")
        if ident in ids_vistos:
            raise ErroLote(f"id repetido no pedido: {ident}")
        ids_vistos.add(ident)
        acao = pedido_nota.get("acao", "emitir")
        linha = {
            "id": ident,
            "acao": acao,
            "estado": None,
            "motivos_fora": list(bloqueio_cliente),
            "perguntas": [],
            "avisos": [],
            "fonte_dos_dados": {},
            "aprovacao": None,
            "execucao": None,
        }
        if acao not in ACOES:
            linha["motivos_fora"].append(f"ação desconhecida: {acao}")
        if acao in ("cancelar", "substituir"):
            linha["nota_original"] = {
                "numero": pedido_nota.get("numero_nfse"),
                "chave": so_digitos(pedido_nota.get("chave")),
                "competencia": pedido_nota.get("competencia_nota"),
                "motivo": pedido_nota.get("motivo"),
            }
            if not pedido_nota.get("numero_nfse"):
                linha["motivos_fora"].append(f"falta o número da nota a {acao}")
            if not pedido_nota.get("competencia_nota"):
                linha["motivos_fora"].append(f"falta a competência da nota a {acao}")
            elif pedido_nota["competencia_nota"] != competencia:
                _pergunta(linha, pedido_nota, "fora_da_competencia",
                          f"A NFS-e nº {pedido_nota.get('numero_nfse')} é da competência "
                          f"{pedido_nota['competencia_nota']}. {acao.capitalize()} fora do mês da emissão muda a "
                          f"apuração de {pedido_nota['competencia_nota']}: avisar o escritório e confirmar.")
            linha["avisos"].append(f"{acao}: ok individual da contadora, uma nota por vez")
        if acao in ("emitir", "substituir"):
            _montar_emissao(linha, pedido_nota, ficha, lote, historico, avisos_lote)
            _conferir_anexo_viii(linha, pedido_nota, anexo_viii)
        if linha["motivos_fora"]:
            linha["estado"] = "fora"
        elif any(not p["respondida"] for p in linha["perguntas"]):
            linha["estado"] = "pergunta"
        else:
            linha["estado"] = "pronta"
        lote["linhas"].append(linha)

    if "sem_historico" in avisos_lote:
        lote["avisos"].append("sem histórico do cliente: valores e retenções não foram comparados com meses anteriores")
    lote["resumo"] = {e: sum(1 for l in lote["linhas"] if l["estado"] == e) for e in ESTADOS}
    return lote


# ---------------------------------------------------------------- gate e execução

def _linha(lote, ident):
    for linha in lote["linhas"]:
        if linha["id"] == ident:
            return linha
    raise ErroLote(f"linha {ident} não existe no lote")


def a_emitir(lote) -> list:
    return [l["id"] for l in lote["linhas"]
            if l["estado"] == "pronta" and l.get("aprovacao") and not l.get("execucao")]


def aprovar(lote: dict, ids: list, por: str, texto: str, em: str | None = None) -> dict:
    if not por or not texto:
        raise ErroLote("aprovação precisa de quem aprovou (--por) e do texto dela (--texto)")
    if not ids:
        raise ErroLote("nenhuma linha indicada")
    linhas = [_linha(lote, i) for i in ids]
    problemas = [f"{l['id']} está '{l['estado']}'" for l in linhas if l["estado"] != "pronta"]
    if problemas:
        raise ErroLote("só linha pronta recebe ok: " + "; ".join(problemas))
    individuais = [l["id"] for l in linhas if l["acao"] in ("cancelar", "substituir")]
    if individuais and len(ids) > 1:
        raise ErroLote(f"cancelar ou substituir: aprovar uma nota por vez ({', '.join(individuais)})")
    momento = agora(em)
    registro = {"ids": list(ids), "por": por, "texto": texto, "em": momento}
    for linha in linhas:
        linha["aprovacao"] = {"por": por, "texto": texto, "em": momento}
    lote.setdefault("aprovacoes", []).append(registro)
    return {
        "aprovadas": list(ids),
        "a_emitir": a_emitir(lote),
        "prontas_sem_ok": [l["id"] for l in lote["linhas"] if l["estado"] == "pronta" and not l.get("aprovacao")],
        "nao_prontas": [l["id"] for l in lote["linhas"] if l["estado"] != "pronta"],
    }


def registrar(lote: dict, ident: str, situacao: str, numero=None, chave=None, xml=None,
              motivo=None, em: str | None = None) -> dict:
    if situacao not in SITUACOES:
        raise ErroLote(f"situação deve ser uma de {', '.join(SITUACOES)}")
    linha = _linha(lote, ident)
    if situacao in ("emitida", "cancelada"):
        if not linha.get("aprovacao") or linha["estado"] != "pronta":
            raise ErroLote(f"{ident} não tem o ok da contadora: não registre como {situacao}; pare e chame a contadora")
        if situacao == "emitida" and linha["acao"] == "cancelar":
            raise ErroLote(f"{ident} é cancelamento: registre como 'cancelada'")
        if situacao == "cancelada" and linha["acao"] == "emitir":
            raise ErroLote(f"{ident} é emissão: registre como 'emitida'")
    lido = None
    if xml and situacao == "emitida":
        try:
            lido = ler_xml(Path(xml))
        except ErroLeitura as erro:
            raise ErroLote(f"não deu para ler o XML {Path(xml).name}: {erro}")
        if numero and lido.get("numero") and str(numero) != str(lido["numero"]):
            raise ErroLote(f"--numero {numero} diferente do número no XML ({lido['numero']}): confira o arquivo")
        if chave and lido.get("chave") and so_digitos(chave) != so_digitos(lido["chave"]):
            raise ErroLote("--chave diferente da chave no XML: confira o arquivo")
        numero = numero or lido.get("numero")
        chave = chave or lido.get("chave")
    if situacao == "emitida" and not numero:
        raise ErroLote("nota emitida precisa do número (--xml da nota baixada ou --numero)")
    if situacao == "parada" and not motivo:
        raise ErroLote("parada precisa do motivo (--motivo)")
    execucao = {"situacao": situacao, "em": agora(em)}
    if lido is not None:
        execucao["numero_e_chave_de"] = "xml"
    if numero:
        execucao["numero"] = str(numero)
    if chave:
        execucao["chave"] = so_digitos(chave)
    if xml:
        execucao["xml"] = Path(xml).name
        execucao["xml_sha256"] = sha256(xml)
    if motivo:
        execucao["motivo"] = motivo
    linha["execucao"] = execucao
    return {"id": ident, "execucao": execucao}


def conferir_tela(lote: dict, ident: str, tela: dict) -> dict:
    """Compara o resumo da tela (antes do botão Emitir) com a linha aprovada.

    A IA lê o resumo na tela do emissor e grava em tela.json (mesmos campos
    do ler_nfse_nacional). No modo manual, a contadora manda o resumo.
    """
    linha = _linha(lote, ident)
    divergencias, nao_conferidos = comparar_com_linha(tela, linha, lote)
    if not linha.get("aprovacao"):
        divergencias.insert(0, {"campo": "aprovacao", "lote": None, "xml": None,
                                "motivo": "linha sem o ok da contadora"})
    for campo in CAMPOS_ESSENCIAIS_TELA:
        if campo in nao_conferidos:
            divergencias.append({"campo": campo, "lote": None, "xml": None, "motivo": "campo não lido na tela"})
    situacao = "DIVERGE" if divergencias else "OK"
    return {
        "id": ident,
        "situacao": situacao,
        "divergencias": divergencias,
        "nao_conferidos": [c for c in nao_conferidos if c not in CAMPOS_ESSENCIAIS_TELA],
        "instrucao": ("pode clicar em Emitir NFS-e" if situacao == "OK" else
                      "não clique em Emitir: registre esta nota como parada com o campo que diverge, "
                      "avise a contadora e siga para a próxima"),
    }


# ---------------------------------------------------------------- roteiro campo a campo

EMISSOR_URL = "https://www.nfse.gov.br/EmissorNacional"
OPCAO_REGIME = {"simples_me_epp": "optante ME/EPP", "mei": "MEI", "lucro_presumido": "não optante",
                "lucro_real": "não optante"}


def _fmt_doc(doc):
    d = so_digitos(doc) or ""
    if len(d) == 14 and d.isdigit():
        return f"{d[:2]}.{d[2:5]}.{d[5:8]}/{d[8:12]}-{d[12:]}"
    if len(d) == 11 and d.isdigit():
        return f"{d[:3]}.{d[3:6]}.{d[6:9]}-{d[9:]}"
    return d or "-"


def _fmt_ctn(codigo):
    d = so_digitos(codigo) or ""
    return f"{d[:2]}.{d[2:4]}.{d[4:]}" if len(d) == 6 else (d or "-")


def _fmt_nbs(nbs):
    d = so_digitos(nbs) or ""
    return f"{d[0]}.{d[1:5]}.{d[5:7]}.{d[7:]}" if len(d) == 9 else (d or "-")


def _brl(valor):
    v = dinheiro(valor)
    if v is None:
        return "-"
    inteiro, _, cent = f"{v:.2f}".partition(".")
    grupos = []
    while len(inteiro) > 3:
        grupos.insert(0, inteiro[-3:])
        inteiro = inteiro[:-3]
    grupos.insert(0, inteiro)
    return "R$ " + ".".join(grupos) + "," + cent


def _sim_nao(valor):
    return "-" if valor is None else ("Sim" if valor else "Não")


def _passos_emissao(linha, lote):
    tom = linha.get("tomador") or {}
    local = linha.get("local_prestacao") or {}
    ret = linha.get("retencoes") or {}
    comp = lote["competencia"]
    if linha.get("data_competencia"):
        data = linha["data_competencia"][8:10] + "/" + linha["data_competencia"][5:7] + "/" + linha["data_competencia"][:4]
        fonte_data = "lote (data aprovada)"
    else:
        data = f"uma data de {mes_ano(comp)} (se o mês já virou, não deixe a data de hoje)"
        fonte_data = "lote (competência)"
    if tom.get("documento"):
        tomador = f"{tom.get('tipo') or 'documento'} {_fmt_doc(tom['documento'])}, {tom.get('nome') or 'sem nome'}"
    else:
        tomador = "Tomador não informado (aprovado pela contadora)"
    outras = {k: v for k, v in ret.items() if k != "iss" and v}
    passos = [
        ("Acesso Rápido → **Nova NFS-e**", "primeiro ícone", "receita"),
        ("**Data de Competência**", data, fonte_data),
        ("**Emitente da NFS-e**", f"só conferir: Prestador, CNPJ {_fmt_doc(lote.get('cnpj_prestador'))}, "
                                  f"{OPCAO_REGIME.get(lote.get('regime'), lote.get('regime') or '-')}", "ficha"),
    ]
    if lote.get("regime") == "simples_me_epp":
        passos.append(("**Regime de Apuração dos Tributos no Simples Nacional**",
                       "1ª opção (federais e municipal pelo Simples), como na receita do POP", "receita"))
    passos += [
        ("**Tomador do serviço**", tomador, "ficha (tomador)" if tom.get("na_ficha") else "pedido"),
        ("**Intermediário do serviço**", "Intermediário não informado", "receita"),
        ("**Local da prestação do serviço**", f"Brasil, {local.get('nome') or '-'} (IBGE {local.get('codigo_ibge') or '-'})",
         "pedido" if "local da prestação não veio no pedido: usado o da sede (ficha)" not in linha.get("avisos", [])
         else "ficha (sede)"),
        ("**Código de Tributação Nacional**", _fmt_ctn(linha.get("codigo_tributacao_nacional")), "ficha"),
        ("**NBS** (se o portal pedir)", _fmt_nbs(linha.get("nbs")), "ficha"),
        ("Exportação, imunidade ou não incidência do ISSQN?", "Não (se for o caso, a nota não está neste roteiro)",
         "POP (pare se)"),
        ("**Descrição do Serviço**", linha.get("descricao") or "-", linha["fonte_dos_dados"].get("descricao", "-")),
        ("**Valor do serviço prestado**", _brl(linha.get("valor_servico")), "pedido"),
        ("Descontos", f"incondicionado {_brl(linha.get('desconto_incondicionado'))}", "pedido"),
        ("**Tributação municipal** → retenção do ISSQN pelo tomador", _sim_nao(ret.get("iss")),
         linha["fonte_dos_dados"].get("retencoes.iss", "-")),
    ]
    if outras:
        passos.append(("Retenções federais", ", ".join(sorted(outras)) + " (conforme decisão registrada)",
                       ", ".join(sorted({linha['fonte_dos_dados'].get(f'retencoes.{k}', '-') for k in outras}))))
    if lote.get("regime") == "simples_me_epp":
        passos.append(("**Valor aproximado dos tributos** → **Alíquota no Simples Nacional**",
                       f"{str(linha.get('aliquota_iss_simples') or '-').replace('.', ',')}%",
                       linha["fonte_dos_dados"].get("aliquota_iss_simples", "ficha")))
    passos += [
        ("Resumo da nota", "comparar com as linhas acima: valor, tomador, código, local, retenção e data. "
                           "Diferente: **não emitir** e avisar", "gate"),
        ("**Emitir NFS-e**", "só se o resumo bater", "gate"),
        ("Listagem → nota → **Download XML** e **Download DANFS-e**", "salvar na pasta do pacote e conferir com o lote",
         "evidência"),
    ]
    return passos


def roteiro(lote: dict, ids: list | None = None) -> dict:
    """Roteiro de preenchimento, campo a campo, das linhas com ok.

    É o quadro que a IA segue no navegador e o modo manual de reserva da contadora.
    """
    candidatas = [l for l in lote["linhas"] if l["estado"] == "pronta" and l.get("aprovacao") and not l.get("execucao")]
    if ids:
        pedidas = [_linha(lote, i) for i in ids]
        sem_ok = [l["id"] for l in pedidas if l not in candidatas]
        if sem_ok:
            raise ErroLote("roteiro só sai para linha pronta, com ok da contadora e ainda não executada: "
                           + ", ".join(sem_ok))
        candidatas = pedidas
    if not candidatas:
        raise ErroLote("nenhuma linha com ok da contadora esperando emissão")

    amb = lote.get("ambiente_esperado")
    cab = [
        f"# Roteiro de emissão: {lote.get('cliente')}, {mes_ano(lote['competencia'])}",
        "",
        f"Gerado por `scripts/montar_lote.py roteiro` a partir do lote de {lote.get('gerado_em')}. "
        f"Notas: {', '.join(l['id'] for l in candidatas)}.",
        "",
        f"Emissor Nacional: {EMISSOR_URL}, no computador da contadora, com o login dela. A IA segue este "
        "quadro no navegador depois do ok; no modo manual de reserva, a contadora segue o mesmo quadro.",
        "",
    ]
    if amb:
        cab += [f"Ambiente esperado: **{'produção restrita (homologação)' if amb == 'homologacao' else 'produção'}**. "
                "Em outro ambiente, não emitir.", ""]
    cab += ["Captcha, login, certificado, erro de validação, aviso do portal ou tela diferente deste roteiro: "
            "pare e chame a contadora. Depois de emitir, o XML de cada nota vai para a conferência XML x lote.", ""]
    corpo = []
    for linha in candidatas:
        ok = linha["aprovacao"]
        nome = (linha.get("tomador") or {}).get("nome")
        corpo += [f"## {linha['id']}: {linha['acao']}" + (f", {nome}" if nome else ""), "",
                  f"Ok de {ok['por']} em {ok['em']}: \"{ok['texto']}\".", ""]
        if linha["acao"] == "cancelar":
            orig = linha.get("nota_original") or {}
            corpo += [
                "| Passo | Tela / campo | O que fazer | De onde vem |",
                "|---|---|---|---|",
                f"| 1 | Listagem de notas emitidas | abrir a NFS-e nº {orig.get('numero') or '-'} "
                f"(competência {orig.get('competencia') or '-'}) | pedido |",
                "| 2 | **Cancelar NFS-e** | só esta nota | gate (uma por vez) |",
                f"| 3 | Motivo | {orig.get('motivo') or '-'} | pedido |",
                "| 4 | Confirmar | depois, baixar o XML do evento de cancelamento | evidência |",
                "",
            ]
            continue
        if linha["acao"] == "substituir":
            orig = linha.get("nota_original") or {}
            corpo += [f"Substitui a NFS-e nº {orig.get('numero') or '-'} (competência "
                      f"{orig.get('competencia') or '-'}; motivo: {orig.get('motivo') or '-'}). "
                      "Listagem → nota → **Substituir**; preencher a nova nota assim:", ""]
        corpo += ["| Passo | Tela / campo | Preencher com | De onde vem |", "|---|---|---|---|"]
        for n, (campo, valor, fonte) in enumerate(_passos_emissao(linha, lote), start=1):
            corpo.append(f"| {n} | {campo} | {str(valor).replace('|', '/')} | {fonte} |")
        corpo.append("")
    texto = "\n".join(cab + corpo).rstrip() + "\n"
    return {"ids": [l["id"] for l in candidatas], "texto": texto}


def relatorio(lote: dict) -> dict:
    linhas = lote["linhas"]
    emitidas = [l for l in linhas if (l.get("execucao") or {}).get("situacao") == "emitida"]
    canceladas = [l for l in linhas if (l.get("execucao") or {}).get("situacao") == "cancelada"]
    paradas = [l for l in linhas if (l.get("execucao") or {}).get("situacao") == "parada"]
    aguardando = [l for l in linhas if l["estado"] == "pronta" and not l.get("aprovacao")]
    aprovadas_pendentes = [l for l in linhas if l["estado"] == "pronta" and l.get("aprovacao") and not l.get("execucao")]
    perguntas = [l for l in linhas if l["estado"] == "pergunta"]
    fora = [l for l in linhas if l["estado"] == "fora"]

    def lista(itens, campo):
        return [{"id": l["id"], "motivo": campo(l)} for l in itens]

    partes = [f"{len(emitidas)} emitida(s)"]
    if canceladas:
        partes.append(f"{len(canceladas)} cancelada(s)")
    if paradas:
        partes.append(f"{len(paradas)} parada(s) (" + "; ".join(
            f"{l['id']}: {l['execucao']['motivo']}" for l in paradas) + ")")
    if aprovadas_pendentes:
        partes.append(f"{len(aprovadas_pendentes)} com ok ainda não emitida(s)")
    if aguardando:
        partes.append(f"{len(aguardando)} aguardando ok")
    if perguntas:
        partes.append(f"{len(perguntas)} com pergunta")
    if fora:
        partes.append(f"{len(fora)} fora (" + "; ".join(
            f"{l['id']}: {', '.join(l['motivos_fora'])}" for l in fora) + ")")
    return {
        "cliente": lote.get("cliente"),
        "competencia": lote.get("competencia"),
        "texto": f"{lote.get('cliente')} {mes_ano(lote['competencia'])}: " + ", ".join(partes) + ".",
        "emitidas": [{"id": l["id"], "numero": l["execucao"].get("numero")} for l in emitidas],
        "canceladas": [l["id"] for l in canceladas],
        "paradas": lista(paradas, lambda l: l["execucao"]["motivo"]),
        "aprovadas_nao_executadas": [l["id"] for l in aprovadas_pendentes],
        "aguardando_ok": [l["id"] for l in aguardando],
        "perguntas": [{"id": l["id"], "perguntas": [p["texto"] for p in l["perguntas"] if not p["respondida"]]}
                      for l in perguntas],
        "fora": lista(fora, lambda l: l["motivos_fora"]),
    }


# ---------------------------------------------------------------- CLI

def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="comando", required=True)

    p = sub.add_parser("montar")
    p.add_argument("--ficha", required=True)
    p.add_argument("--pedido", required=True)
    p.add_argument("--historico", nargs="*", default=[])
    p.add_argument("--anexo-viii", help="CSV do Anexo VIII da base (fiscal/tabelas/nfse-anexo-viii-v1.02.00.csv)")
    p.add_argument("--saida", required=True)
    p.add_argument("--agora", help="data e hora ISO da geração (testes)")
    p.add_argument("--forcar", action="store_true", help="sobrescrever lote que já tem ok da contadora")

    p = sub.add_parser("aprovar")
    p.add_argument("--lote", required=True)
    p.add_argument("--ids", required=True, help="ids separados por vírgula, como a contadora aprovou")
    p.add_argument("--por", required=True)
    p.add_argument("--texto", required=True, help="o que a contadora escreveu ao aprovar")
    p.add_argument("--em")

    p = sub.add_parser("roteiro")
    p.add_argument("--lote", required=True)
    p.add_argument("--ids", help="ids separados por vírgula (padrão: todas as linhas com ok ainda não emitidas)")
    p.add_argument("--saida", help="grava o roteiro em Markdown neste arquivo")

    p = sub.add_parser("conferir-tela")
    p.add_argument("--lote", required=True)
    p.add_argument("--id", required=True)
    p.add_argument("--tela", required=True, help="JSON com o resumo lido na tela, mesmos campos do ler_nfse_nacional")

    p = sub.add_parser("registrar")
    p.add_argument("--lote", required=True)
    p.add_argument("--id", required=True)
    p.add_argument("--situacao", required=True, choices=SITUACOES)
    p.add_argument("--numero")
    p.add_argument("--chave")
    p.add_argument("--xml")
    p.add_argument("--motivo")
    p.add_argument("--em")

    p = sub.add_parser("relatorio")
    p.add_argument("--lote", required=True)

    args = parser.parse_args(argv)
    try:
        if args.comando == "montar":
            saida = Path(args.saida)
            if saida.exists() and not args.forcar:
                antigo = ler_json(saida)
                if antigo.get("aprovacoes"):
                    raise ErroLote(f"{saida} já tem ok da contadora; use outro nome ou --forcar")
            historico, entradas_hist = carregar_historico(args.historico)
            anexo = carregar_anexo_viii(args.anexo_viii) if args.anexo_viii else None
            lote = montar(ler_json(args.ficha), ler_json(args.pedido), historico, args.agora, anexo)
            lote["entradas"] = [
                {"papel": "ficha", "arquivo": Path(args.ficha).name, "sha256": sha256(args.ficha)},
                {"papel": "pedido", "arquivo": Path(args.pedido).name, "sha256": sha256(args.pedido)},
            ] + entradas_hist
            if args.anexo_viii:
                lote["entradas"].append({"papel": "anexo_viii", "fonte": "fiscal:FIS-KB-025",
                                         "arquivo": Path(args.anexo_viii).name, "sha256": sha256(args.anexo_viii)})
            gravar_json(saida, lote)
            print(json.dumps({"lote": str(saida), "resumo": lote["resumo"], "avisos": lote["avisos"]},
                             ensure_ascii=False, indent=2))
            return 0
        lote = ler_json(args.lote)
        if args.comando == "aprovar":
            ids = [i.strip() for i in args.ids.split(",") if i.strip()]
            resultado = aprovar(lote, ids, args.por, args.texto, args.em)
            gravar_json(args.lote, lote)
        elif args.comando == "registrar":
            resultado = registrar(lote, args.id, args.situacao, args.numero, args.chave, args.xml,
                                  args.motivo, args.em)
            gravar_json(args.lote, lote)
        elif args.comando == "roteiro":
            ids = [i.strip() for i in (args.ids or "").split(",") if i.strip()]
            resultado = roteiro(lote, ids or None)
            if args.saida:
                Path(args.saida).write_text(resultado["texto"], encoding="utf-8")
                resultado = {"ids": resultado["ids"], "roteiro": str(args.saida)}
            else:
                sys.stdout.write(resultado["texto"])
                return 0
        elif args.comando == "conferir-tela":
            resultado = conferir_tela(lote, args.id, ler_json(args.tela))
            print(json.dumps(resultado, ensure_ascii=False, indent=2))
            return 0 if resultado["situacao"] == "OK" else 1
        else:
            resultado = relatorio(lote)
        print(json.dumps(resultado, ensure_ascii=False, indent=2))
        return 0
    except ErroLote as erro:
        sys.stderr.write(f"erro: {erro}\n")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
