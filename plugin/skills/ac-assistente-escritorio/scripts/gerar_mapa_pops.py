#!/usr/bin/env python3
"""Gera references/mapa-pops.csv a partir dos pops/<CÓDIGO>.md de todas as skills.

Lê a ficha de execução no frontmatter de cada POP (gatilho, entradas, entrega
e a_conferir). Campo listado em a_conferir sai no mapa com o prefixo
"(proposta, conferir com a Day)", como antes.

As colunas do fim (executora, meio_tipo, periodicidade, meses, dia_limite,
regimes, condicoes, ato_externo e passa_para) são para máquina: o
calendario_mes.py e a coleta de documentos leem delas, com a skill instalada e
sem o repositório. Listas saem separadas por ";" (meses "3;4", regimes
"simples;presumido"), ato_externo sai "true", "false" ou vazio, e campo sem
valor sai vazio. Elas não levam o prefixo de proposta.

Uso (na raiz do ac-skills):
    python3 skills/ac-assistente-escritorio/scripts/gerar_mapa_pops.py

Só biblioteca padrão: o YAML é lido pelo pacote_entrega.py (fonte em
escritorio/comum/ ou a cópia de uma skill vizinha). Rode de novo sempre que um
POP mudar.
"""
from __future__ import annotations

import csv
import importlib.util
import re
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[1]
SKILLS_ROOT = SKILL_DIR.parent
SAIDA = SKILL_DIR / "references" / "mapa-pops.csv"
CAMPOS = [
    "codigo", "titulo", "departamento", "skill_departamento", "skill_executora",
    "nivel", "onda", "gatilho", "entradas", "entrega_pronta", "status",
    # Para o calendário do mês e a coleta de documentos (sem prefixo de proposta).
    "executora", "meio_tipo", "periodicidade", "meses", "dia_limite", "regimes", "condicoes",
    "ato_externo", "passa_para",
]
PENDENTE = "a completar com a Day"
PROPOSTA = "(proposta, conferir com a Day)"


def _leitor_pacote():
    """Carrega o pacote_entrega.py (leitor de YAML sem dependências)."""
    candidatos = [SKILLS_ROOT.parent / "escritorio" / "comum" / "pacote_entrega.py"]
    candidatos += sorted(SKILLS_ROOT.glob("*/scripts/pacote_entrega.py"))
    for caminho in candidatos:
        if caminho.is_file():
            spec = importlib.util.spec_from_file_location("pacote_entrega_mapa", caminho)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            return mod
    raise SystemExit("pacote_entrega.py não encontrado (escritorio/comum/ ou skills/*/scripts/)")


def ler_frontmatter(texto: str) -> dict:
    pacote = _leitor_pacote()
    bruto, _ = pacote.separar_frontmatter(texto)
    if bruto is None:
        return {}
    dados = pacote.ler_yaml(bruto) or {}
    return dados if isinstance(dados, dict) else {}


def campo_ficha(ficha: dict, chave: str) -> str:
    """Texto do campo da ficha para o mapa, com o prefixo de proposta quando a conferir."""
    valor = ficha.get(chave)
    if chave == "entradas":
        valor = "; ".join(str(e.get("documento", "")) for e in valor or [] if isinstance(e, dict))
    texto = " ".join(str(valor or "").split())
    if not texto:
        return ""
    if chave in (ficha.get("a_conferir") or []):
        texto = f"{PROPOSTA} {texto}"
    return texto


def _lista(valor) -> str:
    if isinstance(valor, (list, tuple)):
        return ";".join(str(v).strip() for v in valor if v not in (None, "") and str(v).strip())
    return "" if valor in (None, "") else str(valor).strip()


def _sim_nao(valor) -> str:
    return "true" if valor is True else "false" if valor is False else ""


def colunas_maquina(ficha: dict) -> dict[str, str]:
    """As colunas que o calendário e a coleta de documentos leem, como texto."""
    aplica = ficha.get("aplica_a") if isinstance(ficha.get("aplica_a"), dict) else {}
    meio = ficha.get("meio") if isinstance(ficha.get("meio"), dict) else {}
    dia = aplica.get("dia_limite")
    return {
        "executora": _lista(ficha.get("executora")),
        "meio_tipo": _lista(meio.get("tipo")),
        "periodicidade": _lista(aplica.get("periodicidade")),
        "meses": _lista(aplica.get("meses")),
        "dia_limite": str(dia) if isinstance(dia, int) and not isinstance(dia, bool) else _lista(dia),
        "regimes": _lista(aplica.get("regimes")),
        "condicoes": _lista(aplica.get("condicoes")),
        "ato_externo": _sim_nao(ficha.get("ato_externo")),
        "passa_para": " ".join(str(ficha.get("passa_para") or "").split()),
    }


def coletar(skills_root: Path) -> list[dict[str, str]]:
    linhas = []
    for arquivo in sorted(skills_root.glob("*/pops/*.md")):
        if arquivo.name == "INDEX.md":
            continue
        texto = arquivo.read_text(encoding="utf-8")
        fm = ler_frontmatter(texto)
        if not fm.get("codigo"):
            continue
        ficha = fm.get("ficha") or {}
        titulo = re.sub(r"^POP \| ", "", str(fm.get("titulo", "")))
        linhas.append({
            "codigo": fm["codigo"],
            "titulo": titulo,
            "departamento": fm.get("departamento", ""),
            "skill_departamento": arquivo.parent.parent.name,
            "skill_executora": fm.get("skill_executora", ""),
            "nivel": fm.get("nivel", ""),
            "onda": fm.get("onda", ""),
            "gatilho": campo_ficha(ficha, "gatilho"),
            "entradas": campo_ficha(ficha, "entradas") or PENDENTE,
            "entrega_pronta": campo_ficha(ficha, "entrega") or PENDENTE,
            "status": fm.get("status", ""),
            **colunas_maquina(ficha),
        })
    return linhas


def main() -> int:
    linhas = coletar(SKILLS_ROOT)
    if not linhas:
        print("Nenhum POP encontrado em skills/*/pops/", file=sys.stderr)
        return 1
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    with SAIDA.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CAMPOS, lineterminator="\n")
        w.writeheader()
        w.writerows(linhas)
    sem_entradas = sum(1 for l in linhas if l["entradas"] == PENDENTE)
    sem_aplica = sum(1 for l in linhas if not l["periodicidade"])
    print(f"{len(linhas)} POPs gravados em {SAIDA.relative_to(SKILLS_ROOT.parent)}; "
          f"{sem_entradas} ainda sem lista de documentos; {sem_aplica} ainda sem aplica_a.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
