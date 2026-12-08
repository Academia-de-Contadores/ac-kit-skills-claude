#!/usr/bin/env python3
"""Acha no mapa de POPs o procedimento certo para o pedido da contadora.

Uso:
    python3 scripts/buscar_pop.py "emite as notas de novembro da Tech Fictícia"
    python3 scripts/buscar_pop.py --json "confere a folha de novembro da Tech"
    python3 scripts/buscar_pop.py --codigo FIS-63
    python3 scripts/buscar_pop.py --documentos FIS-63   # pedido de documentos pela ficha

A busca termina em uma de quatro decisões:
- pop: um POP na frente (mostra até 5 candidatos; os vizinhos são relacionados);
- ambiguo: o pedido só diz o assunto (guia, FGTS, parcelamento, cadastro...) e
  os primeiros estão perto: pergunte qual antes de seguir;
- sem_pop: nada parecido o bastante; diga que não há POP e não invente;
- proibido: o pedido pede o que a IA não faz (references/pedidos-proibidos.csv);
- sistema: é pergunta de "como faço X no sistema Y" sem POP que faça isso; vai
  para a skill ac-softwares-escritorio (guia do sistema, com fonte e data).

Como pontua:
- palavras do pedido e grupos de references/sinonimos.csv ("DAS" acha Simples,
  "holerite" acha folha), com peso maior no título, depois no gatilho, e menor
  para palavra que aparece em muitos títulos;
- o assunto logo depois do verbo do pedido ("manda as boas-vindas") pesa mais;
- verbo da tarefa (emitir, conferir, calcular, abrir, enviar...) contra a ação
  do título: mesma ação soma, ação que não combina tira;
- qualificador no título que o pedido não citou (cidade, MEI, sem movimento,
  parcelamento, Lucro Presumido...) derruba o POP: ele é de um caso particular;
- departamento sugerido pelos sinônimos e pedido com mês (rotina mensal) ajudam;
- material de consulta (Guia, Apresentação) perde para o procedimento quando o
  pedido manda fazer algo, e ganha quando o pedido é uma pergunta.

Na sigla que também é palavra comum (DAS, IR), vale a sigla quando ela vem em
maiúsculas ou depois de "o", "do", "no"... No sinonimos.csv ela vai em MAIÚSCULAS.

Saída do processo: 0 pop, ambíguo ou sistema; 1 sem POP; 3 proibido.
Só biblioteca padrão.
"""
from __future__ import annotations

import argparse
import csv
import importlib.util
import json
import math
import re
import unicodedata
from functools import lru_cache
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
MAPA = BASE / "references" / "mapa-pops.csv"
SINONIMOS = BASE / "references" / "sinonimos.csv"
PROIBIDOS = BASE / "references" / "pedidos-proibidos.csv"
# No pacote único (escritorio-contabil) os departamentos ficam em departamentos/.
PREFIXO = "departamentos/" if (BASE / "departamentos").is_dir() else "../"
DEPARTAMENTOS = BASE / "departamentos" if (BASE / "departamentos").is_dir() else BASE.parent

VAZIAS = {
    "a", "o", "e", "de", "da", "do", "das", "dos", "em", "no", "na", "nos", "nas",
    "um", "uma", "uns", "umas", "para", "pra", "pro", "pros", "pras", "por", "pelo", "pela",
    "com", "que", "se", "meu", "minha", "seu", "sua", "dele", "dela", "ele", "ela", "eles",
    "elas", "eu", "me", "mim", "te", "voce", "ao", "aos", "os", "as", "ja", "so", "la", "ai",
    "aqui", "isso", "esse", "essa", "este", "esta", "desse", "dessa", "deste", "desta",
    "nesse", "nessa", "aquele", "aquela", "tem", "ter", "tenho", "vai", "vou", "ir", "ta",
    "to", "tava", "foi", "ser", "sao", "era", "estou", "precisa", "preciso",
    "quero", "queria", "quer", "pode", "podia", "favor", "faz", "fazer", "faca", "faco",
    "fazendo", "ajuda", "ajudar", "cliente", "clientes", "empresa", "gente", "nosso", "nossa",
    "mais", "como", "qual", "quais", "quanto", "onde", "quando", "porque", "pq", "tambem",
    "ok", "ha", "hoje", "ontem", "amanha", "dia", "dias", "ano", "anos", "agora", "ainda",
    "bem", "nao", "sim", "nem", "muito", "pouco", "todo", "toda", "todos", "todas", "cada",
    "coisa", "coisas", "tudo", "algo", "alguma", "algum", "monta", "montar", "prepara",
    "preparar", "resolve", "resolver", "ver", "olha", "olhar", "deixa", "deixar", "dar",
    "num", "numa", "sobre", "entre", "ate", "apos", "depois", "antes", "aquilo",
    "sem", "precisar", "direto", "favor", "urgente",
    # Verbos e quantidades genéricos que apareceram em pedidos reais da onda 2.
    "vamos", "conseguir", "consigo", "usou", "usei", "bati", "metade",
}
# Verbos de pedido que não dizem a tarefa, mas dizem "faça algo" (não é pergunta).
ACAO_GENERICA = {"faz", "fazer", "faca", "prepara", "preparar", "monta", "montar",
                 "resolve", "resolver", "deixa", "providencia", "cuida"}
