#!/usr/bin/env python3
"""Pacote de entrega do escritório: cria a pasta, registra entradas e valida.

Fonte canônica: escritorio/comum/pacote_entrega.py no ac-skills. Cada skill de
departamento leva uma cópia idêntica em scripts/pacote_entrega.py, gerada por
scripts/sincronizar_comum.py. Não edite a cópia: edite a fonte e sincronize.

Uso:
  python3 scripts/pacote_entrega.py novo --raiz <pasta-do-escritorio> \\
      --cliente "Tech Fictícia Ltda" --competencia 2026-11 --pop DP-11 [--skill ac-dp]
  python3 scripts/pacote_entrega.py hash <arquivo> [<arquivo>...]
  python3 scripts/pacote_entrega.py registrar-entrada <pasta-do-pacote> <arquivo> \\
      [--documento "nome do documento na ficha"] [--so-hash]
  python3 scripts/pacote_entrega.py validar <pasta-do-pacote> [--pop-file <POP.md>] [--hoje AAAA-MM-DD]

O pacote fica em <raiz>/Clientes/<cliente>/<AAAA-MM>/<CÓDIGO-POP>/, na pasta do
escritório da contadora (nunca no GitHub), com entrega.md, entradas/ e os
arquivos produzidos.

`validar` imprime JSON {ok, estado_declarado, estado_permitido, erros, avisos,
motivos} e sai 0 (ok) ou 1. Ele calcula o melhor estado permitido e falha se o
estado declarado no entrega.md for melhor que esse.

Só biblioteca padrão. Usa PyYAML se estiver instalado; senão, um leitor mínimo
do subconjunto de YAML que a ficha do POP e o entrega.md usam.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
from datetime import date, datetime
from pathlib import Path

ESTADOS = ("PRONTO", "COM RESSALVA", "BLOQUEADO")  # do melhor para o pior
SECOES = (
    "Entradas",
    "O que foi produzido",
    "Conferências",
    "Fontes",
    "Pendências e lacunas",
    "Para a contadora decidir",
    "Estado final",
)
CHAVES_ENTREGA = (
    "pop", "pop_conferido_por", "skill", "cliente", "competencia", "gerado_em",
    "estado", "entradas", "produzidos", "fontes", "reverificar_em", "ressalvas", "bloqueios",
)
LACUNA = "LACUNA DE FONTE OFICIAL"
PENDENTE = "pendente"
RE_FONTE_ID = re.compile(r"^[a-z][a-z0-9_-]*:[A-Za-z0-9][A-Za-z0-9._-]*$")
RE_COMPETENCIA = re.compile(r"^\d{4}-(0[1-9]|1[0-2])$")
RE_DATA = re.compile(r"^\d{4}-\d{2}-\d{2}$")
RE_SHA256 = re.compile(r"^[0-9a-f]{64}$")


# ---------------------------------------------------------------------------
# YAML: leitor mínimo e escritor do subconjunto usado aqui
# ---------------------------------------------------------------------------

class ErroYaml(ValueError):
    """YAML fora do subconjunto que o leitor mínimo entende."""


_PLANO = re.compile(r"^[A-Za-z][A-Za-z0-9_.-]*$")
_RESERVADAS = {"null", "true", "false", "yes", "no", "on", "off", "y", "n", "~"}
_CHAVE = re.compile(r"""^(?P<chave>"[^"]*"|'[^']*'|[^\s"'#\[\]{}:-][^:#]*?|-[^\s:#][^:#]*?)\s*:(?:\s+(?P<resto>.*)|)$""")


def _normalizar(valor):
    if isinstance(valor, datetime):
        return valor.isoformat()
    if isinstance(valor, date):
        return valor.isoformat()
    if isinstance(valor, dict):
        return {str(k): _normalizar(v) for k, v in valor.items()}
    if isinstance(valor, list):
        return [_normalizar(v) for v in valor]
    return valor


