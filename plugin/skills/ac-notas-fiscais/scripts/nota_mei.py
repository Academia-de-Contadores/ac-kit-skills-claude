#!/usr/bin/env python3
"""NFS-e do MEI (POP FIS-59): limite do ano, rascunho da nota e ok da contadora.

  limite    --faturamento faturamento.csv --valor 1500,00 --data 2026-11-20
            [--inicio-atividade 2026-03-10] [--dados ../dados/teto-mei-2026.json]
  rascunho  --cliente cliente.json --pedido pedido-mei.json --faturamento faturamento.csv
            [--dados ...] --saida rascunho.json
  aprovar   --rascunho rascunho.json --por "Nome da contadora" --texto "pode emitir"

`faturamento.csv` tem as colunas competencia (AAAA-MM) e valor: o que o MEI já
faturou no ano (notas emitidas e vendas sem nota), uma linha por mês.

`pedido-mei.csv` (modelo em modelos/pedido-nota-mei.exemplo.csv, uma nota por
linha; com --id escolhe a linha) ou `pedido-mei.json`: {"cliente": ..., "competencia": "AAAA-MM", "nota": {"id": "M1",
"data": "AAAA-MM-DD", "tomador": {"documento"|"nome"}, "servico": <índice ou
descrição em cliente.servicos>, "descricao": ..., "valor": ..., "local_prestacao":
{"codigo_ibge", "nome"}, "caso_especial": false}}

O rascunho sai no formato de lote que ler_nfse_nacional.py conferir entende
(uma linha). Depois de emitir: ler_nfse_nacional.py conferir --xml nota.xml
--lote rascunho.json. O script não decide código de tributação nem NBS: vêm do
cadastro do cliente (cliente.servicos), conferidos pela contadora. Só
biblioteca padrão.

Saída: 0 sem bloqueio, 1 com bloqueio ou pergunta, 2 erro de entrada.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path

POP = "FIS-59"
DADOS = Path(__file__).resolve().parents[1] / "dados" / "teto-mei-2026.json"


class ErroMei(Exception):
    pass


def so_digitos(texto) -> str:
    return re.sub(r"\D", "", str(texto or ""))


def dinheiro(texto) -> Decimal | None:
    bruto = str(texto if texto is not None else "").replace("R$", "").replace(" ", "").strip()
    if not bruto:
        return None
    if "," in bruto:
        bruto = bruto.replace(".", "").replace(",", ".")
    try:
        return Decimal(bruto).quantize(Decimal("0.01"))
    except InvalidOperation:
        return None


def carregar_tabela(caminho: Path = DADOS) -> dict:
    return json.loads(Path(caminho).read_text(encoding="utf-8"))


def ler_faturamento(texto: str) -> list[dict]:
    linhas = []
    for i, row in enumerate(csv.DictReader(texto.splitlines()), start=2):
        comp = (row.get("competencia") or "").strip()
        valor = dinheiro(row.get("valor"))
        if not re.match(r"^\d{4}-(0[1-9]|1[0-2])$", comp):
            raise ErroMei(f"faturamento, linha {i}: competência '{comp}' inválida (use AAAA-MM)")
        if valor is None or valor < 0:
            raise ErroMei(f"faturamento, linha {i}: valor inválido")
        linhas.append({"competencia": comp, "valor": valor})
    return linhas


def conferir_limite(faturamento: list[dict], valor: Decimal, data_nota: date, tabela: dict,
                    inicio_atividade: date | None = None) -> dict:
    ano = str(data_nota.year)
    regra = (tabela.get("anos") or {}).get(ano)
    if regra is None:
        return {"situacao": "sem_tabela", "ano": ano,
                "motivo": f"não há teto do MEI para {ano} em {tabela.get('arquivo')}: atualizar a tabela antes de emitir"}
    teto = Decimal(regra["teto_anual"])
    base_teto = "teto anual"
    if inicio_atividade and inicio_atividade.year == data_nota.year:
        meses = 12 - inicio_atividade.month + 1
        teto = (Decimal(regra["limite_mensal_inicio_atividade"]) * meses).quantize(Decimal("0.01"))
        base_teto = f"início de atividade em {inicio_atividade.isoformat()}: {meses} meses x limite mensal"
    do_ano = [l for l in faturamento if l["competencia"].startswith(ano + "-")]
    meses_vistos = sorted({l["competencia"] for l in do_ano})
    acumulado = sum((l["valor"] for l in do_ano), Decimal("0.00"))
    com_nota = acumulado + valor
    avisos = []
    mes_nota = data_nota.strftime("%Y-%m")
    esperados = [f"{ano}-{m:02d}" for m in range((inicio_atividade.month if inicio_atividade and
                                                 inicio_atividade.year == data_nota.year else 1),
                                                data_nota.month)]
    faltando = [m for m in esperados if m not in meses_vistos]
    if faltando:
        avisos.append("faturamento sem os meses " + ", ".join(faltando) + ": confirmar com a cliente se foi zero")
    situacao = "passa_teto" if com_nota > teto else "dentro"
    return {
        "situacao": situacao,
        "ano": ano,
        "teto": str(teto),
        "base_do_teto": base_teto,
        "fonte": regra.get("fonte"),
        "acumulado_antes": str(acumulado),
        "valor_nota": str(valor),
        "acumulado_com_nota": str(com_nota),
        "percentual_do_teto": str((com_nota / teto * 100).quantize(Decimal("0.1"))),
        "excesso": str(max(com_nota - teto, Decimal("0.00"))),
        "competencia_da_nota": mes_nota,
        "avisos": avisos,
    }


def ler_pedido(caminho: Path, ident: str | None = None) -> dict:
    """Lê o pedido em JSON ou no CSV do modelo (separador ponto e vírgula, # = comentário)."""
    caminho = Path(caminho)
    texto = caminho.read_text(encoding="utf-8-sig")
    if caminho.suffix.lower() != ".csv":
        return json.loads(texto)
    linhas = [l for l in texto.splitlines() if l.strip() and not l.lstrip().startswith("#")]
    registros = list(csv.DictReader(linhas, delimiter=";"))
    if ident:
        registros = [r for r in registros if (r.get("id") or "").strip() == ident]
    if not registros:
        raise ErroMei("pedido sem nota" + (f" com id {ident}" if ident else ""))
    if len(registros) > 1:
        raise ErroMei("o pedido tem mais de uma nota: escolha uma com --id")
    r = {k: (v or "").strip() for k, v in registros[0].items() if k}
    nota = {
        "id": r.get("id") or "M1",
        "data": r.get("data"),
        "tomador": {"documento": r.get("tomador_documento") or None, "nome": r.get("tomador_nome") or None},
        "servico": int(r["servico"]) if (r.get("servico") or "").isdigit() else (r.get("servico") or None),
        "descricao": r.get("descricao") or None,
        "valor": r.get("valor"),
        "caso_especial": (r.get("caso_especial") or "").lower() in ("sim", "s", "true", "1"),
    }
    if r.get("local_prestacao_ibge"):
        nota["local_prestacao"] = {"codigo_ibge": r["local_prestacao_ibge"], "nome": r.get("local_prestacao_nome")}
    return {"nota": nota}


def _servico(cliente: dict, escolha) -> dict | None:
    servicos = cliente.get("servicos") or []
    if isinstance(escolha, int) and 0 <= escolha < len(servicos):
        return servicos[escolha]
    if escolha is None and len(servicos) == 1:
        return servicos[0]
    for s in servicos:
        if escolha and str(escolha).strip().lower() in (str(s.get("descricao") or "").lower(),
                                                        str(s.get("item_lc116") or "").lower()):
            return s
    return None


def montar_rascunho(cliente: dict, pedido: dict, faturamento: list[dict], tabela: dict) -> dict:
    if cliente.get("regime") != "mei":
        raise ErroMei(f"o cliente não é MEI (regime '{cliente.get('regime')}'): usar o FIS-63")
    nota = pedido.get("nota") or {}
    bloqueios, perguntas, avisos = [], [], []
    valor = dinheiro(nota.get("valor"))
    if valor is None or valor <= 0:
        bloqueios.append("valor ausente ou inválido")
        valor = Decimal("0.00")
    try:
        data_nota = date.fromisoformat(str(nota.get("data")))
    except ValueError:
        raise ErroMei("data da nota precisa ser AAAA-MM-DD")
    servico = _servico(cliente, nota.get("servico"))
    if servico is None:
        bloqueios.append("serviço não está no cadastro do cliente (cliente.servicos)")
        servico = {}
    elif not servico.get("codigo_tributacao_nacional"):
        bloqueios.append("falta código de tributação nacional no cadastro")
    if nota.get("caso_especial"):
        bloqueios.append("exportação, imunidade ou não incidência: a contadora decide antes de montar a nota")
    tomador = nota.get("tomador") or {}
    doc = so_digitos(tomador.get("documento"))
    if not doc:
        perguntas.append(f"tomador sem CPF ou CNPJ ({tomador.get('nome') or 'sem nome'}): pedir o documento ou a "
                         "contadora confirma 'tomador não identificado'")
    elif len(doc) not in (11, 14):
        bloqueios.append(f"documento do tomador com {len(doc)} dígitos")
    local = nota.get("local_prestacao") or {"codigo_ibge": cliente.get("codigo_ibge"),
                                             "nome": f"{cliente.get('municipio')}/{cliente.get('uf')}"}
    if so_digitos(local.get("codigo_ibge")) != so_digitos(cliente.get("codigo_ibge")):
        perguntas.append(f"serviço prestado em {local.get('nome')}, fora do município do MEI: a contadora confere "
                         "a regra do ISS do local antes do ok")
    inicio = cliente.get("inicio_atividade")
    limite = conferir_limite(faturamento, valor, data_nota, tabela,
                             date.fromisoformat(inicio) if inicio else None)
    if limite["situacao"] == "sem_tabela":
        bloqueios.append(limite["motivo"])
    elif limite["situacao"] == "passa_teto":
        bloqueios.append(f"faturamento do ano com esta nota (R$ {limite['acumulado_com_nota']}) passa do teto "
                         f"de R$ {limite['teto']} ({limite['ano']}): alerta de desenquadramento; a contadora decide")
    avisos.extend(limite.get("avisos", []))
    estado = "fora" if bloqueios else "pergunta" if perguntas else "pronta"
    linha = {
        "id": str(nota.get("id") or "M1"),
        "acao": "emitir",
        "estado": estado,
        "tomador": {"documento": doc or None, "nome": tomador.get("nome")},
        "codigo_tributacao_nacional": so_digitos(servico.get("codigo_tributacao_nacional")) or None,
        "nbs": so_digitos(servico.get("nbs")) or None,
        "descricao": nota.get("descricao") or servico.get("descricao"),
        "valor_servico": str(valor),
        "data_competencia": data_nota.isoformat(),
        "local_prestacao": {"codigo_ibge": so_digitos(local.get("codigo_ibge")), "nome": local.get("nome")},
        "tributos": "MEI: tributos federais e municipal não informados na nota (recolhidos no DAS-MEI)",
        "fonte_dos_dados": {
            "prestador": "cadastro do cliente",
            "codigo_tributacao_nacional": "cadastro do cliente (cliente.servicos)",
            "nbs": "cadastro do cliente (cliente.servicos)",
            "tomador": "pedido",
            "valor_servico": "pedido",
            "descricao": "pedido" if nota.get("descricao") else "cadastro do cliente",
        },
        "bloqueios": bloqueios,
        "perguntas": perguntas,
        "aprovacao": None,
        "execucao": None,
    }
    return {
        "pop": POP,
        "cliente": cliente.get("razao_social"),
        "cnpj_prestador": so_digitos(cliente.get("cnpj")),
        "regime": "mei",
        "portal": "emissor_nacional",
        "competencia": data_nota.strftime("%Y-%m"),
        "limite": limite,
        "avisos": avisos,
        "linhas": [linha],
    }


def aprovar(rascunho: dict, por: str, texto: str, agora: str | None = None) -> dict:
    linha = rascunho["linhas"][0]
    if linha["estado"] != "pronta":
        raise ErroMei(f"a nota está '{linha['estado']}': resolver {linha['bloqueios'] or linha['perguntas']} antes do ok")
    if not por.strip() or not texto.strip():
        raise ErroMei("o ok precisa do nome da contadora e do texto que ela escreveu")
    linha["aprovacao"] = {"por": por, "texto": texto,
                          "em": agora or datetime.now().astimezone().isoformat(timespec="seconds")}
    return rascunho


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("limite")
    a.add_argument("--faturamento", required=True, type=Path)
    a.add_argument("--valor", required=True)
    a.add_argument("--data", required=True)
    a.add_argument("--inicio-atividade")
    a.add_argument("--dados", type=Path, default=DADOS)
    b = sub.add_parser("rascunho")
    b.add_argument("--cliente", required=True, type=Path)
    b.add_argument("--pedido", required=True, type=Path)
    b.add_argument("--id", help="linha do pedido em CSV com mais de uma nota")
    b.add_argument("--faturamento", required=True, type=Path)
    b.add_argument("--dados", type=Path, default=DADOS)
    b.add_argument("--saida", required=True, type=Path)
    c = sub.add_parser("aprovar")
    c.add_argument("--rascunho", required=True, type=Path)
    c.add_argument("--por", required=True)
    c.add_argument("--texto", required=True)
    args = ap.parse_args(argv)
    try:
        if args.cmd == "limite":
            valor = dinheiro(args.valor)
            if valor is None:
                raise ErroMei("valor inválido")
            res = conferir_limite(ler_faturamento(args.faturamento.read_text(encoding="utf-8")), valor,
                                  date.fromisoformat(args.data), carregar_tabela(args.dados),
                                  date.fromisoformat(args.inicio_atividade) if args.inicio_atividade else None)
            print(json.dumps(res, ensure_ascii=False, indent=2))
            return 0 if res["situacao"] == "dentro" else 1
        if args.cmd == "rascunho":
            res = montar_rascunho(json.loads(args.cliente.read_text(encoding="utf-8")),
                                  ler_pedido(args.pedido, args.id),
                                  ler_faturamento(args.faturamento.read_text(encoding="utf-8")),
                                  carregar_tabela(args.dados))
            args.saida.write_text(json.dumps(res, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            linha = res["linhas"][0]
            print(json.dumps({"estado": linha["estado"], "bloqueios": linha["bloqueios"],
                              "perguntas": linha["perguntas"], "limite": res["limite"]}, ensure_ascii=False, indent=2))
            return 0 if linha["estado"] == "pronta" else 1
        rasc = aprovar(json.loads(args.rascunho.read_text(encoding="utf-8")), args.por, args.texto)
        args.rascunho.write_text(json.dumps(rasc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("ok registrado")
        return 0
    except (ErroMei, ValueError, OSError, json.JSONDecodeError) as erro:
        print(f"erro: {erro}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