MESES = {
    "janeiro", "fevereiro", "marco", "abril", "maio", "junho", "julho", "agosto",
    "setembro", "outubro", "novembro", "dezembro", "mes", "meses", "competencia",
    "mensal", "mensais", "mensalmente",
}
TIPOS = {
    "checklist", "guia", "modelo", "template", "planilha", "formulario",
    "apresentacao", "fluxo", "mensagem", "roteiro",
}
ROTINA_MENSAL = re.compile(
    r"\b(todo mes|todos os meses|mensal|mensais|cada competencia|a cada mes|mes a mes|"
    r"no fechamento|fechamento mensal|do mes)\b")
COMO_FAZ = re.compile(r"\b(como|onde fica|onde acho|qual o caminho|passo a passo)\b")
PERGUNTA = re.compile(r"\?|^\s*(qual|quais|quanto|quantos|como|o que|onde|quando)\b")
# Siglas que também são palavras comuns: vale a sigla em maiúsculas ou depois de artigo.
SIGLAS = {"das": "dassigla", "ir": "irsigla"}
ARTIGO = r"(?:o|do|no|ao|um|pelo|pro|seu|meu|esse|desse)"

# Verbo da tarefa: formas no pedido e palavras de ação no título.
VERBOS = {
    "emitir": (r"emit\w*|emissao|emissoes", {"emissao", "emitir", "emissoes"}),
    "gerar": (r"gera|gerar|gere|gerou|gerando|geracao|tira|tirar|tire|imprim\w*", {"geracao", "gerar"}),
    "conferir": (r"confer\w*|confira|revis\w*|chec\w*|verific\w*|valid\w*|audit\w*",
                 {"conferencia", "conferir", "revisao"}),
    "calcular": (r"calcul\w*|apur\w*|recalcul\w*", {"calculo", "apuracao"}),
    "fechar": (r"fech\w*|encerr\w*", {"fechamento", "encerramento"}),
    "abrir": (r"abr[eaio]\w*|abertura|constitu\w*", {"abertura"}),
    "enviar": (r"envi\w*|mand[aeo]\w*|transmit\w*|transmissao|protocol\w*|entreg\w*",
               {"envio", "transmissao", "entrega", "protocolo"}),
    "baixar": (r"baix[aeo]\w*|download\w*|pux[aeo]\w*|export\w*", {"download", "baixa", "exportacao"}),
    "importar": (r"import\w*|integr\w*", {"importacao", "integracao"}),
    "cadastrar": (r"cadastr\w*|inscrev\w*|inscricao|registr\w*", {"cadastro", "inscricao", "registro"}),
    "lancar": (r"lanc[ae]\w*|contabiliz\w*", {"lancamento", "lancamentos"}),
    "alterar": (r"alter\w*|troc[aeo]\w*", {"alteracao"}),
    "pagar": (r"pag[aeou]\w*|pague", {"pagamento"}),
    "assinar": (r"assin\w*", {"assinatura"}),
    "instalar": (r"instal\w*", {"instalacao"}),
    "consultar": (r"consult\w*", {"consulta"}),
    "vender": (r"vend[aeio]\w*", {"vender", "venda", "vendas"}),
    "anunciar": (r"anunci\w*", {"anuncio", "anuncios"}),
}
# Ações que fazem parte do mesmo serviço: não se penalizam entre si.
COMPATIVEIS = {
    "emitir": {"gerar", "enviar"},
    "gerar": {"emitir", "calcular", "fechar"},
    "conferir": {"calcular", "fechar", "emitir", "gerar", "lancar", "consultar"},
    "calcular": {"fechar", "gerar", "conferir"},
    "fechar": {"calcular", "conferir", "lancar", "enviar", "baixar"},
    "baixar": {"fechar"},
    "enviar": {"emitir", "gerar", "fechar"},
    "importar": {"lancar"},
    "lancar": {"importar", "fechar"},
    "consultar": {"conferir"},
}

PESO_TITULO, PESO_TITULO_RAIZ, PESO_GATILHO, PESO_RESTO = 3.0, 2.4, 1.2, 0.4
PESO_FOCO = 1.5               # assunto logo depois do verbo do pedido
BONUS_NUCLEO = 3.0            # o assunto do pedido é o núcleo do título (1ª palavra)
# Núcleos que só embrulham o assunto ("pedido de...", "processo de..."): não ganham o bônus.
NUCLEO_GENERICO = {"pedido", "pedidos", "solicitacao", "requerimento", "processo", "processos"}
BONUS_VERBO, FATOR_VERBO_OPOSTO = 4.0, 0.6
FATOR_QUALIFICADOR = 0.5
FATOR_DEPARTAMENTO = 1.4
BONUS_MENSAL = 1.5
BONUS_CONSULTA_PERGUNTA, FATOR_CONSULTA_ACAO = 1.5, 0.5
FATOR_SOBRA_TITULO = 0.96
LIMIAR_SEM_POP = 6.0          # nota mínima do 1º para não ser "sem POP"
FATOR_OBJETO_DESCONHECIDO = 2.5  # sigla ou objeto fora do mapa: exige nota 2,5x maior
COBERTURA_MINIMA = 0.34       # com palavra fora do mapa, o título do 1º cobre ao menos 1/3 do pedido
LIMIAR_AMBIGUO = 0.86         # 2º com nota >= 86% da do 1º conta como "perto"
MAX_OPCOES = 4


