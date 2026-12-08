#!/usr/bin/env python3
"""Índice das entregas: uma linha de controle por pacote de entrega.

Percorre `Clientes/*/*/*/entrega.md` na pasta do escritório (cliente,
competência, POP), lê o frontmatter de cada pacote (pop, cliente, competência,
estado, gerado_em, reverificar_em, ressalvas e bloqueios), roda a validação do
scripts/pacote_entrega.py desta skill (cópia de escritorio/comum/) e diz se o
estado declarado bate com o estado validado.

Com --exemplos <repo>, indexa os pacotes de exemplo do ac-skills
(`skills/*/evaluations/pacotes-exemplo/*/entrega.md`).

A ficha do POP é procurada nas skills instaladas ao lado desta (ou em
departamentos/ no pacote único). Notion fica para depois.

Uso:
  python3 scripts/indice_entregas.py --raiz <pasta-do-escritório> [--csv indice.csv] [--md indice.md]
  python3 scripts/indice_entregas.py --exemplos <clone do ac-skills> [--csv ...] [--md ...] [--hoje AAAA-MM-DD]

Sem --csv e sem --md, imprime o índice em Markdown. Sai 1 se algum pacote
tiver erro de validação ou estado declarado melhor que o permitido. Só
biblioteca padrão.
"""
from __future__ import annotations

import argparse
import csv
import importlib.util
import io
import sys
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
BASE = AQUI.parent
# No pacote único (escritorio-contabil) as skills ficam em departamentos/.
SKILLS_AO_LADO = BASE / "departamentos" if (BASE / "departamentos").is_dir() else BASE.parent
COLUNAS = ["cliente", "competencia", "pop", "skill", "estado_declarado", "estado_validado", "bate", "valido",
           "gerado_em", "reverificar_em", "pop_conferido_por", "ressalvas", "bloqueios", "erros", "avisos",
           "pasta"]
ORDEM_ESTADOS = ("PRONTO", "COM RESSALVA", "BLOQUEADO")


def carregar_pacote():
    """O pacote_entrega.py desta skill (cópia de escritorio/comum/pacote_entrega.py)."""
    nome = "pacote_entrega_indice"
    if nome in sys.modules:
        return sys.modules[nome]
    caminho = AQUI / "pacote_entrega.py"
    if not caminho.is_file():
        raise SystemExit("scripts/pacote_entrega.py não encontrado ao lado deste script")
    spec = importlib.util.spec_from_file_location(nome, caminho)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[nome] = mod
    spec.loader.exec_module(mod)
    return mod


def pacotes_do_escritorio(raiz: Path) -> list[Path]:
    return sorted(p.parent for p in (Path(raiz) / "Clientes").glob("*/*/*/entrega.md"))


def pacotes_de_exemplo(repo: Path) -> list[Path]:
    return sorted(p.parent for p in (Path(repo) / "skills").glob("*/evaluations/pacotes-exemplo/*/entrega.md"))


def achar_pop(codigo: str, raizes: list[Path]) -> Path | None:
    for raiz in raizes:
        achados = sorted(Path(raiz).glob(f"*/pops/{codigo}.md"))
        if achados:
            return achados[0]
    return None


def comparar(declarado, permitido) -> str:
    if declarado not in ORDEM_ESTADOS:
        return "não: estado declarado inválido"
    if declarado == permitido:
        return "sim"
    if ORDEM_ESTADOS.index(declarado) < ORDEM_ESTADOS.index(permitido):
        return "não: declarado melhor que o permitido"
    return "não: declarado mais cauteloso"


def _lista(valor) -> list:
    return valor if isinstance(valor, list) else []


def linha_do_pacote(pasta: Path, raizes_pops: list[Path], base_rel: Path, hoje: date | None = None) -> dict:
    pacote = carregar_pacote()
    pasta = Path(pasta)
    try:
        rel = str(pasta.resolve().relative_to(Path(base_rel).resolve()))
    except ValueError:
        rel = pasta.name
    try:
        dados, _ = pacote.ler_entrega(pasta)
    except (pacote.ErroYaml, ValueError, OSError) as erro:
        return {**{c: "" for c in COLUNAS}, "pop": pasta.name, "estado_validado": "BLOQUEADO",
                "bate": "não: entrega.md ilegível", "valido": "não", "erros": 1, "avisos": 0,
                "ressalvas": 0, "bloqueios": 0, "pasta": rel, "_erros": [f"entrega.md ilegível: {erro}"]}
    codigo = str(dados.get("pop") or pasta.name)
    pop_file = achar_pop(codigo, raizes_pops)
    resultado = pacote.validar_pacote(pasta, pop_file, hoje)
    declarado = resultado["estado_declarado"]
    permitido = resultado["estado_permitido"]
    return {
        "cliente": str(dados.get("cliente") or ""),
        "competencia": str(dados.get("competencia") or ""),
        "pop": codigo,
        "skill": str(dados.get("skill") or ""),
        "estado_declarado": str(declarado or ""),
        "estado_validado": permitido,
        "bate": comparar(declarado, permitido),
        "valido": "sim" if resultado["ok"] else "não",
        "gerado_em": str(dados.get("gerado_em") or ""),
        "reverificar_em": str(dados.get("reverificar_em") or ""),
        "pop_conferido_por": str(dados.get("pop_conferido_por") or ""),
        "ressalvas": len(_lista(dados.get("ressalvas"))),
        "bloqueios": len(_lista(dados.get("bloqueios"))),
        "erros": len(resultado["erros"]),
        "avisos": len(resultado["avisos"]),
        "pasta": rel,
        "_erros": list(resultado["erros"]),
        "_ficha": str(pop_file.name) if pop_file else "",
    }