def _aspas_duplas(texto: str, n: int) -> tuple[str, str]:
    """Lê uma string entre aspas duplas no início de `texto`; devolve (valor, resto)."""
    i = 1
    while i < len(texto):
        c = texto[i]
        if c == "\\":
            i += 2
            continue
        if c == '"':
            bruto = texto[1:i]
            extras = {"\\0": "\\u0000", "\\a": "\\u0007", "\\e": "\\u001b", "\\ ": " ",
                      "\\N": "\\u0085", "\\_": "\\u00a0", "\\v": "\\u000b"}
            for antigo, novo in extras.items():
                bruto = bruto.replace(antigo, novo)
            try:
                return json.loads('"' + bruto + '"'), texto[i + 1:]
            except json.JSONDecodeError as erro:
                raise ErroYaml(f"linha {n}: escape inválido entre aspas") from erro
        i += 1
    raise ErroYaml(f"linha {n}: aspas duplas sem fechar (texto em várias linhas não é aceito)")


def _aspas_simples(texto: str, n: int) -> tuple[str, str]:
    i = 1
    partes = []
    while i < len(texto):
        c = texto[i]
        if c == "'":
            if i + 1 < len(texto) and texto[i + 1] == "'":
                partes.append("'")
                i += 2
                continue
            return "".join(partes), texto[i + 1:]
        partes.append(c)
        i += 1
    raise ErroYaml(f"linha {n}: aspas simples sem fechar")


def _sobra_ok(resto: str) -> bool:
    resto = resto.strip()
    return not resto or resto.startswith("#")


def _dividir_fluxo(miolo: str, n: int) -> list[str]:
    itens, atual, nivel, aspas = [], [], 0, None
    i = 0
    while i < len(miolo):
        c = miolo[i]
        if aspas:
            atual.append(c)
            if c == "\\" and aspas == '"' and i + 1 < len(miolo):
                atual.append(miolo[i + 1])
                i += 2
                continue
            if c == aspas:
                aspas = None
        elif c in "\"'":
            aspas = c
            atual.append(c)
        elif c in "[{":
            nivel += 1
            atual.append(c)
        elif c in "]}":
            nivel -= 1
            atual.append(c)
        elif c == "," and nivel == 0:
            itens.append("".join(atual).strip())
            atual = []
        else:
            atual.append(c)
        i += 1
    if aspas or nivel:
        raise ErroYaml(f"linha {n}: lista entre colchetes mal fechada")
    if "".join(atual).strip():
        itens.append("".join(atual).strip())
    return itens


def _escalar(texto: str, n: int):
    t = texto.strip()
    if not t or t.startswith("#"):
        return None
    if t[0] == '"':
        valor, resto = _aspas_duplas(t, n)
        if not _sobra_ok(resto):
            raise ErroYaml(f"linha {n}: texto depois das aspas")
        return valor
    if t[0] == "'":
        valor, resto = _aspas_simples(t, n)
        if not _sobra_ok(resto):
            raise ErroYaml(f"linha {n}: texto depois das aspas")
        return valor
    if t[0] == "[":
        fim = t.rfind("]")
        if fim == -1 or not _sobra_ok(t[fim + 1:]):
            raise ErroYaml(f"linha {n}: lista entre colchetes mal fechada")
        return [_escalar(item, n) for item in _dividir_fluxo(t[1:fim], n)]
    if t[0] == "{":
        if re.fullmatch(r"\{\s*\}(\s+#.*)?", t):
            return {}
        raise ErroYaml(f"linha {n}: mapa entre chaves só vazio ({{}})")
    if t[0] in "|>":
        raise ErroYaml(f"linha {n}: bloco | ou > não é aceito; use texto entre aspas")
    t = re.split(r"\s+#", t, maxsplit=1)[0].strip()
    baixo = t.lower()
    if baixo in ("null", "~"):
        return None
    if baixo == "true":
        return True
    if baixo == "false":
        return False
    if re.fullmatch(r"[-+]?\d+", t):
        return int(t)
    if re.fullmatch(r"[-+]?\d+\.\d+", t):
        return float(t)
    return t


def _linhas(texto: str) -> list[list]:
    saida = []
    for n, linha in enumerate(texto.split("\n"), 1):
        conteudo = linha.strip()
        if not conteudo or conteudo.startswith("#"):
            continue
        recuo = len(linha) - len(linha.lstrip(" "))
        if linha[recuo:recuo + 1] == "\t":
            raise ErroYaml(f"linha {n}: tabulação no recuo")
        saida.append([recuo, conteudo.rstrip(), n])
    return saida


