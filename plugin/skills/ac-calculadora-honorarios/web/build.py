#!/usr/bin/env python3
"""Monta calculadora-honorarios.html e calculadora-honorarios-fragmento.html a partir de src/.
Uso: python3 build.py <pasta-da-skill> <pasta-de-saida>
Os JSON de dados da skill são embutidos no JS (constantes PLAN, TAB, MANUAL)."""
import json, re, sys
from pathlib import Path

SKILL = Path(sys.argv[1]); OUT = Path(sys.argv[2]); SRC = Path(__file__).parent / "src"
ESCOPO = "#ac-calc-honorarios"

def prefixar(css: str) -> str:
    saida, i, n = [], 0, len(css)
    while i < n:
        j = css.find("{", i)
        if j < 0:
            saida.append(css[i:]); break
        sel = css[i:j].strip()
        d, k = 1, j + 1
        while d and k < n:
            d += (css[k] == "{") - (css[k] == "}"); k += 1
        corpo = css[j + 1:k - 1]
        if sel.startswith("@media"):
            saida.append(f"{sel}{{{prefixar(corpo)}}}")
        else:
            partes = []
            for s in sel.split(","):
                s = s.strip()
                partes.append(ESCOPO if s == "@self" else f"{ESCOPO} {s}")
            saida.append(",".join(partes) + "{" + corpo.strip() + "}")
        i = k
    return "\n".join(saida)

def js_com_dados() -> str:
    js = (SRC / "app.js").read_text(encoding="utf-8")
    dados = {
        "PLAN": SKILL / "dados" / "planilha-v2-2026.json",
        "TAB": SKILL / "dados" / "tabelas-area-membros-2026.json",
        "MANUAL": SKILL / "evaluations" / "exemplos" / "manual-v2.json",
    }
    for nome, caminho in dados.items():
        obj = json.loads(caminho.read_text(encoding="utf-8"))
        txt = json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
        js, c = re.subn(r"/\*%s_JSON\*/\{\}/\*END\*/" % nome, lambda m: txt, js)
        assert c == 1, nome
    return js

FONTES = "@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&family=Playfair+Display:ital,wght@0,600;0,700;1,600;1,700&display=swap');\n"

def fragmento() -> str:
    css = prefixar((SRC / "style.css").read_text(encoding="utf-8"))
    corpo = (SRC / "body.html").read_text(encoding="utf-8")
    js = js_com_dados()
    return (
        "<!-- Calculadora de Honorários | Academia de Contadores. Cole num bloco HTML personalizado do WordPress. -->\n"
        '<div id="ac-calc-honorarios">\n<style>\n' + FONTES + css + "\n</style>\n" + corpo + "\n<script>\n" + js + "\n</script>\n</div>\n"
    )

def pagina(frag: str) -> str:
    return (
        '<!DOCTYPE html>\n<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<meta name="robots" content="noindex,nofollow">\n'
        "<title>Calculadora de Honorários | Academia de Contadores</title>\n"
        '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
        "<style>html,body{margin:0;padding:0;background:#0f0c0d}</style>\n</head>\n<body>\n"
        + frag + "</body>\n</html>\n"
    )

OUT.mkdir(parents=True, exist_ok=True)
frag = fragmento()
(OUT / "calculadora-honorarios-fragmento.html").write_text(frag, encoding="utf-8")
(OUT / "calculadora-honorarios.html").write_text(pagina(frag), encoding="utf-8")
assert "—" not in frag, "travessão no texto"
print("ok", len(frag))