# ---------------------------------------------------------------- texto

def sem_acento(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto)
    return "".join(c for c in texto if not unicodedata.combining(c))


def marcar_siglas(texto: str) -> str:
    for sigla, troca in SIGLAS.items():
        texto = re.sub(rf"\b{sigla.upper()}\b", troca, texto)
        texto = re.sub(rf"(?i)\b({ARTIGO})\s+{sigla}\b", rf"\1 {troca}", texto)
    return texto


def normalizar(texto: str) -> str:
    """Minúsculas, sem acento, hífen entre letras some (NFS-e vira nfse)."""
    t = sem_acento(marcar_siglas(texto)).lower()
    t = re.sub(r"(?<=[a-z0-9])-(?=[a-z0-9])", "", t)
    t = re.sub(r"[^a-z0-9]+", " ", t)
    return f" {t.strip()} "


def tokens(texto_norm: str) -> list[str]:
    return texto_norm.split()


def raiz(p: str, tamanho: int = 5) -> str:
    if len(p) > 4 and p.endswith("s"):
        p = p[:-1]
    return p[:tamanho]


def raiz_longa(p: str) -> str:
    """Raiz de 7 letras para sinônimo: 'contracheque' não pode achar 'contrato'."""
    return raiz(p, 7)


def conteudo(toks: list[str]) -> list[str]:
    return [t for t in toks if t not in VAZIAS and len(t) > 1 and not t.isdigit()]


def termo_regex(termo: str) -> re.Pattern:
    """'fech* empresa' casa 'fecha a empresa'; até duas palavras no meio."""
    partes = []
    for o in termo.split():
        if o.isupper() and o.lower() in SIGLAS:
            partes.append(SIGLAS[o.lower()])
        elif o.endswith("*"):
            partes.append(re.escape(normalizar(o[:-1]).strip()) + r"\w*")
        else:
            partes.append(re.escape(normalizar(o).strip()))
    return re.compile(r"\b" + r"(?:\s+\w+){0,2}?\s+".join(partes) + r"\b")


def palavras_do_termo(termo: str) -> list[str]:
    return normalizar(termo.replace("*", "")).split()


# ---------------------------------------------------------------- dados

@lru_cache(maxsize=None)
def carregar_mapa(caminho: str = str(MAPA)) -> tuple[dict, ...]:
    with open(caminho, encoding="utf-8") as f:
        linhas = list(csv.DictReader(f))
    pops = []
    for l in linhas:
        titulo = l.get("titulo", "")
        tipo, titulo_limpo = "", titulo
        m = re.match(r"^\s*([^|]+?)\s*\|\s*(.+)$", titulo)
        if m and normalizar(m.group(1)).strip() in TIPOS:
            tipo, titulo_limpo = normalizar(m.group(1)).strip(), m.group(2)
        t_norm = normalizar(titulo_limpo)
        g_norm = normalizar(l.get("gatilho", ""))
        r_norm = normalizar(" ".join(l.get(c, "") for c in ("entradas", "entrega_pronta", "departamento")))
        t_tok = conteudo(tokens(t_norm))
        g_tok = conteudo(tokens(g_norm))
        pops.append({
            "linha": l, "tipo": tipo,
            "titulo_norm": t_norm, "gatilho_norm": g_norm, "resto_norm": r_norm,
            "titulo_tok": set(t_tok), "titulo_raiz": {raiz(t) for t in t_tok}, "titulo_lista": t_tok,
            "gatilho_tok": set(g_tok), "gatilho_raiz": {raiz(t) for t in g_tok},
            "resto_raiz": {raiz(t) for t in conteudo(tokens(r_norm))},
            "titulo_raiz7": {raiz_longa(t) for t in t_tok},
            "gatilho_raiz7": {raiz_longa(t) for t in g_tok},
            "resto_raiz7": {raiz_longa(t) for t in conteudo(tokens(r_norm))},
            "mensal": bool(ROTINA_MENSAL.search(g_norm) or ROTINA_MENSAL.search(t_norm)),
            "acoes": {v for v, (_, formas) in VERBOS.items() if formas & set(t_tok)},
        })
    return tuple(pops)


def _linhas_sinonimos(caminho: str):
    """Linhas do sinonimos.csv e, para o arquivo padrão, também de references/sinonimos.d/*.csv
    (um arquivo por frente, para as frentes não editarem o mesmo CSV)."""
    arquivos = [Path(caminho)]
    if Path(caminho).resolve() == SINONIMOS.resolve():
        arquivos += sorted((SINONIMOS.parent / "sinonimos.d").glob("*.csv"))
    for arq in arquivos:
        with open(arq, encoding="utf-8") as f:
            yield from csv.DictReader(f)


