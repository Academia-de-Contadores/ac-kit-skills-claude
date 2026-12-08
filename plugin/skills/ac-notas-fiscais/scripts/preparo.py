#!/usr/bin/env python3
"""Preparação guiada: o que conferir antes de executar um POP e como orientar a contadora.

Fonte canônica: escritorio/comum/preparo.py no ac-skills. Cada skill leva uma
cópia em scripts/preparo.py e o catálogo em references/preparacao.json, gerados
por scripts/sincronizar_comum.py. Não edite as cópias.

Cada POP lista em `ficha.preparo` os itens do catálogo que usa:

    preparo:
      - item: navegador
        para: "emitir as notas no Emissor Nacional"
      - item: dado
        para: "lista das notas do mês (tomador, serviço e valor)"
        modelo: "modelos/listagem-notas.exemplo.csv"

Uso:
    python3 scripts/preparo.py pops/FIS-63.md            # mensagem de preparação para a contadora
    python3 scripts/preparo.py pops/FIS-63.md --json     # a mesma lista em JSON
    python3 scripts/preparo.py --catalogo                # itens do catálogo

Só biblioteca padrão. Lê o POP com o leitor de YAML do pacote_entrega.py.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CHAVES_ITEM = ("item", "para", "modelo", "como_obter", "obrigatorio")
CAMPOS_CATALOGO = ("titulo", "para_que_serve", "como_conferir", "orientar", "se_nao_der")
# Itens que dependem de recurso do app (o resto depende de dado ou de login).
ACESSOS = ("uso_do_computador", "navegador", "drive", "pasta_escritorio", "pasta_downloads", "email")


def _achar(nome: str, subpastas: tuple[str, ...]) -> Path:
    for sub in subpastas:
        c = (AQUI / sub / nome).resolve()
        if c.is_file():
            return c
    raise FileNotFoundError(f"{nome} não encontrado perto de {AQUI}")


def carregar_catalogo(caminho: Path | None = None) -> dict:
    caminho = caminho or _achar("preparacao.json", (".", "../references", "../comum"))
    dados = json.loads(Path(caminho).read_text(encoding="utf-8"))
    if not isinstance(dados.get("itens"), dict) or not dados["itens"]:
        raise ValueError("preparacao.json sem itens")
    return dados


def _pacote():
    nome = "pacote_entrega"
    if nome in sys.modules:
        return sys.modules[nome]
    spec = importlib.util.spec_from_file_location(nome, _achar("pacote_entrega.py", (".",)))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[nome] = mod
    spec.loader.exec_module(mod)
    return mod


def _texto(v) -> bool:
    return isinstance(v, str) and bool(v.strip())


def validar_catalogo(catalogo: dict) -> list[str]:
    erros = []
    for chave, item in catalogo.get("itens", {}).items():
        for campo in CAMPOS_CATALOGO:
            valor = item.get(campo)
            if campo == "orientar":
                if not isinstance(valor, list) or not valor or not all(_texto(p) for p in valor):
                    erros.append(f"{chave}.orientar precisa ser lista de passos")
            elif not _texto(valor):
                erros.append(f"{chave}.{campo} vazio")
    return erros


def validar(preparo, pastas: list[Path] | None = None, nivel: str | None = None,
            catalogo: dict | None = None) -> list[str]:
    """Erros de `ficha.preparo` (vazia se estiver bom). Use None para 'ainda não preenchido'."""
    if preparo is None:
        return []
    catalogo = catalogo or carregar_catalogo()
    itens = catalogo["itens"]
    if not isinstance(preparo, list):
        return ["preparo precisa ser lista de itens (ou [] quando o POP não precisa de nada)"]
    erros = []
    if not preparo and nivel is not None and str(nivel) != "E0":
        erros.append(f"preparo vazio só vale para nível E0 (este é {nivel}); "
                     "liste pelo menos onde o pacote fica (pasta_escritorio)")
    for n, p in enumerate(preparo, 1):
        if not isinstance(p, dict):
            erros.append(f"preparo[{n}] precisa ser objeto com item e para")
            continue
        sobra = [k for k in p if k not in CHAVES_ITEM]
        if sobra:
            erros.append(f"preparo[{n}] tem chave fora do padrão: {', '.join(sobra)} (use {', '.join(CHAVES_ITEM)})")
        item = p.get("item")
        if item not in itens:
            erros.append(f"preparo[{n}].item '{item}' não está no catálogo ({', '.join(itens)})")
        if not _texto(p.get("para")):
            erros.append(f"preparo[{n}].para vazio: diga para que o item serve neste POP")
        if "obrigatorio" in p and not isinstance(p["obrigatorio"], bool):
            erros.append(f"preparo[{n}].obrigatorio precisa ser true ou false")
        modelo = p.get("modelo")
        if item == "dado" and not _texto(modelo) and not _texto(p.get("como_obter")):
            erros.append(f"preparo[{n}] é dado e precisa de modelo (arquivo de exemplo para preencher) "
                         "ou de como_obter (onde a contadora consegue o documento)")
        if "como_obter" in p and not _texto(p.get("como_obter")):
            erros.append(f"preparo[{n}].como_obter precisa ser texto")
        if modelo is not None:
            if not _texto(modelo):
                erros.append(f"preparo[{n}].modelo precisa ser caminho")
            elif pastas is not None and not any((pasta / modelo).is_file() for pasta in pastas):
                erros.append(f"preparo[{n}].modelo '{modelo}' não existe na skill do POP nem na executora")
    return erros


def montar(ficha: dict, catalogo: dict | None = None) -> list[dict]:
    """Lista de preparação do POP, juntando a ficha com os textos do catálogo."""
    catalogo = catalogo or carregar_catalogo()
    saida = []
    for p in ficha.get("preparo") or []:
        base = catalogo["itens"].get(p.get("item"), {})
        saida.append({
            "item": p.get("item"),
            "titulo": base.get("titulo", p.get("item")),
            "para": p.get("para"),
            "obrigatorio": p.get("obrigatorio", True),
            "acesso": p.get("item") in ACESSOS,
            "como_conferir": base.get("como_conferir"),
            "orientar": base.get("orientar", []),
            "modelo": p.get("modelo") or base.get("modelo"),
            "como_obter": p.get("como_obter"),
            "se_nao_der": base.get("se_nao_der"),
            "nunca": base.get("nunca"),
        })
    return saida


def mensagem(codigo: str, titulo: str, lista: list[dict], catalogo: dict | None = None) -> str:
    """Texto em Markdown: o roteiro que a skill segue e a orientação para a contadora."""
    catalogo = catalogo or carregar_catalogo()
    linhas = [f"# Preparação guiada: {codigo} {titulo}".rstrip(), ""]
    if not lista:
        linhas += ["Este POP não precisa de preparação: pode começar.", ""]
        return "\n".join(linhas)
    linhas += ["Confira cada item antes de começar. O que faltar, peça de uma vez só, na ordem abaixo.", ""]
    for n, it in enumerate(lista, 1):
        marca = "" if it["obrigatorio"] else " (opcional)"
        linhas.append(f"## {n}. {it['titulo']}{marca}")
        linhas.append(f"Para quê: {it['para']}")
        linhas.append(f"Como conferir: {it['como_conferir']}")
        linhas.append("Se faltar, diga à contadora:")
        linhas += [f"- {passo}" for passo in it["orientar"]]
        if it.get("modelo"):
            linhas.append(f"Modelo de exemplo para preencher: `{it['modelo']}`")
        if it.get("como_obter"):
            linhas.append(f"Onde conseguir: {it['como_obter']}")
        linhas.append(f"Se não der: {it['se_nao_der']}")
        if it.get("nunca"):
            linhas.append(f"Nunca: {it['nunca']}")
        linhas.append("")
    linhas.append("## Regras")
    linhas += [f"- {r}" for r in catalogo.get("regras", [])]
    linhas.append("")
    return "\n".join(linhas)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Preparação guiada de um POP")
    ap.add_argument("pop", nargs="?", help="caminho do pops/<CÓDIGO>.md")
    ap.add_argument("--json", action="store_true", help="imprime a lista em JSON")
    ap.add_argument("--catalogo", action="store_true", help="lista os itens do catálogo")
    args = ap.parse_args(argv)
    catalogo = carregar_catalogo()
    if args.catalogo:
        for chave, item in catalogo["itens"].items():
            print(f"{chave}: {item['titulo']} ({item['para_que_serve']})")
        return 0
    if not args.pop:
        ap.print_usage()
        return 2
    pop = _pacote().ler_pop(Path(args.pop))
    ficha = pop.get("ficha") or {}
    caminho = Path(args.pop).resolve()
    pastas = [caminho.parents[1]]
    if _texto(ficha.get("executora")):
        pastas.append(caminho.parents[2] / ficha["executora"])
    erros = validar(ficha.get("preparo"), pastas, pop.get("nivel"), catalogo)
    if ficha.get("preparo") is None:
        erros.append("o POP ainda não tem ficha.preparo")
    lista = montar(ficha, catalogo)
    if args.json:
        print(json.dumps({"codigo": pop.get("codigo"), "itens": lista, "erros": erros}, ensure_ascii=False, indent=2))
    else:
        print(mensagem(str(pop.get("codigo") or ""), str(pop.get("titulo") or ""), lista, catalogo))
        for e in erros:
            print(f"AVISO: {e}", file=sys.stderr)
    return 1 if erros else 0


if __name__ == "__main__":
    raise SystemExit(main())