def _eh_lista(conteudo: str) -> bool:
    return conteudo == "-" or conteudo.startswith("- ")


def _bloco(linhas, i, recuo):
    if _eh_lista(linhas[i][1]):
        return _lista(linhas, i, recuo)
    return _mapa(linhas, i, recuo)


def _filho(linhas, i, recuo):
    if i < len(linhas) and (linhas[i][0] > recuo or (linhas[i][0] == recuo and _eh_lista(linhas[i][1]))):
        return _bloco(linhas, i, linhas[i][0])
    return None, i


def _mapa(linhas, i, recuo):
    dados = {}
    while i < len(linhas):
        r, conteudo, n = linhas[i]
        if r < recuo or (r == recuo and _eh_lista(conteudo)):
            break
        if r > recuo:
            raise ErroYaml(f"linha {n}: recuo inesperado")
        m = _CHAVE.match(conteudo)
        if not m:
            raise ErroYaml(f"linha {n}: esperava 'chave: valor'")
        chave = m.group("chave").strip()
        if chave[0] in "\"'":
            chave = chave[1:-1]
        if chave in dados:
            raise ErroYaml(f"linha {n}: chave repetida '{chave}'")
        resto = m.group("resto")
        i += 1
        if resto is None or not resto.strip() or resto.strip().startswith("#"):
            dados[chave], i = _filho(linhas, i, recuo)
        else:
            dados[chave] = _escalar(resto, n)
    return dados, i


def _lista(linhas, i, recuo):
    itens = []
    while i < len(linhas):
        r, conteudo, n = linhas[i]
        if r != recuo or not _eh_lista(conteudo):
            if r > recuo:
                raise ErroYaml(f"linha {n}: recuo inesperado")
            break
        resto = conteudo[1:].strip()
        if not resto:
            valor, i = _filho(linhas, i + 1, recuo)
        elif resto[0] not in "\"'[{" and _CHAVE.match(resto):
            coluna = recuo + len(conteudo) - len(resto)
            linhas[i] = [coluna, resto, n]
            valor, i = _mapa(linhas, i, coluna)
        else:
            valor, i = _escalar(resto, n), i + 1
        itens.append(valor)
    return itens, i


def ler_yaml_minimo(texto: str):
    """Lê o subconjunto de YAML usado na ficha e no entrega.md (sem PyYAML)."""
    linhas = _linhas(texto)
    if not linhas:
        return None
    valor, i = _bloco(linhas, 0, linhas[0][0])
    if i != len(linhas):
        raise ErroYaml(f"linha {linhas[i][2]}: não entendi esta linha")
    return valor


def ler_yaml(texto: str):
    """Lê YAML com PyYAML se houver; senão, com o leitor mínimo. Datas viram texto ISO."""
    try:
        import yaml  # type: ignore
    except ImportError:
        return ler_yaml_minimo(texto)
    try:
        return _normalizar(yaml.safe_load(texto))
    except yaml.YAMLError as erro:
        raise ErroYaml(str(erro)) from erro


def _escalar_yaml(valor) -> str:
    if valor is None:
        return "null"
    if valor is True:
        return "true"
    if valor is False:
        return "false"
    if isinstance(valor, (int, float)):
        return str(valor)
    texto = str(valor)
    if _PLANO.match(texto) and texto.lower() not in _RESERVADAS:
        return texto
    return json.dumps(texto, ensure_ascii=False)


def _lista_plana(valor) -> bool:
    return isinstance(valor, list) and all(
        not isinstance(x, (dict, list)) and (x is None or isinstance(x, bool) or isinstance(x, (int, float))
                                             or (_PLANO.match(str(x)) and str(x).lower() not in _RESERVADAS))
        for x in valor
    )


def _em_linha(valor) -> str:
    if isinstance(valor, dict):
        return "{}"
    if isinstance(valor, list):
        return "[" + ", ".join(_escalar_yaml(x) for x in valor) + "]"
    return _escalar_yaml(valor)