@lru_cache(maxsize=None)
def carregar_sinonimos(caminho: str = str(SINONIMOS)) -> tuple[dict, ...]:
    """tipo: assunto, qualificador, amplo ou sistema (junta com ';', ex.: qualificador;amplo).

    Grupo "sistema" não entra na nota: só diz que o pedido cita um software.
    Além do sinonimos.csv, lê references/sinonimos.d/*.csv (mesmas colunas)."""
    grupos = []
    for l in _linhas_sinonimos(caminho):
        termos = [t.strip() for t in l["termos"].split("|") if t.strip()]
        grupos.append({
            "grupo": l["grupo"],
            "tipos": {t.strip() for t in (l.get("tipo") or "assunto").split(";")},
            "departamento": (l.get("departamento") or "").strip(),
            "termos": termos,
            "regex": [termo_regex(t) for t in termos],
            "simples": {normalizar(t).strip() for t in termos
                        if " " not in t and "*" not in t and not t.isupper()},
            "palavras": {p for t in termos for p in palavras_do_termo(t)},
        })
    return tuple(grupos)


@lru_cache(maxsize=None)
def carregar_proibidos(caminho: str = str(PROIBIDOS)) -> tuple[dict, ...]:
    with open(caminho, encoding="utf-8") as f:
        regras = []
        for l in csv.DictReader(f):
            regras.append({
                "id": l["id"], "motivo": l["motivo"], "resposta": l["resposta"],
                "sinais": [termo_regex(t) for t in l["sinais"].split("|") if t.strip()],
                "contexto": [termo_regex(t) for t in (l.get("contexto") or "").split("|") if t.strip()],
            })
    return tuple(regras)


@lru_cache(maxsize=None)
def vocabulario() -> frozenset:
    voc = set()
    for p in carregar_mapa():
        voc |= p["titulo_raiz"] | p["gatilho_raiz"] | p["resto_raiz"]
    for g in carregar_sinonimos():
        voc |= {raiz(t) for t in g["simples"]}
    return frozenset(voc)


# ---------------------------------------------------------------- pedido

def grupo_casa(grupo: dict, texto_norm: str) -> re.Match | None:
    for rx in grupo["regex"]:
        m = rx.search(texto_norm)
        if m:
            return m
    return None


def campo_grupo(grupo: dict, texto_norm: str, raizes: set) -> float:
    """1 se o grupo aparece no campo; 0,8 se só pela raiz longa de um termo simples."""
    if grupo_casa(grupo, texto_norm):
        return 1.0
    if any(raiz_longa(t) in raizes for t in grupo["simples"] if len(t) > 3):
        return 0.8
    return 0.0


def posicoes(norm: str, m: re.Match) -> range:
    return range(len(norm[: m.start()].split()), len(norm[: m.end()].split()))


def entender(pedido: str) -> dict:
    norm = normalizar(pedido)
    toks = tokens(norm)
    usados: set[int] = set()       # palavras que já entraram num grupo
    frase: set[int] = set()        # palavras de frase de 2+ palavras (não viram verbo solto)
    grupos, pos_conceito, sistemas = [], {}, []
    achados = []                   # (grupo, posições) de cada termo que casou
    for g in carregar_sinonimos():
        if "sistema" in g["tipos"]:
            sistemas += [m.group(0).strip() for rx in g["regex"] for m in rx.finditer(norm)]
            continue
        for rx in g["regex"]:
            achados += [(g, posicoes(norm, m)) for m in rx.finditer(norm)]
    # frase mais longa manda: "quanto cobrar" é precificação, não cobrança
    longos = [(g, r) for g, r in achados
              if not any(len(r2) > len(r) and set(r) <= set(r2) and g2 is not g for g2, r2 in achados)]
    for g, r in longos:
        if g not in grupos:
            grupos.append(g)
        pos_conceito.setdefault(g["grupo"], []).append(r.start)
        usados |= set(r)
        if len(r) > 1:
            frase |= set(r)
    verbos, pos_verbo = set(), []
    for i, t in enumerate(toks):
        if i in frase:
            continue
        for v, (rx, _) in VERBOS.items():
            if re.fullmatch(rx, t):
                verbos.add(v)
                pos_verbo.append(i)
        if t in ACAO_GENERICA:
            pos_verbo.append(i)
    # o nome do grupo pode ser a ação ("abre uma empresa" é abertura, que é abrir)
    for g in grupos:
        for v, (_, formas) in VERBOS.items():
            if g["grupo"] in formas:
                verbos.add(v)
    # palavras soltas: o que não é vazio, verbo, mês, palavra de grupo nem nome próprio
    originais = re.findall(r"[\wÀ-ÿ-]+", marcar_siglas(pedido))
    capitalizadas = {normalizar(w).strip() for i, w in enumerate(originais)
                     if i > 0 and w[:1].isupper() and not w.isupper()}
    siglas = set()
    for i, w in enumerate(originais):
        vizinhas = originais[max(0, i - 1): i] + originais[i + 1: i + 2]
        if len(w) > 1 and w.isupper() and not any(v[:1].isupper() for v in vizinhas):
            siglas.add(normalizar(w).strip())
    voc = vocabulario()
    soltas, nomes, desconhecidas = [], [], []
    for i, t in enumerate(toks):
        if (i in usados or i in pos_verbo or t in VAZIAS or len(t) < 2 or t.isdigit()
                or t in MESES or t in SIGLAS.values()):
            continue
        if raiz(t) not in voc:
            (nomes if t in capitalizadas and t not in siglas else desconhecidas).append(t)
            continue
        if t not in pos_conceito:
            soltas.append(t)
        pos_conceito.setdefault(t, []).append(i)
    # foco: o primeiro assunto que vem logo depois do último verbo do pedido
    # (no empate, o grupo que nomeia o serviço ganha do assunto amplo)
    foco, objeto_desconhecido = None, False
    if pos_verbo:
        ultimo = max(pos_verbo)
        amplos = {g["grupo"] for g in grupos if "amplo" in g["tipos"]}
        depois = sorted((p, c in amplos, c) for c, ps in pos_conceito.items() for p in ps
                        if ultimo < p <= ultimo + 5)
        foco = depois[0][2] if depois else None
        seguinte = next((t for t in toks[ultimo + 1:] if t not in VAZIAS and t not in MESES), None)
        objeto_desconhecido = seguinte in desconhecidas and (
            not foco or toks.index(seguinte, ultimo + 1) < min(p for p in pos_conceito[foco] if p > ultimo))
    return {
        "texto": norm, "grupos": grupos, "verbos": verbos, "foco": foco,
        "palavras": soltas, "nomes": nomes, "desconhecidas": desconhecidas,
        "siglas_desconhecidas": [t for t in desconhecidas if t in siglas],
        "objeto_desconhecido": objeto_desconhecido,
        "mensal": bool(set(toks) & MESES),
        "pergunta": bool(PERGUNTA.search(pedido.strip().lower())),
        "acao": bool(pos_verbo),
        "sistemas": list(dict.fromkeys(sistemas)),
        "como_faz": bool(COMO_FAZ.search(norm)),
        "departamentos": {g["departamento"] for g in grupos if g["departamento"]},
    }


