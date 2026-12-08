#!/usr/bin/env python3
"""Pacote final do IRPF: resumo, aprovação da contadora e registro do recibo.

A transmissão é SEMPRE da contadora, no programa da Receita ou no Meu Imposto
de Renda (sistema da RFB, sem automação). Este script não transmite nada:
  resumo    monta o resumo final (resultado, pendências, hashes) para a contadora
  aprovar   guarda o ok dela sobre o resumo, com o hash da declaração conferida,
            da conferência e do resumo. Recusa se a conferência é de outra versão
            da declaração ou se ainda há achado que bloqueia sem resposta
  registrar lê os campos do recibo (JSON lido do recibo pela IA), confere CPF,
            ano e resultado (restituir ou pagar) com o que foi aprovado e grava o
            sha256 do recibo. Recusa se algo aprovado mudou depois do ok

Só biblioteca padrão. Valores em Decimal.

Uso:
  python3 pacote_irpf.py modelo --saida campos-recibo.json
  python3 pacote_irpf.py resumo --declaracao declaracao.json --conferencia conferencia.json --saida resumo.md
  python3 pacote_irpf.py aprovar --declaracao declaracao.json --conferencia conferencia.json
        --resumo resumo.md --por "Nome da contadora" --texto "pode transmitir" --saida aprovacao.json
  python3 pacote_irpf.py registrar --aprovacao aprovacao.json --recibo recibo.pdf
        --campos campos-recibo.json --saida registro.json

Sai com 0 (OK), 1 (recibo DIVERGE do aprovado) ou 2 (recusado ou erro de entrada).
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

RESULTADOS = ("restituir", "pagar", "zero")


class ErroPacote(Exception):
    pass


def sha256_arquivo(c: Path) -> str:
    try:
        return hashlib.sha256(Path(c).read_bytes()).hexdigest()
    except FileNotFoundError:
        raise ErroPacote(f"arquivo não encontrado: {c}")


def agora(em=None) -> str:
    return em or datetime.now().astimezone().isoformat(timespec="seconds")


def ler_json(c: Path, o_que: str) -> dict:
    try:
        d = json.loads(Path(c).read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ErroPacote(f"{o_que} não encontrado: {c}")
    except json.JSONDecodeError as e:
        raise ErroPacote(f"{o_que} não é JSON válido: {e}")
    if not isinstance(d, dict):
        raise ErroPacote(f"{o_que} precisa ser um objeto JSON")
    return d


def digitos(t) -> str:
    return re.sub(r"\D", "", str(t or ""))


def decimal(v):
    if v in (None, "") or isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return Decimal(str(v))
    t = str(v).strip().replace("R$", "").replace(" ", "")
    if "," in t:
        t = t.replace(".", "").replace(",", ".")
    try:
        return Decimal(t)
    except InvalidOperation:
        return None


def din(v: Decimal) -> str:
    return f"{v.quantize(Decimal('0.01')):.2f}"


def resultado_da_declaracao(decl: dict) -> dict:
    r = (decl.get("resumo") or {}).get("resultado") or {}
    tipo = str(r.get("tipo") or "").strip().lower()
    valor = decimal(r.get("valor"))
    if tipo not in RESULTADOS:
        raise ErroPacote("a declaração não traz resumo.resultado.tipo (restituir, pagar ou zero), lido do programa da Receita")
    if tipo != "zero" and valor is None:
        raise ErroPacote("a declaração não traz resumo.resultado.valor")
    return {"tipo": tipo, "valor": din(valor if valor is not None else Decimal("0"))}


def abertos_que_bloqueiam(conf: dict) -> list[str]:
    return [a["id"] for a in conf.get("achados", []) if a.get("gravidade") == "bloqueia" and "resolvido" not in a]


def modelo_campos() -> dict:
    return {
        "aviso": "Exemplo fictício. Preencha com o que está escrito no recibo de entrega da declaração.",
        "cpf": "000.000.000-00",
        "ano_calendario": 2025,
        "resultado": "restituir",
        "valor": "850.00",
        "numero_recibo": "00.00.00.00.00",
        "data_transmissao": "2026-04-10",
        "tipo": "original"
    }


def montar_resumo(decl: dict, conf: dict) -> str:
    res = resultado_da_declaracao(decl)
    cpf = digitos((decl.get("contribuinte") or {}).get("cpf"))
    mascara = f"***.***.***-{cpf[-2:]}"
    r = conf.get("resumo", {})
    linhas = [f"# Resumo final do IRPF (ano-calendário {decl.get('ano_calendario')})", "",
              f"CPF: {mascara}",
              f"Resultado lido do programa da Receita: **{res['tipo']}** R$ {res['valor']}",
              f"Conferência anti-malha: {conf.get('situacao')} ({r.get('bloqueia', 0)} bloqueia, {r.get('pergunta', 0)} pergunta, "
              f"{r.get('aviso', 0)} aviso, {r.get('resolvidos', 0)} resolvidos)", "",
              "## Achados em aberto"]
    abertos = [a for a in conf.get("achados", []) if "resolvido" not in a]
    linhas += [f"- [{a['gravidade']}] {a['id']} {a['onde']}: {a['o_que_fazer']}" for a in abertos] or ["- nenhum"]
    resolvidos = [a for a in conf.get("achados", []) if "resolvido" in a]
    if resolvidos:
        linhas += ["", "## Resolvidos pela contadora"]
        linhas += [f"- {a['id']} {a['onde']}: {a['resolvido']['decisao']} ({a['resolvido']['por']})" for a in resolvidos]
    linhas += ["", "## Hashes", f"- declaração conferida: {conf.get('declaracao_sha256')}",
               f"- informes: {conf.get('informes_sha256')}", "",
               "## O que a contadora faz agora",
               "1. Conferir este resumo com a declaração aberta no programa da Receita ou no Meu Imposto de Renda.",
               "2. Dizer 'ok, pode transmitir' (a IA guarda com `aprovar`).",
               "3. Transmitir ela mesma, logada. A IA não opera sistema da Receita.",
               "4. Salvar o recibo na pasta e chamar a IA para `registrar`.", ""]
    return "\n".join(linhas)


def aprovar(decl_path: Path, conf_path: Path, resumo_path: Path, por: str, texto: str, em=None) -> dict:
    if not por or not texto:
        raise ErroPacote("aprovação precisa de quem aprovou (--por) e do texto dela (--texto)")
    decl, conf = ler_json(decl_path, "declaração"), ler_json(conf_path, "conferência")
    sha_decl = sha256_arquivo(decl_path)
    if conf.get("declaracao_sha256") != sha_decl:
        raise ErroPacote("a declaração mudou depois da conferência anti-malha: confira de novo (conferir_informes.py conferir)")
    abertos = abertos_que_bloqueiam(conf)
    if abertos:
        raise ErroPacote("conferência com achado que bloqueia sem resposta: " + ", ".join(abertos))
    res = resultado_da_declaracao(decl)
    cpf = digitos((decl.get("contribuinte") or {}).get("cpf"))
    if not cpf:
        raise ErroPacote("a declaração não tem o CPF do contribuinte")
    return {
        "versao": 1, "por": por, "texto": texto, "em": agora(em),
        "arquivos": {n: {"caminho": str(Path(p).resolve()), "sha256": sha256_arquivo(p)}
                     for n, p in (("declaracao", decl_path), ("conferencia", conf_path), ("resumo", resumo_path))},
        "esperado": {"cpf": cpf, "ano_calendario": decl.get("ano_calendario"), "resultado": res["tipo"], "valor": res["valor"]},
        "transmissao": "da contadora, no programa da Receita ou no Meu Imposto de Renda; a IA não transmite",
    }


def registrar(aprov: dict, recibo: Path, campos: dict, em=None) -> dict:
    if not aprov.get("por") or not aprov.get("arquivos"):
        raise ErroPacote("aprovação inválida: rode `aprovar` primeiro")
    for nome, arq in aprov["arquivos"].items():
        if sha256_arquivo(Path(arq["caminho"])) != arq["sha256"]:
            raise ErroPacote(f"o arquivo '{nome}' mudou depois do ok da contadora: aprove de novo antes de registrar")
    esp = aprov["esperado"]
    sha_recibo = sha256_arquivo(recibo)
    if not campos.get("numero_recibo"):
        raise ErroPacote("campos do recibo sem numero_recibo")
    ano = campos.get("ano_calendario")
    if ano is None and campos.get("exercicio") is not None:
        ano = int(campos["exercicio"]) - 1
    resultado = str(campos.get("resultado") or "").strip().lower()
    valor_recibo, valor_esp = decimal(campos.get("valor")), decimal(esp["valor"])
    conferencias = {
        "cpf": {"esperado": esp["cpf"], "recibo": digitos(campos.get("cpf")), "ok": digitos(campos.get("cpf")) == esp["cpf"]},
        "ano_calendario": {"esperado": esp["ano_calendario"], "recibo": ano, "ok": ano is not None and int(ano) == int(esp["ano_calendario"])},
        "resultado": {"esperado": esp["resultado"], "recibo": resultado, "ok": resultado == esp["resultado"]},
    }
    if esp["resultado"] != "zero" or valor_recibo is not None:
        conferencias["valor"] = {"esperado": din(valor_esp), "recibo": None if valor_recibo is None else din(valor_recibo),
                                 "ok": valor_recibo is not None and valor_recibo == valor_esp}
    divergencias = [k for k, v in conferencias.items() if not v["ok"]]
    return {"versao": 1, "registrado_em": agora(em), "situacao": "DIVERGE" if divergencias else "OK",
            "divergencias": divergencias, "conferencias": conferencias,
            "recibo": {"arquivo": recibo.name, "sha256": sha_recibo, "numero_recibo": campos.get("numero_recibo"),
                       "data_transmissao": campos.get("data_transmissao"), "tipo": campos.get("tipo")},
            "aprovado_por": aprov["por"], "aprovado_em": aprov["em"],
            "proximo_passo": ("Registrar status 'transmitida' na Planilha de Controle de Entregas e iniciar o pós-envio."
                              if not divergencias else
                              "Recibo diverge do aprovado: pare, mostre à contadora e não marque como transmitida.")}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Pacote final do IRPF")
    sub = ap.add_subparsers(dest="comando", required=True)
    m = sub.add_parser("modelo")
    m.add_argument("--saida", required=True, type=Path)
    r = sub.add_parser("resumo")
    r.add_argument("--declaracao", required=True, type=Path)
    r.add_argument("--conferencia", required=True, type=Path)
    r.add_argument("--saida", required=True, type=Path)
    a = sub.add_parser("aprovar")
    a.add_argument("--declaracao", required=True, type=Path)
    a.add_argument("--conferencia", required=True, type=Path)
    a.add_argument("--resumo", required=True, type=Path)
    a.add_argument("--por", required=True)
    a.add_argument("--texto", required=True)
    a.add_argument("--saida", required=True, type=Path)
    g = sub.add_parser("registrar")
    g.add_argument("--aprovacao", required=True, type=Path)
    g.add_argument("--recibo", required=True, type=Path)
    g.add_argument("--campos", required=True, type=Path)
    g.add_argument("--saida", required=True, type=Path)
    x = ap.parse_args(argv)
    try:
        if x.comando == "modelo":
            x.saida.write_text(json.dumps(modelo_campos(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print("modelo gravado")
            return 0
        if x.comando == "resumo":
            x.saida.write_text(montar_resumo(ler_json(x.declaracao, "declaração"), ler_json(x.conferencia, "conferência")), encoding="utf-8")
            print(f"resumo gravado em {x.saida}")
            return 0
        if x.comando == "aprovar":
            ap_ = aprovar(x.declaracao, x.conferencia, x.resumo, x.por, x.texto)
            x.saida.write_text(json.dumps(ap_, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f"aprovado por {x.por}; hash da declaração {ap_['arquivos']['declaracao']['sha256'][:12]}")
            return 0
        reg = registrar(ler_json(x.aprovacao, "aprovação"), x.recibo, ler_json(x.campos, "campos do recibo"))
    except ErroPacote as e:
        print(f"recusado: {e}", file=sys.stderr)
        return 2
    x.saida.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{reg['situacao']}" + (": " + ", ".join(reg["divergencias"]) if reg["divergencias"] else ""))
    return 0 if reg["situacao"] == "OK" else 1


if __name__ == "__main__":
    raise SystemExit(main())
