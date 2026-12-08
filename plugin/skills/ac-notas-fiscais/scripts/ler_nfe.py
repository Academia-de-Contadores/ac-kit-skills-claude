#!/usr/bin/env python3
"""Lê XML de NF-e (modelo 55) e NFC-e (modelo 65) e confere o lote baixado de uma competência.

Uso:
  ler_nfe.py conferir <pasta|arquivo.zip|arquivo.xml> --cnpj 22.333.444/0001-00 --competencia 2026-11
             [--modelo 65] [--saida conferencia.json]

Serve para o POP FIS-58 (XML exportado do Bling) e para conferir a NFA-e do
FIS-60 (a nota avulsa sai como NF-e modelo 55). Lê por nome de tag do leiaute
da NF-e (MOC e esquemas XSD do Portal Nacional da NF-e, fiscal:FIS-KB-057 e
fiscal:FIS-KB-058), no namespace http://www.portalfiscal.inf.br/nfe:

  nfeProc/NFe/infNFe: ide (mod, serie, nNF, dhEmi), emit (CNPJ ou CPF),
                      dest (CNPJ, CPF ou idEstrangeiro), total/ICMSTot/vNF
  nfeProc/protNFe/infProt: chNFe, cStat (100 ou 150 = autorizada), nProt
  procEventoNFe: tpEvento 110111 (cancelamento) com retorno cStat 135 ou 155
  procInutNFe: faixa inutilizada (nNFIni a nNFFin), que não conta como buraco

Confere: emitente é o cliente, data de emissão dentro da competência, nota
sem protocolo de autorização, chave repetida, buraco na numeração por modelo e
série (descontando a faixa inutilizada) e total das autorizadas sem as
canceladas. Não valida assinatura nem consulta a SEFAZ: a prova de que a nota
existe é a consulta da chave no portal. Só biblioteca padrão.

Saída: 0 tudo confere, 1 há pendência, 2 nada pôde ser lido.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

NS = "{http://www.portalfiscal.inf.br/nfe}"
AUTORIZADA = {"100", "150"}
EVENTO_CANCELAMENTO = "110111"
EVENTO_REGISTRADO = {"135", "136", "155"}
FONTES = ["fiscal:FIS-KB-057", "fiscal:FIS-KB-058"]


class ErroNFe(Exception):
    pass


def so_digitos(texto) -> str:
    return re.sub(r"\D", "", str(texto or ""))


def _t(no, caminho):
    if no is None:
        return None
    achado = no.find("/".join(NS + p for p in caminho.split("/")))
    return achado.text.strip() if achado is not None and achado.text else None


def _decimal(texto):
    try:
        return Decimal(str(texto)).quantize(Decimal("0.01"))
    except (InvalidOperation, TypeError):
        return None


def _arquivos(origem: Path):
    """Gera (nome, bytes) de uma pasta, um .zip ou um .xml."""
    origem = Path(origem)
    if origem.is_dir():
        for arq in sorted(origem.rglob("*")):
            if arq.suffix.lower() == ".xml":
                yield arq.name, arq.read_bytes()
            elif arq.suffix.lower() == ".zip":
                yield from _arquivos(arq)
    elif origem.suffix.lower() == ".zip":
        with zipfile.ZipFile(origem) as z:
            for nome in sorted(z.namelist()):
                if nome.lower().endswith(".xml") and not nome.startswith("__MACOSX"):
                    yield Path(nome).name, z.read(nome)
    elif origem.is_file():
        yield origem.name, origem.read_bytes()
    else:
        raise ErroNFe(f"não encontrado: {origem}")


def ler_documento(nome: str, conteudo: bytes) -> dict:
    try:
        raiz = ET.fromstring(conteudo)
    except ET.ParseError as erro:
        return {"arquivo": nome, "tipo": "erro", "erro": f"XML ilegível: {erro}"}
    tag = raiz.tag.replace(NS, "")
    if tag in ("nfeProc", "NFe"):
        nfe = raiz if tag == "NFe" else raiz.find(NS + "NFe")
        inf = nfe.find(NS + "infNFe") if nfe is not None else None
        if inf is None:
            return {"arquivo": nome, "tipo": "erro", "erro": "sem infNFe"}
        ide, emit, dest = inf.find(NS + "ide"), inf.find(NS + "emit"), inf.find(NS + "dest")
        prot = raiz.find(f"{NS}protNFe/{NS}infProt")
        chave = so_digitos(_t(prot, "chNFe") or (inf.get("Id") or ""))
        cstat = _t(prot, "cStat")
        return {
            "arquivo": nome,
            "tipo": "nfe",
            "chave": chave or None,
            "modelo": _t(ide, "mod"),
            "serie": _t(ide, "serie"),
            "numero": _t(ide, "nNF"),
            "data_emissao": (_t(ide, "dhEmi") or _t(ide, "dEmi") or "")[:10] or None,
            "emitente": so_digitos(_t(emit, "CNPJ") or _t(emit, "CPF")) or None,
            "destinatario": so_digitos(_t(dest, "CNPJ") or _t(dest, "CPF")) or _t(dest, "idEstrangeiro"),
            "valor": None if _decimal(_t(inf, "total/ICMSTot/vNF")) is None else str(_decimal(_t(inf, "total/ICMSTot/vNF"))),
            "cstat": cstat,
            "protocolo": _t(prot, "nProt"),
        }
    if tag == "procEventoNFe":
        inf = raiz.find(f"{NS}evento/{NS}infEvento")
        ret = raiz.find(f"{NS}retEvento/{NS}infEvento")
        return {"arquivo": nome, "tipo": "evento", "chave": so_digitos(_t(inf, "chNFe")),
                "tp_evento": _t(inf, "tpEvento"), "cstat": _t(ret, "cStat")}
    if tag == "procInutNFe":
        inf = raiz.find(f"{NS}inutNFe/{NS}infInut")
        ret = raiz.find(f"{NS}retInutNFe/{NS}infInut")
        return {"arquivo": nome, "tipo": "inutilizacao", "modelo": _t(inf, "mod"), "serie": _t(inf, "serie"),
                "de": _t(inf, "nNFIni"), "ate": _t(inf, "nNFFin"), "cstat": _t(ret, "cStat"),
                "emitente": so_digitos(_t(inf, "CNPJ"))}
    return {"arquivo": nome, "tipo": "erro", "erro": f"raiz '{tag}' não é NF-e, evento nem inutilização"}


def conferir(origem, cnpj: str, competencia: str, modelo: str | None = None) -> dict:
    if not re.match(r"^\d{4}-(0[1-9]|1[0-2])$", competencia or ""):
        raise ErroNFe("competência precisa ser AAAA-MM")
    cnpj = so_digitos(cnpj)
    docs = [ler_documento(n, c) for n, c in _arquivos(origem)]
    notas = [d for d in docs if d["tipo"] == "nfe" and (modelo is None or d.get("modelo") == modelo)]
    eventos = [d for d in docs if d["tipo"] == "evento"]
    inutil = [d for d in docs if d["tipo"] == "inutilizacao"]
    erros = [d for d in docs if d["tipo"] == "erro"]
    canceladas = {e["chave"] for e in eventos if e.get("tp_evento") == EVENTO_CANCELAMENTO
                  and e.get("cstat") in EVENTO_REGISTRADO}
    pendencias: list[str] = []
    vistos: dict[str, str] = {}
    for n in notas:
        motivos = []
        if n["emitente"] != cnpj:
            motivos.append(f"emitente {n['emitente']} não é o cliente {cnpj}")
        if not (n.get("data_emissao") or "").startswith(competencia):
            motivos.append(f"emitida em {n.get('data_emissao')}, fora de {competencia}")
        if n["chave"] in vistos:
            motivos.append(f"chave repetida (também em {vistos[n['chave']]})")
        elif n["chave"]:
            vistos[n["chave"]] = n["arquivo"]
        if n["chave"] in canceladas:
            n["situacao"] = "cancelada"
        elif n.get("cstat") in AUTORIZADA:
            n["situacao"] = "autorizada"
        elif n.get("cstat") is None:
            n["situacao"] = "sem_protocolo"
            motivos.append("XML sem protocolo de autorização (nota não transmitida ou XML incompleto)")
        else:
            n["situacao"] = "nao_autorizada"
            motivos.append(f"cStat {n['cstat']}: não é autorização")
        n["motivos"] = motivos
        pendencias += [f"{n['arquivo']}: {m}" for m in motivos]
    orfaos = sorted(canceladas - set(vistos))
    for chave in orfaos:
        pendencias.append(f"evento de cancelamento sem o XML da nota (chave {chave})")
    series: dict[tuple, list[int]] = defaultdict(list)
    for n in notas:
        if n["emitente"] == cnpj and str(n.get("numero") or "").isdigit():
            series[(n.get("modelo"), n.get("serie"))].append(int(n["numero"]))
    faixas = defaultdict(set)
    for i in inutil:
        if str(i.get("de") or "").isdigit() and str(i.get("ate") or "").isdigit():
            faixas[(i.get("modelo"), i.get("serie"))] |= set(range(int(i["de"]), int(i["ate"]) + 1))
    resumo_series = []
    for (mod, serie), numeros in sorted(series.items(), key=lambda kv: (str(kv[0][0]), str(kv[0][1]))):
        faltam = sorted(set(range(min(numeros), max(numeros) + 1)) - set(numeros) - faixas[(mod, serie)])
        resumo_series.append({"modelo": mod, "serie": serie, "primeira": min(numeros), "ultima": max(numeros),
                              "quantidade": len(numeros), "buracos": faltam})
        if faltam:
            pendencias.append(f"modelo {mod} série {serie}: faltam os números {', '.join(map(str, faltam[:20]))}"
                              + (" ..." if len(faltam) > 20 else "") + " (não vieram no XML nem como inutilização)")
    autorizadas = [n for n in notas if n["situacao"] == "autorizada"]
    total = sum((Decimal(n["valor"]) for n in autorizadas if n.get("valor")), Decimal("0.00"))
    pendencias += [f"{e['arquivo']}: {e['erro']}" for e in erros]
    return {
        "competencia": competencia,
        "cnpj": cnpj,
        "fontes_do_leiaute": FONTES,
        "resumo": {
            "arquivos": len(docs),
            "notas": len(notas),
            "autorizadas": len(autorizadas),
            "canceladas": sum(1 for n in notas if n["situacao"] == "cancelada"),
            "outras": sum(1 for n in notas if n["situacao"] not in ("autorizada", "cancelada")),
            "eventos": len(eventos),
            "inutilizacoes": len(inutil),
            "erros_de_leitura": len(erros),
            "total_autorizadas": str(total),
        },
        "series": resumo_series,
        "notas": notas,
        "pendencias": pendencias,
        "confere": not pendencias,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("conferir")
    c.add_argument("origem", type=Path)
    c.add_argument("--cnpj", required=True)
    c.add_argument("--competencia", required=True)
    c.add_argument("--modelo", choices=["55", "65"])
    c.add_argument("--saida", type=Path)
    args = ap.parse_args(argv)
    try:
        res = conferir(args.origem, args.cnpj, args.competencia, args.modelo)
    except (ErroNFe, OSError, zipfile.BadZipFile) as erro:
        print(f"erro: {erro}", file=sys.stderr)
        return 2
    texto = json.dumps(res, ensure_ascii=False, indent=2) + "\n"
    if args.saida:
        args.saida.write_text(texto, encoding="utf-8")
        print(json.dumps({"resumo": res["resumo"], "pendencias": res["pendencias"]}, ensure_ascii=False, indent=2))
    else:
        print(texto)
    if res["resumo"]["arquivos"] == 0 or res["resumo"]["notas"] == 0 and res["resumo"]["erros_de_leitura"]:
        return 2
    return 0 if res["confere"] else 1


if __name__ == "__main__":
    sys.exit(main())