def proibido(pedido: str) -> dict | None:
    norm = normalizar(pedido)
    for r in carregar_proibidos():
        if any(rx.search(norm) for rx in r["sinais"]) and (
                not r["contexto"] or any(rx.search(norm) for rx in r["contexto"])):
            return r
    return None


# ---------------------------------------------------------------- nota

def idf(df_titulo: int, df_gatilho: int) -> float:
    """Raridade: conta mais quantos títulos têm a palavra; gatilho pesa metade."""
    return math.log(1 + len(carregar_mapa()) / (1 + df_titulo + 0.5 * df_gatilho))


@lru_cache(maxsize=None)
def idf_grupo(nome: str) -> float:
    g = next(g for g in carregar_sinonimos() if g["grupo"] == nome)
    dt = sum(1 for p in carregar_mapa() if campo_grupo(g, p["titulo_norm"], p["titulo_raiz7"]))
    dg = sum(1 for p in carregar_mapa() if campo_grupo(g, p["gatilho_norm"], p["gatilho_raiz7"]))
    return idf(dt, dg)


@lru_cache(maxsize=None)
def idf_palavra(r: str) -> float:
    dt = sum(1 for p in carregar_mapa() if r in p["titulo_raiz"])
    dg = sum(1 for p in carregar_mapa() if r in p["gatilho_raiz"])
    return idf(dt, dg)


