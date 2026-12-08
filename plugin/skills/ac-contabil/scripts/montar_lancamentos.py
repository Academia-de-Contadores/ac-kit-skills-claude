#!/usr/bin/env python3
"""Confere os lançamentos do mês e monta os dados da planilha de importação do Domínio (CON-07 e CON-08).

Uso:
    python3 scripts/montar_lancamentos.py montar lancamentos.csv --plano plano-contas.csv \\
        --competencia 2026-11 --saida dados-4707.json --conferencia conferencia.json [--md conferencia.md] \\
        [--ja-lancados razao-exportado.csv]
    python3 scripts/montar_lancamentos.py pro-labore --bruto 1320,00 --inss 145,20 [--irrf 0] \\
        [--liquido-informado 1174,80]

`montar` lê o modelo `modelos/lancamentos-do-mes.exemplo.csv` (separado por ponto e
vírgula; colunas lote, data, debito, credito, valor, cod_historico, historico e, se
houver, filial, cc_debito, cc_credito) e o plano de contas do cliente no modelo
`modelos/plano-contas.exemplo.csv` (codigo, classificacao, descricao, tipo A ou S).
Confere, linha a linha: data dentro da competência (ou do intervalo 2026-01..2026-05),
conta a débito e a crédito no plano, analítica e diferentes entre si (partida simples,
como nas tabelas do POP), valor maior que zero com até duas casas, histórico (código
ou texto) e texto sem ponto e vírgula. Avisa possível duplicidade dentro do arquivo e
contra os lançamentos já feitos (`--ja-lancados`, mesmas colunas). Com qualquer erro,
não grava os dados: só a conferência. Sem erro, grava os dados com os nomes de coluna
do leiaute `leiautes/CON-08-lancamentos-planilha.md` da ac-dominio-operador (o mesmo do
CON-07), com "Inicia Lote" = 1 na primeira linha de cada lote, para o
`gerar_importacao.py gerar` da executora montar o arquivo e o relatório com hash.

`pro-labore` faz a conta do pró-labore líquido a pagar: bruto menos INSS menos IRRF
retidos (exemplo do POP, sem IRRF: 1.320,00 - 145,20 = 1.174,80) e, com o valor
informado, diz OK ou DIVERGE.

Saída: 0 sem erro (montar) ou OK (pro-labore); 1 com erro de dado ou DIVERGE; 2 com
erro de entrada. O script não fala com o Domínio e não escolhe conta: a conta vem do
plano do cliente e da tabela do POP, e a contadora confere. Só biblioteca padrão.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import unicodedata
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

CENTAVO = Decimal("0.01")
CAMPOS_4707 = ("Data", "Cód. Conta Débito", "Cód. Conta Crédito", "Valor", "Cód. Histórico",
               "Complemento Histórico", "Inicia Lote", "Código Matriz/Filial",
               "Centro de Custo Débito", "Centro de Custo Crédito")
COLUNAS = ("data", "debito", "credito", "valor")


class ErroEntrada(ValueError):
    pass


def _ler_csv(caminho: Path) -> tuple[list[str], list[tuple[int, dict]]]:
    texto = Path(caminho).read_text(encoding="utf-8-sig")
    linhas = [(n, l) for n, l in enumerate(texto.splitlines(), 1) if l.strip() and not l.lstrip().startswith("#")]
    if not linhas:
        raise ErroEntrada(f"{caminho}: arquivo vazio")
    leitor = csv.reader([l for _, l in linhas], delimiter=";")
    cab = [c.strip().lower() for c in next(leitor)]
    registros = []
    for (n, _), valores in zip(linhas[1:], leitor):
        registros.append((n, {k: (v or "").strip() for k, v in zip(cab, valores)}))
    return cab, registros


def valor(texto: str, onde: str) -> Decimal:
    t = str(texto).strip().replace("R$", "").replace(" ", "")
    if not t:
        raise ErroEntrada(f"{onde}: valor vazio")
    if "," in t:
        t = t.replace(".", "").replace(",", ".")
    try:
        v = Decimal(t)
    except InvalidOperation as e:
        raise ErroEntrada(f"{onde}: valor inválido {texto!r}") from e
    if v != v.quantize(CENTAVO):
        raise ErroEntrada(f"{onde}: valor com mais de duas casas {texto!r}")
    return v.quantize(CENTAVO)


def data(texto: str, onde: str) -> date:
    t = texto.strip()
    m = re.fullmatch(r"(\d{2})/(\d{2})/(\d{4})", t) or None
    try:
        if m:
            return date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
        m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", t)
        if m:
            return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    except ValueError as e:
        raise ErroEntrada(f"{onde}: data inexistente {texto!r}") from e
    raise ErroEntrada(f"{onde}: data {texto!r} fora do formato dd/mm/aaaa")


def brl(v: Decimal) -> str:
    inteiro, dec = f"{abs(v):.2f}".split(".")
    grupos = []
    while inteiro:
        grupos.insert(0, inteiro[-3:])
        inteiro = inteiro[:-3]
    return f"{'-' if v < 0 else ''}{'.'.join(grupos)},{dec}"


def competencias(texto: str) -> tuple[str, str]:
    partes = [p.strip() for p in str(texto).split("..")]
    if len(partes) == 1:
        partes = partes * 2
    if len(partes) != 2 or not all(re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", p) for p in partes) or partes[0] > partes[1]:
        raise ErroEntrada(f"competência {texto!r}: use AAAA-MM ou AAAA-MM..AAAA-MM")
    return partes[0], partes[1]


def ler_plano(caminho: Path) -> dict[str, dict]:
    cab, regs = _ler_csv(caminho)
    if "codigo" not in cab:
        raise ErroEntrada("plano de contas sem a coluna codigo (use o modelo plano-contas.exemplo.csv)")
    plano = {}
    for n, r in regs:
        cod = r.get("codigo", "")
        if not cod.isdigit():
            raise ErroEntrada(f"plano, linha {n}: código reduzido {cod!r} precisa ser só número")
        plano[cod] = {"descricao": r.get("descricao", ""), "classificacao": r.get("classificacao", ""),
                      "tipo": (r.get("tipo") or "A").upper()[:1]}
    return plano


def _norm(t: str) -> str:
    t = unicodedata.normalize("NFKD", t or "")
    return re.sub(r"\s+", " ", "".join(c for c in t if not unicodedata.combining(c)).lower()).strip()


def _chave(d: date, deb: str, cred: str, v: Decimal, hist: str) -> tuple:
    return (d.isoformat(), deb, cred, str(v), _norm(hist))


def montar(lancamentos: Path, plano_csv: Path, competencia: str, ja_lancados: Path | None = None) -> dict:
    ini, fim = competencias(competencia)
    plano = ler_plano(plano_csv)
    cab, regs = _ler_csv(lancamentos)
    faltam = [c for c in COLUNAS if c not in cab]
    if faltam or not ({"historico", "cod_historico"} & set(cab)):
        raise ErroEntrada(f"lançamentos sem as colunas {', '.join(faltam + (['historico'] if not ({'historico', 'cod_historico'} & set(cab)) else []))} "
                          "(use o modelo lancamentos-do-mes.exemplo.csv)")
    erros, avisos, linhas, vistos = [], [], [], {}
    ja = set()
    if ja_lancados:
        _, regs_ja = _ler_csv(ja_lancados)
        for n, r in regs_ja:
            try:
                ja.add(_chave(data(r.get("data", ""), f"já lançados, linha {n}"), r.get("debito", ""), r.get("credito", ""),
                              valor(r.get("valor", ""), f"já lançados, linha {n}"), r.get("historico", "") or r.get("cod_historico", "")))
            except ErroEntrada as e:
                avisos.append(str(e))
    lote_anterior, lotes, por_conta = None, [], {}
    total = Decimal("0.00")
    for n, r in regs:
        onde = f"linha {n}"
        try:
            d = data(r.get("data", ""), onde)
            v = valor(r.get("valor", ""), onde)
        except ErroEntrada as e:
            erros.append(str(e))
            continue
        deb, cred = r.get("debito", ""), r.get("credito", "")
        hist, cod_hist = r.get("historico", ""), r.get("cod_historico", "")
        if not (ini <= d.strftime("%Y-%m") <= fim):
            erros.append(f"{onde}: data {d:%d/%m/%Y} fora da competência {competencia}")
        if v <= 0:
            erros.append(f"{onde}: valor precisa ser maior que zero")
        if not deb or not cred:
            erros.append(f"{onde}: falta a conta a {'débito' if not deb else 'crédito'}; partida múltipla: desdobre "
                         "em partidas simples (uma conta a débito e uma a crédito por linha), como nas tabelas do POP")
        for papel, cod in (("débito", deb), ("crédito", cred)):
            if not cod:
                continue
            conta = plano.get(cod)
            if conta is None:
                erros.append(f"{onde}: conta {cod} ({papel}) não existe no plano do cliente")
            elif conta["tipo"] == "S":
                erros.append(f"{onde}: conta {cod} ({papel}) é sintética e não recebe lançamento")
        if deb and deb == cred:
            erros.append(f"{onde}: mesma conta a débito e a crédito ({deb})")
        if not hist and not cod_hist:
            erros.append(f"{onde}: sem histórico (código ou texto)")
        if cod_hist and not cod_hist.isdigit():
            erros.append(f"{onde}: código de histórico {cod_hist!r} precisa ser só número")
        for campo in ("historico", "filial", "cc_debito", "cc_credito"):
            if ";" in r.get(campo, ""):
                erros.append(f"{onde}: {campo} com ponto e vírgula (separador do arquivo)")
        chave = _chave(d, deb, cred, v, hist or cod_hist)
        if chave in vistos:
            avisos.append(f"{onde}: possível duplicidade com a linha {vistos[chave]} (mesma data, contas, valor e histórico)")
        else:
            vistos[chave] = n
        if chave in ja:
            avisos.append(f"{onde}: possível duplicidade com lançamento já feito (mesma data, contas, valor e histórico)")
        lote = r.get("lote", "") or f"linha-{n}"
        if lote != lote_anterior:
            if lote in lotes:
                erros.append(f"{onde}: lote {lote} reaberto depois de outro lote; deixe as linhas do lote juntas")
            lotes.append(lote)
        inicia = "1" if lote != lote_anterior else ""
        lote_anterior = lote
        total += v
        for papel, cod in (("debito", deb), ("credito", cred)):
            if cod:
                por_conta.setdefault(cod, {"debito": Decimal("0.00"), "credito": Decimal("0.00")})[papel] += v
        linhas.append({
            "Data": f"{d:%d/%m/%Y}", "Cód. Conta Débito": deb, "Cód. Conta Crédito": cred, "Valor": brl(v),
            "Cód. Histórico": cod_hist, "Complemento Histórico": hist, "Inicia Lote": inicia,
            "Código Matriz/Filial": r.get("filial", ""), "Centro de Custo Débito": r.get("cc_debito", ""),
            "Centro de Custo Crédito": r.get("cc_credito", ""),
        })
    if not regs:
        erros.append("arquivo de lançamentos sem nenhuma linha")
    contas = {c: {"descricao": plano.get(c, {}).get("descricao", "?"), "debito": brl(t["debito"]),
                  "credito": brl(t["credito"])} for c, t in sorted(por_conta.items(), key=lambda x: int(x[0]))}
    return {
        "competencia": competencia,
        "situacao": "ERRO" if erros else ("CONFERIR" if avisos else "OK"),
        "quantidade": len(linhas),
        "lotes": len(lotes),
        "total_debito": brl(total),
        "total_credito": brl(total),
        "por_conta": contas,
        "erros": erros,
        "avisos": avisos,
        "linhas": linhas,
    }


def pro_labore(bruto: str, inss: str, irrf: str = "0", liquido_informado: str | None = None) -> dict:
    b, i, r = valor(bruto, "bruto"), valor(inss, "INSS"), valor(irrf or "0", "IRRF")
    if b <= 0 or i < 0 or r < 0:
        raise ErroEntrada("bruto precisa ser maior que zero e INSS e IRRF não podem ser negativos")
    if i + r > b:
        raise ErroEntrada("INSS mais IRRF maior que o pró-labore bruto")
    liquido = (b - i - r).quantize(CENTAVO)
    res = {"bruto": brl(b), "inss": brl(i), "irrf": brl(r), "liquido": brl(liquido),
           "conta": "líquido = bruto - INSS - IRRF", "situacao": "CALCULADO"}
    if liquido_informado not in (None, ""):
        inf = valor(liquido_informado, "líquido informado")
        dif = (inf - liquido).quantize(CENTAVO)
        res.update({"liquido_informado": brl(inf), "diferenca": brl(dif), "situacao": "OK" if dif == 0 else "DIVERGE"})
    return res


def em_markdown(res: dict) -> str:
    l = [f"# Conferência dos lançamentos · {res['competencia']}", "",
         f"Situação: **{res['situacao']}** · linhas: {res['quantidade']} · lotes: {res['lotes']} · "
         f"total a débito: R$ {res['total_debito']} · total a crédito: R$ {res['total_credito']}", "",
         "| Conta | Descrição | Débito | Crédito |", "|---|---|---|---|"]
    l += [f"| {c} | {t['descricao']} | {t['debito']} | {t['credito']} |" for c, t in res["por_conta"].items()]
    if res["erros"]:
        l += ["", "## Erros (nada foi gravado)", ""] + [f"- {e}" for e in res["erros"]]
    if res["avisos"]:
        l += ["", "## Avisos para a contadora decidir", ""] + [f"- {a}" for a in res["avisos"]]
    l += ["", "Gerado por `scripts/montar_lancamentos.py`. A importação no Domínio é da contadora, depois do ok dela."]
    return "\n".join(l) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Lançamentos do mês para a planilha de importação do Domínio (CON-07 e CON-08)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("montar", help="confere os lançamentos e grava os dados da planilha")
    m.add_argument("lancamentos", type=Path)
    m.add_argument("--plano", type=Path, required=True)
    m.add_argument("--competencia", required=True, help="AAAA-MM ou AAAA-MM..AAAA-MM")
    m.add_argument("--saida", type=Path, required=True, help="dados em JSON para o gerar_importacao.py")
    m.add_argument("--conferencia", type=Path, required=True)
    m.add_argument("--md", type=Path)
    m.add_argument("--ja-lancados", type=Path)
    p = sub.add_parser("pro-labore", help="pró-labore líquido = bruto - INSS - IRRF")
    p.add_argument("--bruto", required=True)
    p.add_argument("--inss", required=True)
    p.add_argument("--irrf", default="0")
    p.add_argument("--liquido-informado")
    args = ap.parse_args(argv)
    try:
        if args.cmd == "pro-labore":
            res = pro_labore(args.bruto, args.inss, args.irrf, args.liquido_informado)
            print(json.dumps(res, ensure_ascii=False, indent=2))
            return 1 if res["situacao"] == "DIVERGE" else 0
        res = montar(args.lancamentos, args.plano, args.competencia, args.ja_lancados)
    except (ErroEntrada, OSError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    conf = {k: v for k, v in res.items() if k != "linhas"}
    args.conferencia.write_text(json.dumps(conf, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.md:
        args.md.write_text(em_markdown(res), encoding="utf-8")
    if res["erros"]:
        if args.saida.exists():
            args.saida.unlink()
        print(em_markdown(res), end="")
        return 1
    args.saida.write_text(json.dumps({"linhas": res["linhas"]}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(em_markdown(res), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