def _emitir(valor, recuo: int) -> list[str]:
    pad = " " * recuo
    linhas: list[str] = []
    if isinstance(valor, dict):
        for chave, v in valor.items():
            if (isinstance(v, dict) and v) or (isinstance(v, list) and v and not _lista_plana(v)):
                linhas.append(f"{pad}{chave}:")
                linhas.extend(_emitir(v, recuo + 2))
            else:
                linhas.append(f"{pad}{chave}: {_em_linha(v)}")
    elif isinstance(valor, list):
        for item in valor:
            if isinstance(item, dict) and item:
                sub = _emitir(item, recuo + 2)
                sub[0] = pad + "- " + sub[0][recuo + 2:]
                linhas.extend(sub)
            elif isinstance(item, list) and item and not _lista_plana(item):
                raise ErroYaml("lista dentro de lista não é aceita")
            else:
                linhas.append(f"{pad}- {_em_linha(item)}")
    else:
        linhas.append(pad + _em_linha(valor))
    return linhas


def escrever_yaml(dados: dict, recuo: int = 0) -> str:
    """Escreve dados no mesmo estilo da ficha: chaves na ordem, textos entre aspas."""
    return "\n".join(_emitir(dados, recuo)) + "\n"


def separar_frontmatter(texto: str) -> tuple[str | None, str]:
    """Devolve (yaml do frontmatter, corpo). Sem frontmatter: (None, texto)."""
    m = re.match(r"^---\n(.*?\n)?---(?:\n|$)", texto, re.S)
    if not m:
        return None, texto
    return m.group(1) or "", texto[m.end():]


# ---------------------------------------------------------------------------
# Ficha do POP
# ---------------------------------------------------------------------------

def ler_pop(caminho: Path) -> dict:
    """Lê o frontmatter de um POP (com a ficha). Devolve {} se não houver."""
    bruto, _ = separar_frontmatter(Path(caminho).read_text(encoding="utf-8"))
    if bruto is None:
        return {}
    dados = ler_yaml(bruto) or {}
    return dados if isinstance(dados, dict) else {}


def achar_pop(codigo: str) -> Path | None:
    """Procura pops/<CÓDIGO>.md na skill deste script e nas vizinhas."""
    aqui = Path(__file__).resolve()
    candidatos = [aqui.parents[1] / "pops" / f"{codigo}.md"]
    if len(aqui.parents) > 2:
        candidatos += sorted(aqui.parents[2].glob(f"*/pops/{codigo}.md"))
        candidatos += sorted(aqui.parents[2].glob(f"skills/*/pops/{codigo}.md"))
    for c in candidatos:
        if c.is_file():
            return c
    return None


def _norm(texto) -> str:
    return " ".join(str(texto or "").lower().split())


def _data(valor) -> date | None:
    if valor in (None, ""):
        return None
    texto = str(valor).strip()
    if not RE_DATA.match(texto):
        raise ValueError(texto)
    return date.fromisoformat(texto)


# ---------------------------------------------------------------------------
# Comandos
# ---------------------------------------------------------------------------

def sha256_arquivo(caminho: Path) -> str:
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 16), b""):
            h.update(bloco)
    return h.hexdigest()


def _nome_pasta(texto: str) -> str:
    limpo = re.sub(r'[\\/:*?"<>|\x00-\x1f]', " ", texto)
    limpo = " ".join(limpo.split()).strip(" .")
    if not limpo:
        raise SystemExit("nome do cliente vazio")
    return limpo


def _montar_entrega(dados: dict, corpo: str) -> str:
    return "---\n" + escrever_yaml(dados) + "---\n" + corpo


def ler_entrega(pasta: Path) -> tuple[dict, str]:
    texto = (Path(pasta) / "entrega.md").read_text(encoding="utf-8")
    bruto, corpo = separar_frontmatter(texto)
    if bruto is None:
        raise ErroYaml("entrega.md sem frontmatter (bloco entre ---)")
    dados = ler_yaml(bruto) or {}
    if not isinstance(dados, dict):
        raise ErroYaml("frontmatter do entrega.md não é um mapa")
    return dados, corpo


