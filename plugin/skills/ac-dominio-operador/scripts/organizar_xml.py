#!/usr/bin/env python3
"""Organiza a pasta de XML do mês (NF-e modelo 55 e NFS-e padrão nacional) para o importador do Domínio.

POPs FIS-64 (NF-e) e FIS-65 (NFS-e). Lê os XML, separa entrada e saída pelo CNPJ do
cliente, filtra a competência e aponta o que não pode entrar: duplicada, XML de
outro CNPJ, fora da competência, nota cancelada (evento de cancelamento na pasta),
modelo diferente (NFC-e, CT-e) e arquivo ilegível. Não importa nada no Domínio:
a contadora aponta a pasta (ou o zip descompactado) no importador.

Uso:
  python3 organizar_xml.py ler --pasta <pasta de XML>
  python3 organizar_xml.py organizar --pasta <pasta de XML> --cnpj 11.222.333/0001-00 \\
        --competencia 2026-11 --saida <pasta de saída> [--cliente cliente.json]

`organizar` grava em <saida>: entrada/, saida/, canceladas/ (só as notas
válidas), importacao-<AAAA-MM>.zip (mesma estrutura, datas fixas, sha256 estável),
resumo.csv e resumo.json (contagens e totais, sem cancelada e sem duplicada).
Sai 0 se tudo entrou, 1 se há pendência para a contadora (ilegível, outro CNPJ,
duplicada com conteúdo diferente, nota sem protocolo) e 2 se a entrada é inválida.

Competência da NF-e: mês de dhEmi. Da NFS-e: mês de dCompet. Valor: vNF (NF-e) e
vServ (NFS-e). Só biblioteca padrão.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import shutil
import sys
import xml.etree.ElementTree as ET
import zipfile
from decimal import Decimal, InvalidOperation
from pathlib import Path

NS_NFE = "http://www.portalfiscal.inf.br/nfe"
NS_NFSE = "http://www.sped.fazenda.gov.br/nfse"
TP_CANCELAMENTO = "110111"
ZIP_DATA = (2026, 1, 1, 0, 0, 0)
# Raízes comuns de XML municipal ABRASF (só para reconhecer e avisar; nenhum campo é lido).
RAIZES_ABRASF = {"CompNfse", "ConsultarNfseResposta", "ConsultarNfseFaixaResposta", "ConsultarLoteRpsResposta", "ListaNfse", "Nfse"}

COLUNAS = ["arquivo", "tipo", "direcao", "situacao", "motivo", "chave", "numero", "serie",
           "emitente_cnpj", "emitente_nome", "destinatario_cnpj", "destinatario_nome", "data", "valor"]


def so_digitos(t) -> str:
    return re.sub(r"\D", "", t or "")


def cnpj_norm(t) -> str:
    """Só dígitos; CNPJ alfanumérico (NT 2026) fica em maiúsculas sem pontuação."""
    return re.sub(r"[^0-9A-Za-z]", "", t or "").upper()


def _local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def _ns(tag: str) -> str:
    return tag[1:].split("}", 1)[0] if tag.startswith("{") else ""


def _achar(no, *caminho):
    """Primeiro descendente por caminho de nomes locais (ignora namespace)."""
    atual = [no]
    for nome in caminho:
        prox = []
        for n in atual:
            prox.extend(c for c in n if _local(c.tag) == nome)
        if not prox:
            return None
        atual = prox
    return atual[0]


def _txt(no, *caminho) -> str:
    n = _achar(no, *caminho) if caminho else no
    return (n.text or "").strip() if n is not None else ""


def _busca(no, nome):
    for e in no.iter():
        if _local(e.tag) == nome:
            return e
    return None


def _valor(t: str):
    try:
        return Decimal(t)
    except (InvalidOperation, TypeError):
        return None


def _parte_doc(no) -> str:
    if no is None:
        return ""
    return cnpj_norm(_txt(no, "CNPJ")) or cnpj_norm(_txt(no, "CPF"))


def ler_xml(caminho: Path) -> dict:
    """Lê um XML. Devolve dict com `tipo`: nfe, nfse, evento_nfe, evento_outro, nao_reconhecido ou ilegivel."""
    bruto = caminho.read_bytes()
    base = {"arquivo": caminho.name, "caminho": str(caminho), "sha256": hashlib.sha256(bruto).hexdigest()}
    try:
        raiz = ET.fromstring(bruto)
    except ET.ParseError as e:
        return {**base, "tipo": "ilegivel", "motivo": f"XML inválido: {e}"}
    nome, ns = _local(raiz.tag), _ns(raiz.tag)
    if ns == NS_NFE and nome in ("nfeProc", "NFe"):
        inf = _busca(raiz, "infNFe")
        if inf is None:
            return {**base, "tipo": "ilegivel", "motivo": "sem infNFe"}
        mod = _txt(inf, "ide", "mod")
        chave = re.sub(r"^NFe", "", inf.get("Id", ""))
        prot = _busca(raiz, "infProt")
        if prot is not None and _txt(prot, "chNFe"):
            chave = chave or _txt(prot, "chNFe")
        if mod != "55":
            return {**base, "tipo": "nao_reconhecido", "motivo": f"modelo {mod or '?'} (esta etapa trata só NF-e modelo 55)",
                    "chave": chave}
        emit, dest = _achar(inf, "emit"), _achar(inf, "dest")
        data = (_txt(inf, "ide", "dhEmi") or _txt(inf, "ide", "dEmi"))[:10]
        v = _valor(_txt(inf, "total", "ICMSTot", "vNF"))
        return {**base, "tipo": "nfe", "chave": chave, "numero": _txt(inf, "ide", "nNF"), "serie": _txt(inf, "ide", "serie"),
                "tpNF": _txt(inf, "ide", "tpNF"),
                "emitente_cnpj": _parte_doc(emit), "emitente_nome": _txt(emit, "xNome") if emit is not None else "",
                "destinatario_cnpj": _parte_doc(dest) or (_txt(dest, "idEstrangeiro") if dest is not None else ""),
                "destinatario_nome": _txt(dest, "xNome") if dest is not None else "",
                "data": data, "valor": v, "cStat": _txt(prot, "cStat") if prot is not None else "",
                "tem_protocolo": prot is not None}
    if ns == NS_NFE and nome in ("procEventoNFe", "evento", "envEvento"):
        inf = _busca(raiz, "infEvento")
        if inf is None:
            return {**base, "tipo": "ilegivel", "motivo": "evento sem infEvento"}
        tp = _txt(inf, "tpEvento")
        if tp == TP_CANCELAMENTO:
            return {**base, "tipo": "evento_nfe", "chave": _txt(inf, "chNFe"), "tpEvento": tp}
        return {**base, "tipo": "evento_outro", "chave": _txt(inf, "chNFe"), "tpEvento": tp,
                "motivo": f"evento {tp or '?'} não é cancelamento: ignorado"}
    if ns == NS_NFSE and nome == "NFSe":
        inf = _achar(raiz, "infNFSe")
        if inf is None:
            return {**base, "tipo": "ilegivel", "motivo": "sem infNFSe"}
        dps = _busca(inf, "infDPS")
        prest = _achar(dps, "prest") if dps is not None else None
        toma = _achar(dps, "toma") if dps is not None else None
        chave = re.sub(r"^NFS", "", inf.get("Id", ""))
        data = (_txt(dps, "dCompet") if dps is not None else "")[:10]
        emissao = (_txt(dps, "dhEmi") if dps is not None else "")[:10] or (_txt(inf, "dhProc"))[:10]
        v = _valor(_txt(dps, "valores", "vServPrest", "vServ")) if dps is not None else None
        return {**base, "tipo": "nfse", "chave": chave, "numero": _txt(inf, "nNFSe"), "serie": _txt(dps, "serie") if dps is not None else "",
                "emitente_cnpj": _parte_doc(prest) or _parte_doc(_achar(inf, "emit")),
                "emitente_nome": _txt(_achar(inf, "emit"), "xNome") if _achar(inf, "emit") is not None else "",
                "destinatario_cnpj": _parte_doc(toma),
                "destinatario_nome": _txt(toma, "xNome") if toma is not None else "",
                "data": data or emissao, "valor": v}
    if ns == NS_NFSE:
        return {**base, "tipo": "evento_outro", "motivo": f"XML da NFS-e do tipo {nome} (evento ou lote) não é tratado aqui"}
    if nome in RAIZES_ABRASF or _busca(raiz, "InfNfse") is not None:
        return {**base, "tipo": "nao_reconhecido", "abrasf": True,
                "motivo": "NFS-e municipal no leiaute ABRASF: o script não lê (LACUNA DE FONTE OFICIAL do leiaute na base); "
                          "a contadora confere e importa pela opção NFS-e Arquivo XML - ABRASF"}
    return {**base, "tipo": "nao_reconhecido", "motivo": f"raiz {nome or '?'} não é NF-e 55 nem NFS-e nacional"}


def listar_xml(pasta: Path) -> tuple[list[Path], int]:
    todos = sorted(p for p in pasta.rglob("*") if p.is_file())
    xmls = [p for p in todos if p.suffix.lower() == ".xml"]
    return xmls, len(todos) - len(xmls)


def _chave_nota(n: dict) -> str:
    return n.get("chave") or f"{n.get('tipo')}|{n.get('emitente_cnpj')}|{n.get('serie')}|{n.get('numero')}"


def classificar(notas: list[dict], eventos: list[dict], cnpj: str, competencia: str) -> list[dict]:
    """Atribui `situacao` (importar, cancelada, duplicada, outro_cnpj, fora_competencia) e `direcao`."""
    cancel = {e["chave"] for e in eventos if e["tipo"] == "evento_nfe" and e.get("chave")}
    vistas: dict[str, dict] = {}
    for n in notas:
        n["motivo"] = ""
        k = _chave_nota(n)
        if k in vistas:
            igual = vistas[k]["sha256"] == n["sha256"]
            n["situacao"] = "duplicada"
            n["motivo"] = (f"mesma nota de {vistas[k]['arquivo']}" if igual
                           else f"mesma chave de {vistas[k]['arquivo']} com conteúdo diferente: conferir")
            n["conflito"] = not igual
            n["direcao"] = ""
            continue
        vistas[k] = n
        emit, dest = n["emitente_cnpj"], n["destinatario_cnpj"]
        n["direcao"] = ""
        if emit == cnpj:
            n["direcao"] = "entrada" if n.get("tpNF") == "0" and n["tipo"] == "nfe" else "saida"
            if n["direcao"] == "entrada":
                n["motivo"] = "emissão própria de nota de entrada (tpNF 0)"
        elif dest == cnpj:
            n["direcao"] = "entrada"
        else:
            n["situacao"] = "outro_cnpj"
            n["motivo"] = f"nem emitente nem destinatário é o CNPJ do cliente (emitente {emit or '?'}, destinatário {dest or '?'})"
            continue
        if n["data"][:7] != competencia:
            n["situacao"] = "fora_competencia"
            n["motivo"] = f"data {n['data'] or '?'} fora de {competencia}"
        elif n["tipo"] == "nfe" and (n.get("chave") in cancel or n.get("cStat") in ("101", "151")):
            n["situacao"] = "cancelada"
            n["motivo"] = "evento de cancelamento na pasta" if n.get("chave") in cancel else f"protocolo cStat {n.get('cStat')}"
        else:
            n["situacao"] = "importar"
            if n["tipo"] == "nfe" and not n.get("tem_protocolo"):
                n["motivo"] = "NF-e sem protocolo de autorização no XML: conferir no portal"
                n["alerta"] = True
    return notas


def resumir(notas, eventos, ilegiveis, naorec, ignorados, cnpj, competencia, avisos_extra) -> dict:
    cont = {"arquivos_xml": len(notas) + len(eventos) + len(ilegiveis) + len(naorec)}
    for s in ("importar", "cancelada", "duplicada", "outro_cnpj", "fora_competencia"):
        cont[s] = sum(1 for n in notas if n["situacao"] == s)
    cont.update({"entrada": sum(1 for n in notas if n["situacao"] == "importar" and n["direcao"] == "entrada"),
                 "saida": sum(1 for n in notas if n["situacao"] == "importar" and n["direcao"] == "saida"),
                 "eventos_cancelamento": sum(1 for e in eventos if e["tipo"] == "evento_nfe"),
                 "ilegiveis": len(ilegiveis), "nao_reconhecidos": len(naorec), "arquivos_nao_xml": ignorados})
    tot = {}
    for direc in ("entrada", "saida"):
        for tipo in ("nfe", "nfse"):
            tot[f"{direc}_{tipo}"] = format(sum((n["valor"] or Decimal(0) for n in notas
                                                 if n["situacao"] == "importar" and n["direcao"] == direc and n["tipo"] == tipo), Decimal(0)), "f")
    tot["entrada"] = format(sum((Decimal(tot[f"entrada_{t}"]) for t in ("nfe", "nfse")), Decimal(0)), "f")
    tot["saida"] = format(sum((Decimal(tot[f"saida_{t}"]) for t in ("nfe", "nfse")), Decimal(0)), "f")
    pend = []
    pend += [f"{n['arquivo']}: XML de outro CNPJ ({n['motivo']})" for n in notas if n["situacao"] == "outro_cnpj"]
    pend += [f"{n['arquivo']}: {n['motivo']}" for n in notas if n["situacao"] == "duplicada" and n.get("conflito")]
    pend += [f"{n['arquivo']}: {n['motivo']}" for n in notas if n.get("alerta")]
    pend += [f"{x['arquivo']}: ilegível ({x['motivo']})" for x in ilegiveis]
    pend += [f"{x['arquivo']}: não reconhecido ({x['motivo']})" for x in naorec]
    return {"cliente_cnpj": cnpj, "competencia": competencia, "contagem": cont, "totais": tot,
            "pendencias": pend, "avisos": avisos_extra, "status": "ok" if not pend else "com_pendencias"}


def _linha_resumo(n: dict) -> dict:
    d = {c: n.get(c, "") for c in COLUNAS}
    d["valor"] = format(n["valor"], "f") if n.get("valor") is not None else ""
    return d


def ler_pasta(pasta: Path):
    xmls, ignorados = listar_xml(pasta)
    notas, eventos, ilegiveis, naorec = [], [], [], []
    for p in xmls:
        r = ler_xml(p)
        r["arquivo"] = str(p.relative_to(pasta))
        t = r["tipo"]
        if t in ("nfe", "nfse"):
            notas.append(r)
        elif t in ("evento_nfe", "evento_outro"):
            eventos.append(r)
        elif t == "ilegivel":
            ilegiveis.append(r)
        else:
            naorec.append(r)
    return notas, eventos, ilegiveis, naorec, ignorados


def organizar(pasta: Path, cnpj: str, competencia: str, saida: Path) -> dict:
    notas, eventos, ilegiveis, naorec, ignorados = ler_pasta(pasta)
    classificar(notas, eventos, cnpj, competencia)
    avisos = [f"evento ignorado em {e['arquivo']}: {e['motivo']}" for e in eventos if e["tipo"] == "evento_outro"]
    cancel_sem_nota = sorted({e["chave"] for e in eventos if e["tipo"] == "evento_nfe"} - {n.get("chave") for n in notas})
    avisos += [f"evento de cancelamento sem a NF-e na pasta (chave {c})" for c in cancel_sem_nota]
    if not any(n["tipo"] == "nfe" for n in notas) and not any(n["tipo"] == "nfse" for n in notas):
        avisos.append("nenhuma nota válida lida na pasta")
    resumo = resumir(notas, eventos, ilegiveis, naorec, ignorados, cnpj, competencia, avisos)
    # saída
    if saida.exists():
        for sub in ("entrada", "saida", "canceladas"):
            shutil.rmtree(saida / sub, ignore_errors=True)
    saida.mkdir(parents=True, exist_ok=True)
    destino = {}
    nomes_usados: dict[str, set] = {}
    for n in notas:
        if n["situacao"] == "importar":
            sub = n["direcao"]
        elif n["situacao"] == "cancelada":
            sub = "canceladas"
        else:
            continue
        nome = Path(n["arquivo"]).name
        usados = nomes_usados.setdefault(sub, set())
        if nome in usados:
            nome = f"{n['sha256'][:8]}-{nome}"
        usados.add(nome)
        (saida / sub).mkdir(exist_ok=True)
        shutil.copyfile(n["caminho"], saida / sub / nome)
        destino[n["arquivo"]] = f"{sub}/{nome}"
    for e in eventos:
        if e["tipo"] == "evento_nfe":
            (saida / "canceladas").mkdir(exist_ok=True)
            nome = f"evento-{Path(e['arquivo']).name}"
            shutil.copyfile(e["caminho"], saida / "canceladas" / nome)
    zip_path = saida / f"importacao-{competencia}.zip"
    arquivos = sorted(p for sub in ("entrada", "saida", "canceladas") if (saida / sub).exists()
                      for p in (saida / sub).iterdir() if p.is_file())
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for p in arquivos:
            zi = zipfile.ZipInfo(f"{p.parent.name}/{p.name}", ZIP_DATA)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = 0o644 << 16
            z.writestr(zi, p.read_bytes())
    # Caminho relativo à pasta de saída: o resumo vai para o pacote e não leva caminho da máquina.
    resumo["zip"] = {"caminho": zip_path.name, "sha256": hashlib.sha256(zip_path.read_bytes()).hexdigest(),
                     "arquivos": len(arquivos)}
    todas = notas + [{**x, "situacao": "ilegivel", "direcao": ""} for x in ilegiveis] \
        + [{**x, "situacao": "nao_reconhecido", "direcao": ""} for x in naorec] \
        + [{**e, "situacao": "evento", "direcao": "", "motivo": e.get("motivo") or "evento de cancelamento"} for e in eventos]
    resumo["notas"] = [{**_linha_resumo(n), "destino": destino.get(n["arquivo"], "")} for n in todas]
    (saida / "resumo.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with (saida / "resumo.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLUNAS + ["destino"], delimiter=";")
        w.writeheader()
        for l in resumo["notas"]:
            w.writerow({k: l.get(k, "") for k in COLUNAS + ["destino"]})
    return resumo


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Organiza XML de NF-e e NFS-e para o importador do Domínio.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("ler")
    p.add_argument("--pasta", required=True)
    p = sub.add_parser("organizar")
    p.add_argument("--pasta", required=True)
    p.add_argument("--cnpj")
    p.add_argument("--cliente", help="cliente.json do cadastro (usa o campo cnpj)")
    p.add_argument("--competencia", required=True, help="AAAA-MM")
    p.add_argument("--saida", required=True)
    a = ap.parse_args(argv)
    pasta = Path(a.pasta)
    if not pasta.is_dir():
        print(json.dumps({"erro": f"não achei a pasta {pasta}"}, ensure_ascii=False))
        return 2
    if a.cmd == "ler":
        notas, eventos, ilegiveis, naorec, ign = ler_pasta(pasta)
        lim = lambda l: [{k: (format(v, "f") if isinstance(v, Decimal) else v) for k, v in x.items() if k != "caminho"} for x in l]
        print(json.dumps({"notas": lim(notas), "eventos": lim(eventos), "ilegiveis": lim(ilegiveis),
                          "nao_reconhecidos": lim(naorec), "arquivos_nao_xml": ign}, ensure_ascii=False, indent=2))
        return 0
    cnpj_txt = a.cnpj
    if not cnpj_txt and a.cliente:
        try:
            cnpj_txt = json.loads(Path(a.cliente).read_text(encoding="utf-8")).get("cnpj")
        except (OSError, json.JSONDecodeError) as e:
            print(json.dumps({"erro": f"cliente.json ilegível: {e}"}, ensure_ascii=False))
            return 2
    cnpj = cnpj_norm(cnpj_txt)
    if len(cnpj) != 14:
        print(json.dumps({"erro": "informe --cnpj (ou --cliente) com 14 caracteres"}, ensure_ascii=False))
        return 2
    if not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", a.competencia):
        print(json.dumps({"erro": "competência precisa ser AAAA-MM"}, ensure_ascii=False))
        return 2
    resumo = organizar(pasta, cnpj, a.competencia, Path(a.saida))
    print(json.dumps({k: resumo[k] for k in ("status", "contagem", "totais", "pendencias", "avisos", "zip")},
                     ensure_ascii=False, indent=2))
    return 0 if resumo["status"] == "ok" else 1


if __name__ == "__main__":
    sys.exit(main())