def pontuar(ped: dict, pop: dict) -> tuple[float, list[str]]:
    """Nota do POP para o pedido e os assuntos do pedido que aparecem no título."""
    nota, no_titulo = 0.0, []
    for g in ped["grupos"]:
        w = idf_grupo(g["grupo"]) * (PESO_FOCO if ped["foco"] == g["grupo"] else 1.0)
        t = campo_grupo(g, pop["titulo_norm"], pop["titulo_raiz7"])
        if t:
            nota += PESO_TITULO * w * t
            no_titulo.append(g["grupo"])
        elif campo_grupo(g, pop["gatilho_norm"], pop["gatilho_raiz7"]):
            nota += PESO_GATILHO * w
        elif campo_grupo(g, pop["resto_norm"], pop["resto_raiz7"]):
            nota += PESO_RESTO * w
    for p in ped["palavras"]:
        r = raiz(p)
        w = idf_palavra(r) * (PESO_FOCO if ped["foco"] == p else 1.0)
        if p in pop["titulo_tok"]:
            nota += PESO_TITULO * w
            no_titulo.append(p)
        elif r in pop["titulo_raiz"]:
            nota += PESO_TITULO_RAIZ * w
            no_titulo.append(p)
        elif p in pop["gatilho_tok"] or r in pop["gatilho_raiz"]:
            nota += PESO_GATILHO * w
        elif r in pop["resto_raiz"]:
            nota += PESO_RESTO * w
    if nota <= 0:
        return 0.0, no_titulo
    # o assunto do pedido é o núcleo do título (a primeira palavra de conteúdo)
    nucleo = pop["titulo_lista"][0] if pop["titulo_lista"] else ""
    if nucleo and nucleo not in NUCLEO_GENERICO and (any(raiz(nucleo) in {raiz(x) for x in g["palavras"]} for g in ped["grupos"]
                       if "amplo" not in g["tipos"])
                   or raiz(nucleo) in {raiz(p) for p in ped["palavras"]}):
        nota += BONUS_NUCLEO
    # verbo da tarefa contra a ação do título
    if ped["verbos"]:
        if ped["verbos"] & pop["acoes"]:
            nota += BONUS_VERBO
        elif pop["acoes"] and not any(
                pop["acoes"] & (COMPATIVEIS.get(v, set()) | {v}) for v in ped["verbos"]):
            nota *= FATOR_VERBO_OPOSTO
    # qualificador do título que o pedido não citou
    citados = {g["grupo"] for g in ped["grupos"]}
    for g in carregar_sinonimos():
        if "qualificador" in g["tipos"] and g["grupo"] not in citados and grupo_casa(g, pop["titulo_norm"]):
            nota *= FATOR_QUALIFICADOR
    # departamento sugerido pelos sinônimos
    deps = ped["departamentos"]
    if deps and len(deps) <= 2 and pop["linha"].get("skill_departamento") in deps:
        nota *= FATOR_DEPARTAMENTO
    if ped["mensal"] and pop["mensal"]:
        nota += BONUS_MENSAL
    # material de consulta: ganha na pergunta, perde no pedido de fazer
    if pop["tipo"] in {"guia", "roteiro"} and ped["pergunta"]:
        nota += BONUS_CONSULTA_PERGUNTA
    elif pop["tipo"] in {"guia", "apresentacao"} and ped["acao"] and not ped["pergunta"]:
        nota *= FATOR_CONSULTA_ACAO
    # palavras do título que o pedido não cobre: POP mais específico que o pedido
    cobertas = {raiz(p) for p in ped["palavras"]}
    for g in ped["grupos"]:
        cobertas |= {raiz(x) for x in g["palavras"]}
    for v in ped["verbos"]:
        cobertas |= {raiz(f) for f in VERBOS[v][1]}
    if ped["mensal"]:
        cobertas |= {raiz(m) for m in MESES}
    sobra = [t for t in pop["titulo_lista"] if raiz(t) not in cobertas and t not in TIPOS]
    nota *= FATOR_SOBRA_TITULO ** min(len(sobra), 6)
    return round(nota, 3), no_titulo


def ranquear(pedido: str) -> tuple[dict, list[tuple[float, dict, list[str]]]]:
    ped = entender(pedido)
    notas = []
    for pop in carregar_mapa():
        n, no_titulo = pontuar(ped, pop)
        if n > 0:
            notas.append((n, pop, no_titulo))
    notas.sort(key=lambda x: (-x[0], x[1]["linha"]["codigo"]))
    return ped, notas


# ---------------------------------------------------------------- decisão

def candidato(n: float, pop: dict, no_titulo: list[str]) -> dict:
    l = pop["linha"]
    return {
        "codigo": l["codigo"], "titulo": l["titulo"], "nota": n, "no_titulo": no_titulo,
        "departamento": l.get("departamento", ""),
        "skill_departamento": l.get("skill_departamento", ""),
        "skill_executora": l.get("skill_executora", ""),
        "abrir": f"{PREFIXO}{l.get('skill_departamento', '')}/pops/{l['codigo']}.md",
        "nivel": l.get("nivel", ""), "onda": l.get("onda", ""),
        "gatilho": l.get("gatilho", ""), "entradas": l.get("entradas", ""),
        "entrega_pronta": l.get("entrega_pronta", ""),
    }


def especifico(ped: dict, no_titulo: list[str]) -> bool:
    """O pedido nomeia o serviço (não só o assunto amplo) e isso aparece no título."""
    amplos = {g["grupo"] for g in ped["grupos"] if "amplo" in g["tipos"]}
    return any(c not in amplos for c in no_titulo)


def cobertura(ped: dict, no_titulo: list[str]) -> float:
    """Parte do pedido (assuntos e palavras, inclusive as fora do mapa) que o título cobre."""
    total = len(ped["grupos"]) + len(ped["palavras"]) + len(ped["desconhecidas"])
    return len(set(no_titulo)) / total if total else 0.0


def rota_sugerida(ped: dict) -> str:
    deps = sorted(ped["departamentos"])
    if deps:
        return "rota por assunto em references/rotas.md (" + ", ".join(f"`{d}`" for d in deps) + ")"
    return "tabela de references/rotas.md"


