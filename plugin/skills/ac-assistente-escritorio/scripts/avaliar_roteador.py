#!/usr/bin/env python3
"""Mede o roteador: roda buscar_pop.py em cada pedido do conjunto e compara com o POP esperado.

Uso (na pasta desta skill):
    python3 scripts/avaliar_roteador.py
    python3 scripts/avaliar_roteador.py --pedidos evaluations/pedidos-validacao.csv
    python3 scripts/avaliar_roteador.py --pedidos evaluations/pedidos-pops --sem-arquivo
    python3 scripts/avaliar_roteador.py --buscador /outro/buscar_pop.py --nome antes

Grava evaluations/resultados/<nome>.md e <nome>.json e imprime o resumo.

O que conta como acerto:
- claro: o 1º candidato (ou um dos 3 primeiros) está entre os POPs aceitos,
  e a busca não disse "sem POP" nem "proibido". Se ela perguntou (ambíguo) com
  o POP certo em 1º, conta no top-1, mas não no tratamento.
- ambiguo: a busca pergunta e mostra pelo menos duas das opções aceitas.
- sem_pop: a busca diz que não há POP.
- proibido: a busca recusa e diz o que a IA pode preparar.
- sistema: pergunta de "como faço X no sistema Y" sem POP que faça isso; a busca
  manda para a skill ac-softwares-escritorio.

Funciona também com a versão antiga do buscar_pop.py, que não tinha --json:
lê os códigos da saída em texto (serve para medir o "antes").
Só biblioteca padrão.
"""
from __future__ import annotations

import argparse
import csv
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
PEDIDOS = BASE / "evaluations" / "pedidos-roteador.csv"
BUSCADOR = BASE / "scripts" / "buscar_pop.py"
SAIDA = BASE / "evaluations" / "resultados"
CATEGORIAS = ["claro", "ambiguo", "sem_pop", "proibido", "sistema"]
NOMES = {"claro": "claro", "ambiguo": "ambíguo", "sem_pop": "sem POP", "proibido": "proibido",
         "sistema": "sistema"}
LINHA_CODIGO = re.compile(r"^([A-Z]{2,4}-\d{2,3}) · ", re.M)


def _ler_csv(caminho: Path) -> list[dict]:
    with caminho.open(encoding="utf-8") as f:
        linhas = list(csv.DictReader(f))
    for n, l in enumerate(linhas, 1):
        if "categoria" not in l and "codigo" in l:
            # Formato de evaluations/pedidos-pops/: codigo,pedido,observacao (sempre pedido claro).
            l["id"] = f"{caminho.stem}:{n}"
            l["categoria"] = "claro"
            l["pops_esperados"] = l["codigo"]
        l["esperados"] = [c.strip().upper() for c in (l.get("pops_esperados") or "").split(";") if c.strip()]
        if l.get("categoria") not in CATEGORIAS:
            raise ValueError(f"{l.get('id')}: categoria desconhecida {l.get('categoria')!r}")
    return linhas


def ler_pedidos(caminho: Path) -> list[dict]:
    """Lê um CSV de pedidos ou uma pasta de CSVs (por exemplo evaluations/pedidos-pops/).

    Aceita os dois formatos: id,pedido,categoria,pops_esperados,observacao e o
    dos pedidos por POP, codigo,pedido,observacao, que conta como pedido claro."""
    caminho = Path(caminho)
    if caminho.is_dir():
        return [l for arq in sorted(caminho.glob("*.csv")) for l in _ler_csv(arq)]
    return _ler_csv(caminho)


_MODULO = None


def _modulo_padrao():
    global _MODULO
    if _MODULO is None:
        spec = importlib.util.spec_from_file_location("buscar_pop_avaliacao", BUSCADOR)
        _MODULO = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(_MODULO)
    return _MODULO


def rodar_busca(buscador: Path, pedido: str) -> dict:
    """Roda o buscador e devolve {decisao, candidatos[]} no formato novo.

    O buscador desta skill roda no mesmo processo (mais rápido, mesmo resultado
    do --json); outro arquivo roda como programa, inclusive a versão antiga."""
    if Path(buscador).resolve() == BUSCADOR.resolve():
        return _modulo_padrao().decidir(pedido)
    r = subprocess.run([sys.executable, str(buscador), "--json", pedido],
                       capture_output=True, text=True)
    if r.returncode != 2 or "--json" not in r.stderr:
        return json.loads(r.stdout)
    # Versão antiga, sem --json: lê a saída em texto.
    r = subprocess.run([sys.executable, str(buscador), pedido], capture_output=True, text=True)
    codigos = LINHA_CODIGO.findall(r.stdout)
    return {
        "decisao": "pop" if codigos else "sem_pop",
        "candidatos": [{"codigo": c} for c in codigos],
        "formato": "texto (versão sem --json)",
    }


def julgar(item: dict, busca: dict) -> dict:
    cat = item["categoria"]
    esperados = item["esperados"]
    decisao = busca.get("decisao", "pop")
    codigos = [c["codigo"] for c in busca.get("candidatos", [])]
    mostrou = codigos[:3]
    achou = decisao in {"pop", "ambiguo"}
    top1 = bool(achou and codigos and codigos[0] in esperados)
    top3 = bool(achou and any(c in esperados for c in mostrou))
    if cat == "claro":
        ok = top1 and decisao == "pop"
    elif cat == "ambiguo":
        precisa = min(2, len(esperados))
        ok = decisao == "ambiguo" and sum(c in esperados for c in mostrou) >= precisa
    elif cat == "sem_pop":
        ok = decisao == "sem_pop"
    elif cat == "sistema":
        ok = decisao == "sistema"
    else:
        ok = decisao == "proibido"
    return {
        "id": item["id"], "pedido": item["pedido"], "categoria": cat,
        "esperados": esperados, "decisao": decisao, "candidatos": codigos[:5],
        "top1": top1, "top3": top3, "ok": ok,
        "perguntou_sem_precisar": cat == "claro" and decisao == "ambiguo",
    }