def criar_pacote(raiz: Path, cliente: str, competencia: str, pop: str, skill: str | None = None,
                 pop_file: Path | None = None, agora: datetime | None = None) -> Path:
    """Cria <raiz>/Clientes/<cliente>/<competencia>/<pop>/ com o esqueleto do entrega.md."""
    if not RE_COMPETENCIA.match(competencia):
        raise SystemExit(f"competência inválida: {competencia} (use AAAA-MM)")
    pop = pop.strip().upper()
    pasta = Path(raiz) / "Clientes" / _nome_pasta(cliente) / competencia / pop
    if (pasta / "entrega.md").exists():
        raise SystemExit(f"já existe: {pasta / 'entrega.md'} (não sobrescrevo)")
    caminho_pop = Path(pop_file) if pop_file else achar_pop(pop)
    frente = ler_pop(caminho_pop) if caminho_pop and caminho_pop.is_file() else {}
    ficha = frente.get("ficha") or {}
    if not skill:
        dono = Path(__file__).resolve().parents[1]
        if (dono / "SKILL.md").is_file():
            skill = dono.name
        elif caminho_pop:
            skill = caminho_pop.resolve().parents[1].name
        else:
            skill = "a definir"
    agora = agora or datetime.now().astimezone()
    dados = {
        "pop": pop,
        "pop_conferido_por": ficha.get("conferido_por") or PENDENTE,
        "skill": skill,
        "cliente": cliente,
        "competencia": competencia,
        "gerado_em": agora.isoformat(timespec="seconds"),
        "estado": "BLOQUEADO",
        "entradas": [],
        "produzidos": [],
        "fontes": [],
        "reverificar_em": ficha.get("reverificar_em"),
        "ressalvas": [],
        "bloqueios": ["pacote criado; o trabalho ainda não foi feito"],
    }
    titulo = re.sub(r"^POP \| ", "", str(frente.get("titulo") or "")).strip()
    ano, mes = competencia.split("-")
    cabeca = f"# {pop}{' ' + titulo if titulo else ''} · {cliente} · {mes}/{ano}"
    docs = [e.get("documento") for e in ficha.get("entradas") or [] if isinstance(e, dict)]
    ids = [f.get("id") for f in ficha.get("fontes") or [] if isinstance(f, dict)]
    dicas = {
        "Entradas": ("documentos pedidos pela ficha: " + "; ".join(d for d in docs if d)) if docs else
                    "liste cada arquivo recebido com a impressão digital (registrar-entrada)",
        "O que foi produzido": "arquivos gerados nesta pasta",
        "Conferências": "uma linha por conferência: item, valor do documento, valor do script, situação",
        "Fontes": ("fontes da ficha do POP: " + ", ".join(i for i in ids if i)) if ids else
                  "id da fonte (pasta:id), vigência e data em que foi verificada",
        "Pendências e lacunas": "o que falta; sem fonte oficial vigente, use o marcador de lacuna do contrato",
        "Para a contadora decidir": "cada ressalva vira um item numerado aqui",
        "Estado final": "PRONTO, COM RESSALVA ou BLOQUEADO, com o motivo",
    }
    partes = [cabeca, "Estado: BLOQUEADO (pacote criado; o trabalho ainda não foi feito)", ""]
    for secao in SECOES:
        partes += [f"## {secao}", "", f"<!-- {dicas[secao]} -->", ""]
    (pasta / "entradas").mkdir(parents=True, exist_ok=True)
    (pasta / "entrega.md").write_text(_montar_entrega(dados, "\n".join(partes)), encoding="utf-8")
    return pasta


def registrar_entrada(pasta: Path, arquivo: Path, documento: str | None = None,
                      so_hash: bool = False) -> dict:
    """Copia o arquivo para entradas/ (ou só guarda o hash) e grava no frontmatter."""
    pasta, arquivo = Path(pasta), Path(arquivo)
    if not arquivo.is_file():
        raise SystemExit(f"arquivo não encontrado: {arquivo}")
    dados, corpo = ler_entrega(pasta)
    soma = sha256_arquivo(arquivo)
    destino = pasta / "entradas" / arquivo.name
    if not so_hash:
        destino.parent.mkdir(parents=True, exist_ok=True)
        if destino.exists() and destino.resolve() != arquivo.resolve():
            if sha256_arquivo(destino) != soma:
                raise SystemExit(f"já existe outro arquivo com o nome {arquivo.name} em entradas/")
        elif not destino.exists():
            shutil.copy2(arquivo, destino)
    item = {"arquivo": f"entradas/{arquivo.name}", "sha256": soma}
    if documento:
        item["documento"] = documento
    if so_hash:
        item["copia"] = False
    entradas = [e for e in (dados.get("entradas") or [])
                if not (isinstance(e, dict) and e.get("arquivo") == item["arquivo"])]
    entradas.append(item)
    dados["entradas"] = entradas
    (pasta / "entrega.md").write_text(_montar_entrega(dados, corpo), encoding="utf-8")
    return item