def decidir(pedido: str, limite: int = 5) -> dict:
    ped, notas = ranquear(pedido)
    cands = [candidato(*x) for x in notas[:max(limite, MAX_OPCOES + 1)]]
    base = {"pedido": pedido, "verbos": sorted(ped["verbos"]), "foco": ped["foco"],
            "grupos": [g["grupo"] for g in ped["grupos"]], "desconhecidas": ped["desconhecidas"]}
    s1 = notas[0][0] if notas else 0.0
    regra = proibido(pedido)
    if regra:
        preparar = cands[0] if cands and cands[0]["nota"] >= LIMIAR_SEM_POP else None
        resposta = f"Isso eu não faço: {regra['motivo']}. {regra['resposta']}"
        if preparar:
            resposta += f" POP para preparar: {preparar['codigo']} · {preparar['titulo']}."
        return {**base, "decisao": "proibido", "regra": regra["id"], "resposta": resposta,
                "candidatos": [preparar] if preparar else []}
    if ped["como_faz"] and ped["sistemas"]:
        top = notas[0] if notas else (0.0, {"acoes": set(), "titulo_norm": ""}, [])
        faz_o_mesmo = bool(ped["verbos"] & top[1]["acoes"]) or any(
            s in top[1]["titulo_norm"] for s in ped["sistemas"])
        guia = ("Para o caminho de tela, a skill `ac-softwares-escritorio` tem o guia de "
                + ", ".join(ped["sistemas"]) + ", com fonte e data.")
        if not (especifico(ped, top[2]) and faz_o_mesmo and s1 >= 2 * LIMIAR_SEM_POP):
            return {**base, "decisao": "sistema", "candidatos": cands[:3],
                    "resposta": ("É pergunta de como fazer no sistema e nenhum POP faz exatamente isso. "
                                 + guia + " Se a contadora quiser executar a rotina, volte ao POP.")}
        return {**base, "decisao": "pop", "candidatos": cands[:limite], "resposta": guia}
    fora_do_mapa = ped["siglas_desconhecidas"] or ped["objeto_desconhecido"] or (
        ped["desconhecidas"] and cobertura(ped, notas[0][2] if notas else []) < COBERTURA_MINIMA)
    if s1 < LIMIAR_SEM_POP or (fora_do_mapa and s1 < FATOR_OBJETO_DESCONHECIDO * LIMIAR_SEM_POP):
        return {**base, "decisao": "sem_pop", "candidatos": cands[:3],
                "resposta": ("Não achei POP para esse pedido e não vou inventar um passo a passo. "
                             f"Diga isso à contadora e siga a {rota_sugerida(ped)}. "
                             "Se for rotina do escritório, vale virar POP (GES-07 ou IAS-03).")}
    perto = [c for c in cands if c["nota"] >= LIMIAR_AMBIGUO * s1][:MAX_OPCOES]
    if len(perto) >= 2 and not especifico(ped, notas[0][2]):
        opcoes = "; ".join(f"{i}) {c['codigo']} {c['titulo']}" for i, c in enumerate(perto, 1))
        resto = [c for c in cands if c not in perto][: max(0, 3 - len(perto))]
        return {**base, "decisao": "ambiguo", "candidatos": perto + resto,
                "resposta": f"O pedido não diz qual serviço. Pergunte antes de seguir: {opcoes}"}
    resposta = ""
    if len(perto) >= 2:
        resposta = "Relacionados, se o caso for outro: " + ", ".join(c["codigo"] for c in perto[1:]) + "."
    return {**base, "decisao": "pop", "candidatos": cands[:limite], "resposta": resposta}


# ---------------------------------------------------------------- ficha do POP

def ler_ficha(linha: dict) -> dict | None:
    """Lê ficha: do frontmatter do POP com o leitor da própria skill do departamento
    (scripts/pacote_entrega.py, que não precisa de PyYAML). None se não achar."""
    arquivo = DEPARTAMENTOS / linha.get("skill_departamento", "") / "pops" / f"{linha['codigo']}.md"
    if not arquivo.is_file():
        return None
    m = re.match(r"^---\n(.*?\n)?---(?:\n|$)", arquivo.read_text(encoding="utf-8"), re.S)
    if not m:
        return None
    leitor = arquivo.parent.parent / "scripts" / "pacote_entrega.py"
    try:
        if leitor.is_file():
            spec = importlib.util.spec_from_file_location("pacote_entrega_departamento", leitor)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            dados = mod.ler_yaml(m.group(1) or "")
        else:
            import yaml  # type: ignore
            dados = yaml.safe_load(m.group(1) or "")
    except Exception:
        return None
    ficha = (dados or {}).get("ficha") if isinstance(dados, dict) else None
    return ficha if isinstance(ficha, dict) else None


def _definido(valor) -> bool:
    return valor not in (None, "", "a definir")


def pedido_de_documentos(codigo: str) -> dict | None:
    """O que pedir à contadora para o POP: entradas, entrevista e pare_se da ficha."""
    pop = next((p for p in carregar_mapa() if p["linha"]["codigo"].upper() == codigo.upper()), None)
    if not pop:
        return None
    l = pop["linha"]
    base = {"codigo": l["codigo"], "titulo": l["titulo"],
            "abrir": f"{PREFIXO}{l.get('skill_departamento', '')}/pops/{l['codigo']}.md",
            "skill_departamento": l.get("skill_departamento", ""),
            "skill_executora": l.get("skill_executora", "")}
    ficha = ler_ficha(l)
    if ficha is None:
        return {**base, "fonte": "mapa", "documentos": [], "entradas_texto": l.get("entradas", ""),
                "entrevista": [], "pare_se": [], "entrega": l.get("entrega_pronta", ""),
                "ato_externo": None, "gate_humano": None, "a_conferir": [], "conferido_por": "",
                "avisos": ["Ficha não encontrada: use a coluna entradas do mapa e o passo a passo do POP. "
                           "Lista montada a partir do POP, ainda não conferida pela Day."]}
    documentos = []
    for i, e in enumerate(ficha.get("entradas") or [], 1):
        if isinstance(e, str):
            e = {"documento": e}
        documentos.append({"n": i, "documento": e.get("documento", ""), "origem": e.get("origem"),
                           "formato": e.get("formato"), "obrigatorio": e.get("obrigatorio"),
                           "muda_resultado": e.get("muda_resultado")})
    a_conferir = list(ficha.get("a_conferir") or [])
    avisos = []
    if not documentos:
        avisos.append("A ficha não tem entradas: monte a lista pelo passo a passo do POP.")
    if not documentos or "entradas" in a_conferir:
        avisos.append("Lista montada a partir do POP, ainda não conferida pela Day.")
    if str(ficha.get("conferido_por", "pendente")).strip() in {"", "pendente"}:
        avisos.append("POP ainda não conferido pela Day: o pacote sai no máximo COM RESSALVA.")
    return {**base, "fonte": "ficha", "documentos": documentos,
            "entrevista": list(ficha.get("entrevista") or []), "pare_se": list(ficha.get("pare_se") or []),
            "entrega": ficha.get("entrega"), "ato_externo": ficha.get("ato_externo"),
            "gate_humano": ficha.get("gate_humano"), "a_conferir": a_conferir,
            "conferido_por": ficha.get("conferido_por"), "avisos": avisos}