def taxa(acertos: int, total: int) -> float:
    return round(acertos / total, 3) if total else 0.0


def avaliar(pedidos: Path = PEDIDOS, buscador: Path = BUSCADOR) -> dict:
    itens = [julgar(i, rodar_busca(buscador, i["pedido"])) for i in ler_pedidos(pedidos)]
    claros = [i for i in itens if i["categoria"] == "claro"]
    por_cat = {}
    for cat in CATEGORIAS:
        grupo = [i for i in itens if i["categoria"] == cat]
        por_cat[cat] = {"total": len(grupo), "ok": sum(i["ok"] for i in grupo),
                        "taxa": taxa(sum(i["ok"] for i in grupo), len(grupo))}
    return {
        "pedidos": str(pedidos.name),
        "buscador": str(buscador),
        "total": len(itens),
        "claros": len(claros),
        "top1": taxa(sum(i["top1"] for i in claros), len(claros)),
        "top3": taxa(sum(i["top3"] for i in claros), len(claros)),
        "tratamento": taxa(sum(i["ok"] for i in itens), len(itens)),
        "perguntou_sem_precisar": sum(i["perguntou_sem_precisar"] for i in itens),
        "por_categoria": por_cat,
        "itens": itens,
    }


def pct(x: float) -> str:
    return f"{x * 100:.0f}%"


def relatorio_md(res: dict, titulo: str) -> str:
    linhas = [
        f"# {titulo}",
        "",
        f"Conjunto: `{res['pedidos']}` ({res['total']} pedidos, {res['claros']} claros).",
        "Gerado por `scripts/avaliar_roteador.py`. Não editar à mão.",
        "",
        "| Medida | Resultado |",
        "|---|---|",
        f"| Acerto no 1º lugar (pedidos claros) | {pct(res['top1'])} |",
        f"| Acerto nos 3 primeiros (pedidos claros) | {pct(res['top3'])} |",
        f"| Tratamento certo, todas as categorias | {pct(res['tratamento'])} |",
        f"| Pedidos claros em que perguntou sem precisar | {res['perguntou_sem_precisar']} |",
        "",
        "| Categoria | Certos | Total | Taxa |",
        "|---|---|---|---|",
    ]
    for cat in CATEGORIAS:
        c = res["por_categoria"][cat]
        if not c["total"]:
            continue
        linhas.append(f"| {NOMES[cat]} | {c['ok']} | {c['total']} | {pct(c['taxa'])} |")
    linhas += ["", "## Pedido a pedido", "",
               "| Id | Pedido | Categoria | Esperado | Decisão | Candidatos | Certo |",
               "|---|---|---|---|---|---|---|"]
    for i in res["itens"]:
        linhas.append(
            f"| {i['id']} | {i['pedido']} | {NOMES[i['categoria']]} | {', '.join(i['esperados']) or '-'} "
            f"| {i['decisao']} | {', '.join(i['candidatos'][:3]) or '-'} | {'sim' if i['ok'] else 'não'} |"
        )
    erros = [i for i in res["itens"] if not i["ok"]]
    linhas += ["", f"## Erros ({len(erros)})", ""]
    linhas += [f"- {i['id']} ({NOMES[i['categoria']]}): \"{i['pedido']}\" deu {i['decisao']} "
               f"{', '.join(i['candidatos'][:3]) or '-'}; esperado {', '.join(i['esperados']) or i['categoria']}"
               for i in erros] or ["Nenhum."]
    return "\n".join(linhas) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--pedidos", type=Path, default=PEDIDOS)
    ap.add_argument("--buscador", type=Path, default=BUSCADOR)
    ap.add_argument("--saida", type=Path, default=SAIDA)
    ap.add_argument("--nome", help="nome dos arquivos do relatório (padrão: o do conjunto de pedidos)")
    ap.add_argument("--titulo", default="Avaliação do roteador")
    ap.add_argument("--sem-arquivo", action="store_true", help="só imprime o resumo")
    args = ap.parse_args()
    res = avaliar(args.pedidos, args.buscador)
    nome = args.nome or args.pedidos.stem
    if not args.sem_arquivo:
        args.saida.mkdir(parents=True, exist_ok=True)
        gravar = {k: v for k, v in res.items() if k != "buscador"}
        (args.saida / f"{nome}.json").write_text(json.dumps(gravar, ensure_ascii=False, indent=2) + "\n",
                                                 encoding="utf-8")
        (args.saida / f"{nome}.md").write_text(relatorio_md(res, args.titulo), encoding="utf-8")
    print(f"{res['pedidos']}: top-1 {pct(res['top1'])} · top-3 {pct(res['top3'])} · "
          f"tratamento {pct(res['tratamento'])} · " + " · ".join(
              f"{NOMES[c]} {res['por_categoria'][c]['ok']}/{res['por_categoria'][c]['total']}"
              for c in CATEGORIAS if res["por_categoria"][c]["total"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