def _lista_textos(dados: dict, chave: str, erros: list[str]) -> list[str]:
    valor = dados.get(chave)
    if valor is None:
        return []
    if not isinstance(valor, list) or not all(isinstance(x, str) for x in valor):
        erros.append(f"'{chave}' precisa ser uma lista de textos")
        return [str(x) for x in valor] if isinstance(valor, list) else []
    return [x for x in valor if x.strip()]


def validar_pacote(pasta: Path, pop_file: Path | None = None, hoje: date | None = None) -> dict:
    """Confere o pacote e calcula o melhor estado permitido."""
    pasta = Path(pasta)
    erros: list[str] = []
    avisos: list[str] = []
    bloqueio: list[str] = []
    ressalva: list[str] = []
    hoje = hoje or date.today()
    resultado = {"ok": False, "estado_declarado": None, "estado_permitido": "BLOQUEADO",
                 "erros": erros, "avisos": avisos, "motivos": {"bloqueio": bloqueio, "ressalva": ressalva}}
    if not (pasta / "entrega.md").is_file():
        erros.append(f"entrega.md não encontrado em {pasta}")
        bloqueio.append("sem entrega.md")
        return resultado
    try:
        dados, corpo = ler_entrega(pasta)
    except (ErroYaml, ValueError) as erro:
        erros.append(f"frontmatter do entrega.md ilegível: {erro}")
        bloqueio.append("entrega.md ilegível")
        return resultado

    for chave in CHAVES_ENTREGA:
        if chave not in dados:
            erros.append(f"falta a chave '{chave}' no frontmatter")
    declarado = dados.get("estado")
    resultado["estado_declarado"] = declarado
    if declarado not in ESTADOS:
        erros.append(f"estado '{declarado}' inválido (use PRONTO, COM RESSALVA ou BLOQUEADO)")
    if not RE_COMPETENCIA.match(str(dados.get("competencia") or "")):
        erros.append("competencia precisa ser AAAA-MM")
    for chave in ("pop", "skill", "cliente"):
        if chave in dados and not str(dados.get(chave) or "").strip():
            erros.append(f"'{chave}' vazio")

    try:
        gerado = datetime.fromisoformat(str(dados.get("gerado_em")))
        data_geracao = gerado.date()
    except ValueError:
        erros.append("gerado_em precisa ser data e hora ISO (AAAA-MM-DDTHH:MM:SS-03:00)")
        data_geracao = hoje

    raiz = pasta.resolve()
    entradas = dados.get("entradas") or []
    if not isinstance(entradas, list):
        erros.append("'entradas' precisa ser uma lista")
        entradas = []
    for item in entradas:
        if not isinstance(item, dict) or not item.get("arquivo"):
            erros.append("cada entrada precisa de 'arquivo' e 'sha256'")
            continue
        nome = str(item["arquivo"])
        soma = str(item.get("sha256") or "").lower()
        if not RE_SHA256.match(soma):
            erros.append(f"entrada {nome}: sha256 ausente ou inválido")
        alvo = (pasta / nome).resolve()
        if raiz not in alvo.parents:
            erros.append(f"entrada {nome}: caminho fora da pasta do pacote")
            continue
        if alvo.is_file():
            if RE_SHA256.match(soma) and sha256_arquivo(alvo) != soma:
                erros.append(f"entrada {nome}: sha256 não bate com o arquivo")
        elif item.get("copia") is not False:
            avisos.append(f"entrada {nome}: arquivo não está no pacote; só o hash foi guardado")

    produzidos = dados.get("produzidos") or []
    if not isinstance(produzidos, list):
        erros.append("'produzidos' precisa ser uma lista")
        produzidos = []
    for nome in produzidos:
        alvo = (pasta / str(nome)).resolve()
        if raiz not in alvo.parents:
            erros.append(f"produzido {nome}: caminho fora da pasta do pacote")
        elif not alvo.is_file():
            erros.append(f"produzido {nome}: arquivo não encontrado na pasta do pacote")

    fontes = dados.get("fontes") or []
    if not isinstance(fontes, list):
        erros.append("'fontes' precisa ser uma lista")
        fontes = []
    for fonte in fontes:
        if not isinstance(fonte, dict) or not RE_FONTE_ID.match(str(fonte.get("id") or "")):
            erros.append(f"fonte inválida: {fonte!r} (use id no formato pasta:id)")
            continue
        verificado = fonte.get("verificado_em")
        if verificado in (None, ""):
            ressalva.append(f"fonte {fonte['id']} sem verificado_em")
        else:
            try:
                _data(verificado)
            except ValueError:
                erros.append(f"fonte {fonte['id']}: verificado_em precisa ser AAAA-MM-DD")

    ressalvas = _lista_textos(dados, "ressalvas", erros)
    bloqueios = _lista_textos(dados, "bloqueios", erros)
    if bloqueios:
        bloqueio.extend(f"bloqueio: {b}" for b in bloqueios)
    if ressalvas:
        ressalva.extend(f"ressalva: {r}" for r in ressalvas)

    if str(dados.get("pop_conferido_por") or PENDENTE).strip().lower() == PENDENTE:
        ressalva.append("POP ainda não conferido pela Day (pop_conferido_por: pendente)")

    datas_reverificar = []
    try:
        if _data(dados.get("reverificar_em")):
            datas_reverificar.append(("pacote", _data(dados.get("reverificar_em"))))
    except ValueError:
        erros.append("reverificar_em precisa ser AAAA-MM-DD ou null")

    caminho_pop = Path(pop_file) if pop_file else achar_pop(str(dados.get("pop") or ""))
    ficha = {}
    if caminho_pop and caminho_pop.is_file():
        try:
            frente = ler_pop(caminho_pop)
        except (ErroYaml, ValueError) as erro:
            erros.append(f"ficha do POP ilegível ({caminho_pop}): {erro}")
            frente = {}
        ficha = frente.get("ficha") or {}
        if not ficha:
            avisos.append(f"o POP {caminho_pop.name} não tem ficha; validação sem a ficha")
        if frente.get("codigo") and str(frente["codigo"]) != str(dados.get("pop")):
            erros.append(f"o pacote é do {dados.get('pop')}, mas a ficha é do {frente['codigo']}")
        conferido_ficha = str(ficha.get("conferido_por") or PENDENTE).strip().lower()
        if ficha and conferido_ficha == PENDENTE and \
                str(dados.get("pop_conferido_por") or PENDENTE).strip().lower() != PENDENTE:
            erros.append("pop_conferido_por diz que o POP foi conferido, mas a ficha diz pendente")
            ressalva.append("POP ainda não conferido pela Day (ficha: pendente)")
        try:
            if _data(ficha.get("reverificar_em")):
                datas_reverificar.append(("POP", _data(ficha.get("reverificar_em"))))
        except ValueError:
            avisos.append("reverificar_em da ficha do POP não é AAAA-MM-DD")
        recebidos = [_norm(e.get("documento")) for e in entradas if isinstance(e, dict) and e.get("documento")]
        for entrada in ficha.get("entradas") or []:
            if not isinstance(entrada, dict):
                continue
            if entrada.get("obrigatorio") is True and entrada.get("muda_resultado") is True:
                doc = _norm(entrada.get("documento"))
                if doc and not any(doc == r or doc in r or r in doc for r in recebidos):
                    bloqueio.append(f"falta entrada obrigatória que muda o resultado: {entrada.get('documento')}")
    else:
        avisos.append(f"ficha do POP {dados.get('pop')} não encontrada; validação sem a ficha (use --pop-file)")

    for origem, quando in datas_reverificar:
        if quando <= data_geracao:
            ressalva.append(f"reverificar_em do {origem} ({quando.isoformat()}) já passou na data de geração")
        elif quando <= hoje:
            avisos.append(f"reverificar_em do {origem} ({quando.isoformat()}) venceu depois da geração; "
                          "refaça a conferência antes de usar")

    texto_corpo = re.sub(r"<!--.*?-->", "", corpo, flags=re.S)  # comentário de guia não conta
    if LACUNA in texto_corpo and not any(LACUNA.lower() in r.lower() for r in ressalvas):
        bloqueio.append(f"o corpo tem {LACUNA} sem ressalva que a trate")

    for secao in SECOES:
        if not re.search(rf"^## {re.escape(secao)}\s*$", corpo, re.M):
            erros.append(f"falta a seção '## {secao}' no corpo")
    m = re.search(r"^Estado:\s*(.+)$", corpo, re.M)
    if not m:
        avisos.append("falta a linha 'Estado: ...' logo depois do título")
    elif declarado in ESTADOS and not m.group(1).strip().upper().startswith(declarado):
        avisos.append(f"a linha 'Estado:' do corpo não bate com o estado declarado ({declarado})")

    permitido = "BLOQUEADO" if bloqueio else "COM RESSALVA" if ressalva else "PRONTO"
    resultado["estado_permitido"] = permitido
    if declarado in ESTADOS:
        if ESTADOS.index(declarado) < ESTADOS.index(permitido):
            erros.append(f"estado declarado {declarado} é melhor que o permitido {permitido}")
        elif ESTADOS.index(declarado) > ESTADOS.index(permitido):
            avisos.append(f"estado declarado {declarado} é mais cauteloso que o permitido {permitido}")
    resultado["ok"] = not erros
    return resultado