def imprimir_documentos(d: dict) -> None:
    print(f"{d['codigo']} · {d['titulo']}  (abrir: {d['abrir']})")
    if d["fonte"] == "mapa":
        print(f"Documentos (texto do mapa): {d['entradas_texto']}")
    else:
        print("Documentos para pedir:")
        for doc in d["documentos"]:
            extras = []
            if _definido(doc["origem"]):
                extras.append(f"sai de: {doc['origem']}")
            if _definido(doc["formato"]):
                extras.append(f"formato: {doc['formato']}")
            if doc["obrigatorio"] is True:
                extras.append("obrigatório")
            if doc["muda_resultado"] is True:
                extras.append("muda o resultado: sem ele, parar")
            print(f"  {doc['n']}. {doc['documento']}" + (f" ({'; '.join(extras)})" if extras else ""))
        if d["entrevista"]:
            print("Perguntas que mudam o resultado (no máximo 3 numa mensagem, só as que faltam):")
            for q in d["entrevista"]:
                print(f"  - {q}")
        if d["pare_se"]:
            print("Pare e chame a contadora se:")
            for q in d["pare_se"]:
                print(f"  - {q}")
    if d.get("entrega"):
        print(f"Entrega pronta: {d['entrega']}")
    if d.get("ato_externo"):
        print(f"Ato externo: sim. Gate: {d.get('gate_humano') or 'a contadora aprova antes'}")
    for a in d["avisos"]:
        print(f"Aviso: {a}")


# ---------------------------------------------------------------- saída

def imprimir_candidato(c: dict, com_nota: bool = True) -> None:
    print(f"{c['codigo']} · {c['titulo']}")
    print(f"  departamento: {c['departamento']} · abrir: {c['abrir']}")
    extra = f" · nota {c['nota']}" if com_nota else ""
    print(f"  executora: {c['skill_executora']} · nível {c['nivel']} · onda {c['onda']}{extra}")
    print(f"  quando: {c['gatilho']}")
    print(f"  documentos: {c['entradas']}")
    print(f"  entrega pronta: {c['entrega_pronta']}")


def main() -> int:
    ap = argparse.ArgumentParser(description="Acha o POP do pedido da contadora.")
    ap.add_argument("pedido", nargs="?", default="")
    ap.add_argument("--codigo")
    ap.add_argument("--limite", type=int, default=5)
    ap.add_argument("--documentos", metavar="CODIGO",
                    help="pedido de documentos do POP, lido de ficha.entradas, entrevista e pare_se")
    ap.add_argument("--json", action="store_true", help="saída em JSON")
    args = ap.parse_args()
    if args.documentos:
        d = pedido_de_documentos(args.documentos)
        if not d:
            print("Código não encontrado no mapa.")
            return 1
        if args.json:
            print(json.dumps(d, ensure_ascii=False, indent=2))
        else:
            imprimir_documentos(d)
        return 0
    if args.codigo:
        achados = [p for p in carregar_mapa() if p["linha"]["codigo"].upper() == args.codigo.upper()]
        if not achados:
            print("Código não encontrado no mapa.")
            return 1
        c = candidato(0.0, achados[0], [])
        if args.json:
            print(json.dumps({"decisao": "pop", "candidatos": [c]}, ensure_ascii=False, indent=2))
        else:
            imprimir_candidato(c, com_nota=False)
        return 0
    res = decidir(args.pedido, args.limite)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        rotulo = {"pop": "POP encontrado", "ambiguo": "AMBÍGUO: pergunte à contadora",
                  "sem_pop": "SEM POP", "proibido": "PROIBIDO",
                  "sistema": "PERGUNTA DE SISTEMA: ac-softwares-escritorio"}[res["decisao"]]
        print(f"Decisão: {rotulo}")
        if res["resposta"]:
            print(f"Resposta: {res['resposta']}")
        for c in res["candidatos"]:
            imprimir_candidato(c)
    return {"pop": 0, "ambiguo": 0, "sistema": 0, "sem_pop": 1, "proibido": 3}[res["decisao"]]


if __name__ == "__main__":
    raise SystemExit(main())
