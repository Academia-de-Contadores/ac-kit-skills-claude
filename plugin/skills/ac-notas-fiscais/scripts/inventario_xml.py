#!/usr/bin/env python3
"""Inventário dos XML baixados de um portal (POPs FIS-56 e FIS-57) sem depender do leiaute.

Uso:
  inventario_xml.py <pasta|arquivo.zip|arquivo.xml> --cnpj 11.222.333/0001-00
                    [--esperado 12] [--saida inventario.json]

Os portais municipais antigos (ISS de Curitiba e ISS Online de São José dos
Pinhais) exportam XML em leiaute próprio, que a base ainda não guarda
(LACUNA DE FONTE OFICIAL dos manuais municipais). Por isso este script não lê
campo de nota. Ele só registra o que dá para provar sem o leiaute:

  - nome, tamanho e sha256 de cada arquivo (evidência do download)
  - se o XML abre (bem formado) e qual é a tag raiz
  - quantos elementos com nome de nota aparecem (CompNfse, Nfse, NFSe, nfeProc),
    contagem que a contadora compara com o relatório do portal
  - se o CNPJ do cliente aparece no arquivo (só dígitos, em qualquer tag)

Quando a quantidade não bate com --esperado, ou um arquivo não abre, ou o CNPJ
não aparece, o resultado tem pendência. Só biblioteca padrão.

Saída: 0 sem pendência, 1 com pendência, 2 nada encontrado.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

NOMES_DE_NOTA = {"compnfse", "nfse", "nfeproc"}


class ErroInventario(Exception):
    pass


def so_digitos(texto) -> str:
    return re.sub(r"\D", "", str(texto or ""))


def _arquivos(origem: Path):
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
        raise ErroInventario(f"não encontrado: {origem}")


def _local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def inventariar(origem, cnpj: str, esperado: int | None = None) -> dict:
    cnpj = so_digitos(cnpj)
    itens, pendencias = [], []
    total_notas = 0
    for nome, conteudo in _arquivos(origem):
        item = {"arquivo": nome, "bytes": len(conteudo), "sha256": hashlib.sha256(conteudo).hexdigest()}
        try:
            raiz = ET.fromstring(conteudo)
        except ET.ParseError as erro:
            item.update({"abre": False, "erro": str(erro)})
            pendencias.append(f"{nome}: XML não abre ({erro})")
            itens.append(item)
            continue
        notas = 0
        for el in raiz.iter():
            nome_local = _local(el.tag).lower()
            if nome_local in NOMES_DE_NOTA:
                notas += 1
        # CompNfse contém Nfse: conta o mais externo
        compostas = sum(1 for el in raiz.iter() if _local(el.tag).lower() == "compnfse")
        if compostas:
            notas = compostas
        texto_digitos = so_digitos(" ".join(t for t in raiz.itertext()))
        tem_cnpj = bool(cnpj) and cnpj in texto_digitos
        item.update({"abre": True, "raiz": _local(raiz.tag), "elementos_de_nota": notas, "cnpj_do_cliente": tem_cnpj})
        if not tem_cnpj:
            pendencias.append(f"{nome}: o CNPJ do cliente não aparece no arquivo")
        if notas == 0:
            pendencias.append(f"{nome}: nenhum elemento com nome de nota (arquivo vazio ou leiaute diferente)")
        total_notas += notas
        itens.append(item)
    if not itens:
        raise ErroInventario("nenhum XML encontrado")
    if esperado is not None and esperado != total_notas:
        pendencias.append(f"{total_notas} notas nos XML e {esperado} no relatório do portal")
    return {
        "cnpj": cnpj,
        "leiaute": "não conferido em fonte (portal municipal); contagem por nome de tag",
        "arquivos": itens,
        "notas_contadas": total_notas,
        "esperado": esperado,
        "pendencias": pendencias,
        "confere": not pendencias,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("origem", type=Path)
    ap.add_argument("--cnpj", required=True)
    ap.add_argument("--esperado", type=int)
    ap.add_argument("--saida", type=Path)
    args = ap.parse_args(argv)
    try:
        res = inventariar(args.origem, args.cnpj, args.esperado)
    except (ErroInventario, OSError, zipfile.BadZipFile) as erro:
        print(f"erro: {erro}", file=sys.stderr)
        return 2
    texto = json.dumps(res, ensure_ascii=False, indent=2) + "\n"
    if args.saida:
        args.saida.write_text(texto, encoding="utf-8")
    print(texto if not args.saida else json.dumps({"notas_contadas": res["notas_contadas"],
                                                   "pendencias": res["pendencias"]}, ensure_ascii=False))
    return 0 if res["confere"] else 1


if __name__ == "__main__":
    sys.exit(main())