def indexar(pastas: list[Path], raizes_pops: list[Path], base_rel: Path, hoje: date | None = None) -> list[dict]:
    linhas = [linha_do_pacote(p, raizes_pops, base_rel, hoje) for p in pastas]
    return sorted(linhas, key=lambda l: (l["cliente"], l["competencia"], l["pop"]))


def texto_csv(linhas: list[dict]) -> str:
    saida = io.StringIO()
    w = csv.DictWriter(saida, fieldnames=COLUNAS, lineterminator="\n", extrasaction="ignore")
    w.writeheader()
    w.writerows(linhas)
    return saida.getvalue()


def _celula(texto) -> str:
    return str(texto).replace("|", "/").replace("\n", " ")


def markdown(linhas: list[dict], origem: str, hoje: date | None) -> str:
    contagem = {e: sum(1 for l in linhas if l["estado_validado"] == e) for e in ORDEM_ESTADOS}
    nao_batem = [l for l in linhas if l["bate"] != "sim"]
    invalidos = [l for l in linhas if l["valido"] != "sim"]
    partes = [
        "# Índice das entregas",
        "",
        f"Gerado por `scripts/indice_entregas.py` (skill ac-assistente-escritorio) a partir {origem}. "
        f"Validado com a data {(hoje or date.today()).isoformat()}.",
        "",
        f"- Pacotes: **{len(linhas)}** (PRONTO {contagem['PRONTO']}, COM RESSALVA {contagem['COM RESSALVA']}, "
        f"BLOQUEADO {contagem['BLOQUEADO']}, pelo estado validado).",
        f"- Estado declarado diferente do validado: {len(nao_batem)}.",
        f"- Com erro de validação: {len(invalidos)}.",
        "",
    ]
    if linhas:
        partes += ["| Cliente | Competência | POP | Skill | Declarado | Validado | Bate | Válido | Ressalvas | "
                   "Bloqueios | Reverificar em | Pasta |",
                   "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for l in linhas:
            partes.append("| " + " | ".join(_celula(x) for x in (
                l["cliente"], l["competencia"], l["pop"], l["skill"], l["estado_declarado"],
                l["estado_validado"], l["bate"], l["valido"], l["ressalvas"], l["bloqueios"],
                l["reverificar_em"] or "-", l["pasta"])) + " |")
    else:
        partes.append("Nenhum pacote encontrado.")
    if invalidos:
        partes += ["", "## Erros de validação", ""]
        for l in invalidos:
            partes += [f"- {l['pasta']}: " + "; ".join(l.get("_erros") or ["erro"])]
    partes += [
        "",
        "## Como ler",
        "",
        "- **Validado** é o melhor estado que o `pacote_entrega.py validar` permite. Ninguém declara estado melhor.",
        "- **Bate** diz se o estado escrito no `entrega.md` é o mesmo do validado. Declarado mais cauteloso é "
        "permitido, mas vale olhar o motivo.",
        "- POP com `pop_conferido_por: pendente` sai no máximo COM RESSALVA.",
        "",
    ]
    return "\n".join(partes)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Índice das entregas: uma linha por pacote de entrega.")
    origem = ap.add_mutually_exclusive_group(required=True)
    origem.add_argument("--raiz", type=Path, help="pasta do escritório (onde fica Clientes/)")
    origem.add_argument("--exemplos", type=Path, help="clone do ac-skills: indexa os pacotes de exemplo")
    ap.add_argument("--csv", type=Path, help="grava o índice em CSV neste arquivo")
    ap.add_argument("--md", type=Path, help="grava o índice em Markdown neste arquivo")
    ap.add_argument("--hoje", help="AAAA-MM-DD usada na validação (padrão: hoje)")
    args = ap.parse_args(argv)
    hoje = None
    if args.hoje:
        try:
            hoje = date.fromisoformat(args.hoje)
        except ValueError:
            ap.error("--hoje precisa ser AAAA-MM-DD")
    if args.exemplos:
        repo = args.exemplos
        if not (repo / "skills").is_dir():
            ap.error(f"{repo} não parece um clone do ac-skills (falta skills/)")
        pastas = pacotes_de_exemplo(repo)
        linhas = indexar(pastas, [repo / "skills"], repo, hoje)
        descricao = "dos pacotes de exemplo do ac-skills (`skills/*/evaluations/pacotes-exemplo/`)"
    else:
        if not (args.raiz / "Clientes").is_dir():
            ap.error(f"{args.raiz} não tem a pasta Clientes/")
        pastas = pacotes_do_escritorio(args.raiz)
        linhas = indexar(pastas, [SKILLS_AO_LADO], args.raiz, hoje)
        descricao = "dos `Clientes/*/*/*/entrega.md` da pasta do escritório"
    texto = markdown(linhas, descricao, hoje)
    if args.csv:
        args.csv.write_text(texto_csv(linhas), encoding="utf-8")
    if args.md:
        args.md.write_text(texto, encoding="utf-8")
    if args.csv or args.md:
        print(f"{len(linhas)} pacotes indexados; "
              f"{sum(1 for l in linhas if l['bate'] != 'sim')} com estado que não bate; "
              f"{sum(1 for l in linhas if l['valido'] != 'sim')} com erro de validação.")
    else:
        sys.stdout.write(texto)
    ruim = any(l["valido"] != "sim" or l["bate"].startswith("não: declarado melhor") for l in linhas)
    return 1 if ruim else 0


if __name__ == "__main__":
    raise SystemExit(main())