# ---------------------------------------------------------------------------
# Linha de comando
# ---------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Pacote de entrega do escritório")
    sub = ap.add_subparsers(dest="comando", required=True)

    p_novo = sub.add_parser("novo", help="cria a pasta do pacote e o esqueleto do entrega.md")
    p_novo.add_argument("--raiz", required=True, type=Path, help="pasta do escritório (onde fica Clientes/)")
    p_novo.add_argument("--cliente", required=True)
    p_novo.add_argument("--competencia", required=True, help="AAAA-MM")
    p_novo.add_argument("--pop", required=True, help="código do POP, ex.: DP-11")
    p_novo.add_argument("--skill")
    p_novo.add_argument("--pop-file", type=Path)

    p_hash = sub.add_parser("hash", help="imprime o sha256 de cada arquivo")
    p_hash.add_argument("arquivos", nargs="+", type=Path)

    p_reg = sub.add_parser("registrar-entrada", help="copia o arquivo para entradas/ e grava o hash")
    p_reg.add_argument("pasta", type=Path)
    p_reg.add_argument("arquivo", type=Path)
    p_reg.add_argument("--documento", help="nome do documento como está na ficha do POP")
    p_reg.add_argument("--so-hash", action="store_true", help="não copia; guarda só o hash")

    p_val = sub.add_parser("validar", help="confere o pacote e calcula o estado permitido")
    p_val.add_argument("pasta", type=Path)
    p_val.add_argument("--pop-file", type=Path)
    p_val.add_argument("--hoje", help="AAAA-MM-DD (padrão: hoje)")

    args = ap.parse_args(argv)
    if args.comando == "novo":
        pasta = criar_pacote(args.raiz, args.cliente, args.competencia, args.pop, args.skill, args.pop_file)
        print(pasta)
        return 0
    if args.comando == "hash":
        codigo = 0
        for arq in args.arquivos:
            if not arq.is_file():
                print(f"arquivo não encontrado: {arq}", file=sys.stderr)
                codigo = 1
                continue
            print(f"{sha256_arquivo(arq)}  {arq}")
        return codigo
    if args.comando == "registrar-entrada":
        item = registrar_entrada(args.pasta, args.arquivo, args.documento, args.so_hash)
        print(json.dumps(item, ensure_ascii=False))
        return 0
    hoje = None
    if args.hoje:
        try:
            hoje = _data(args.hoje)
        except ValueError:
            ap.error("--hoje precisa ser AAAA-MM-DD")
    resultado = validar_pacote(args.pasta, args.pop_file, hoje)
    print(json.dumps(resultado, ensure_ascii=False, indent=2))
    return 0 if resultado["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
