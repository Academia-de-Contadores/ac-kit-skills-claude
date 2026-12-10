#!/usr/bin/env python3
"""Conferência da folha do DP-11: recalcula INSS, IRRF e FGTS e aponta divergências.

Depois que a folha é calculada no Domínio, este script lê o relatório da folha
(uma linha por funcionário, no layout de ``modelos/relatorio-folha.modelo.csv``),
recalcula INSS, IRRF e FGTS com as tabelas de ``dados/`` e grava:

- ``conferencia-folha.csv``: uma linha por funcionário e item, com OK, DIVERGE
  ou NAO_CONFERIDO e o motivo provável;
- ``resumo-conferencia.json``: totais, divergências, lacunas, fontes usadas e a
  memória de cálculo de cada funcionário.

Uso:
  python3 calculo_folha.py conferir --folha relatorio.csv --competencia 2026-11 [--saida pasta]
  python3 calculo_folha.py calcular --competencia 2026-11 --base-inss 4800 --rendimentos 4800

Regras da casa:
- Todo valor legal (faixa, alíquota, teto, dedução, redução) vem dos JSON de
  ``dados/``, com id de fonte da base ``ac-base-conhecimento``. Nada de número
  de lei no código.
- Contas em Decimal, arredondadas no centavo.
- Campo de dado com ``LACUNA DE FONTE OFICIAL`` não é usado: o item sai
  NAO_CONFERIDO e a lacuna entra no resumo.
- O script não recalcula salário, horas extras, DSR, faltas, adicionais nem
  piso da CCT. Ele confere os três encargos a partir das bases do relatório.

Só biblioteca padrão.
"""

import argparse
import csv
import datetime as dt
import hashlib
import json
import re
import sys
from decimal import ROUND_DOWN, ROUND_HALF_UP, Decimal, InvalidOperation
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
DADOS_PADRAO = SKILL / "dados"
LACUNA = "LACUNA DE FONTE OFICIAL"
CENTAVO = Decimal("0.01")
ZERO = Decimal("0")
TOLERANCIA_PADRAO = "0.01"

OK, DIVERGE, NAO_CONFERIDO = "OK", "DIVERGE", "NAO_CONFERIDO"

COLUNAS_OBRIGATORIAS = [
    "codigo",
    "nome",
    "aprendiz",
    "dependentes_irrf",
    "pensao_alimenticia",
    "base_inss",
    "inss",
    "rendimentos_tributaveis_irrf",
    "irrf",
    "base_fgts",
    "fgts",
]
COLUNAS_SAIDA = ["codigo", "nome", "item", "relatorio", "script", "diferenca", "situacao", "motivo"]


class LacunaDeFonte(Exception):
    """O dado necessário está marcado como LACUNA DE FONTE OFICIAL."""


class SemTabelaVigente(Exception):
    """Não há arquivo de dados vigente para a competência pedida."""


class ErroDeEntrada(Exception):
    """Relatório da folha ou argumento inválido."""


# ---------------------------------------------------------------------------
# Números e formatos


def _dec(valor, campo="valor"):
    """Converte texto de dado (sempre string no JSON) em Decimal."""
    if isinstance(valor, str) and LACUNA in valor:
        raise LacunaDeFonte(campo)
    try:
        return Decimal(str(valor))
    except (InvalidOperation, ValueError) as erro:
        raise ValueError("valor inválido em %s: %r" % (campo, valor)) from erro


def centavos(valor):
    """Arredonda no centavo, meio centavo para cima."""
    return valor.quantize(CENTAVO, rounding=ROUND_HALF_UP)


def truncar(valor):
    """Corta no centavo, sem arredondar."""
    return valor.quantize(CENTAVO, rounding=ROUND_DOWN)


def ler_valor(texto):
    """Lê valor monetário do relatório: aceita 4800.00, 4800,00, 4.800,00 e R$ 4.800,00."""
    if texto is None:
        return None
    t = str(texto).strip().replace("R$", "").replace(" ", "").replace(" ", "")
    if not t:
        return None
    if "," in t:
        t = t.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"-?\d{1,3}(\.\d{3})+", t):
        t = t.replace(".", "")
    try:
        return Decimal(t)
    except InvalidOperation as erro:
        raise ErroDeEntrada("valor que não é número: %r" % texto) from erro


def br(valor):
    """Formata Decimal como R$ 4.800,00."""
    if valor is None:
        return "-"
    q = centavos(valor)
    sinal = "-" if q < 0 else ""
    inteiro, frac = ("%.2f" % abs(q)).split(".")
    grupos = []
    while inteiro:
        grupos.insert(0, inteiro[-3:])
        inteiro = inteiro[:-3]
    return "R$ %s%s,%s" % (sinal, ".".join(grupos), frac)


def csv_num(valor):
    """Formata Decimal para o CSV de saída (vírgula decimal, sem milhar)."""
    if valor is None:
        return ""
    return ("%.2f" % centavos(valor)).replace(".", ",")


def pct(aliquota):
    """Alíquota decimal em texto de porcentagem com vírgula."""
    texto = format((aliquota * 100).normalize(), "f")
    return texto.replace(".", ",") + "%"


def sha256(caminho):
    return hashlib.sha256(Path(caminho).read_bytes()).hexdigest()


# ---------------------------------------------------------------------------
# Dados


def _competencia(texto):
    if not re.fullmatch(r"\d{4}-\d{2}", texto or ""):
        raise ErroDeEntrada("competência deve ser AAAA-MM: %r" % texto)
    ano, mes = int(texto[:4]), int(texto[5:])
    if not 1 <= mes <= 12:
        raise ErroDeEntrada("mês inválido na competência: %r" % texto)
    return dt.date(ano, mes, 1)


def _vigente(dados, data, nome):
    vig = dados.get("vigencia") or {}
    inicio = dt.date.fromisoformat(vig["inicio"])
    fim = dt.date.fromisoformat(vig["fim"]) if vig.get("fim") else None
    if data < inicio or (fim and data > fim):
        raise SemTabelaVigente(
            "%s vale de %s a %s; a competência %s está fora" % (nome, vig["inicio"], vig.get("fim") or "sem fim", data.strftime("%Y-%m"))
        )


class Tabelas:
    """Tabelas de uma competência, lidas de dados/."""

    def __init__(self, inss, irrf, fgts, arquivos):
        self.inss_dados = inss
        self.irrf_dados = irrf
        self.fgts_dados = fgts
        self.arquivos = arquivos

    # ---- INSS -------------------------------------------------------------

    def _faixas_inss(self):
        return [(_dec(f["ate"], "inss.faixas.ate"), _dec(f["aliquota"], "inss.faixas.aliquota")) for f in self.inss_dados["faixas"]]

    @property
    def teto_inss(self):
        return _dec(self.inss_dados["teto_salario_contribuicao"]["valor"], "inss.teto")

    @property
    def metodo_inss_padrao(self):
        return self.inss_dados["arredondamento"]["metodo_padrao"]

    @property
    def metodos_inss_aceitos(self):
        return list(self.inss_dados["arredondamento"]["metodos_aceitos_na_conferencia"])

    def inss(self, base, metodo=None):
        """INSS progressivo por faixa, com a base limitada ao teto."""
        metodo = metodo or self.metodo_inss_padrao
        if metodo not in ("soma_exata", "trunca_por_faixa"):
            raise ValueError("método de arredondamento do INSS desconhecido: %s" % metodo)
        base = Decimal(base)
        if base < 0:
            raise ValueError("base do INSS negativa")
        base = min(base, self.teto_inss)
        total = ZERO
        anterior = ZERO
        for limite, aliquota in self._faixas_inss():
            if base <= anterior:
                break
            parte = (min(base, limite) - anterior) * aliquota
            total += truncar(parte) if metodo == "trunca_por_faixa" else parte
            anterior = limite
        return centavos(total)

    def inss_aliquota_unica(self, base):
        """Erro comum: alíquota da faixa aplicada sobre a base toda (regra anterior a 03/2020)."""
        base = min(Decimal(base), self.teto_inss)
        for limite, aliquota in self._faixas_inss():
            if base <= limite:
                return centavos(base * aliquota)
        return centavos(base * self._faixas_inss()[-1][1])

    # ---- IRRF -------------------------------------------------------------

    def _imposto_tabela(self, base):
        if base <= 0:
            return ZERO
        for faixa in self.irrf_dados["tabela_mensal"]:
            ate = faixa["ate"]
            if ate is None or base <= _dec(ate, "irrf.tabela.ate"):
                aliquota = _dec(faixa["aliquota"], "irrf.tabela.aliquota")
                parcela = _dec(faixa["parcela_deduzir"], "irrf.tabela.parcela_deduzir")
                return max(ZERO, centavos(base * aliquota - parcela))
        raise ValueError("tabela do IRRF sem última faixa aberta")

    def reducao_bruta(self, rendimentos):
        """Redução da Lei 15.270/2025 antes de limitar ao imposto (None acima do último limite)."""
        rendimentos = Decimal(rendimentos)
        if rendimentos <= 0:
            return ZERO
        for faixa in self.irrf_dados["reducao_lei_15270"]["faixas"]:
            if rendimentos <= _dec(faixa["rendimentos_ate"], "irrf.reducao.rendimentos_ate"):
                if "reducao_maxima" in faixa:
                    return _dec(faixa["reducao_maxima"], "irrf.reducao.reducao_maxima")
                constante = _dec(faixa["constante"], "irrf.reducao.constante")
                coeficiente = _dec(faixa["coeficiente"], "irrf.reducao.coeficiente")
                return max(ZERO, constante - coeficiente * rendimentos)
        return ZERO

    @property
    def limite_zera_ir(self):
        return _dec(self.irrf_dados["reducao_lei_15270"]["faixas"][0]["rendimentos_ate"], "irrf.reducao.rendimentos_ate")

    @property
    def deducao_dependente(self):
        return _dec(self.irrf_dados["deducao_por_dependente"]["valor"], "irrf.deducao_por_dependente")

    @property
    def desconto_simplificado(self):
        return _dec(self.irrf_dados["desconto_simplificado_mensal"]["valor"], "irrf.desconto_simplificado")

    def _modalidade(self, nome, rendimentos, base):
        base = max(ZERO, centavos(base))
        tabela = self._imposto_tabela(base)
        reducao = min(tabela, self.reducao_bruta(rendimentos))
        imposto = max(ZERO, centavos(tabela - reducao))
        return {
            "modalidade": nome,
            "base": base,
            "imposto_tabela": tabela,
            "reducao": tabela - imposto,
            "imposto": imposto,
        }

    def irrf(self, rendimentos, inss, dependentes=0, pensao=0):
        """IRRF mensal: o menor imposto entre deduções legais e desconto simplificado, já com a redução."""
        rendimentos = Decimal(rendimentos)
        inss = Decimal(inss)
        pensao = Decimal(pensao or 0)
        dependentes = int(dependentes or 0)
        if rendimentos < 0 or inss < 0 or pensao < 0 or dependentes < 0:
            raise ValueError("valores do IRRF não podem ser negativos")
        legal = self._modalidade(
            "deducoes_legais", rendimentos, rendimentos - inss - dependentes * self.deducao_dependente - pensao
        )
        simplificado = self._modalidade("desconto_simplificado", rendimentos, rendimentos - self.desconto_simplificado)
        if (simplificado["imposto"], simplificado["base"]) < (legal["imposto"], legal["base"]):
            escolhida, outra = simplificado, legal
        else:
            escolhida, outra = legal, simplificado
        return {
            "rendimentos": rendimentos,
            "inss": inss,
            "dependentes": dependentes,
            "pensao": pensao,
            "modalidade": escolhida["modalidade"],
            "base": escolhida["base"],
            "imposto_tabela": escolhida["imposto_tabela"],
            "reducao": escolhida["reducao"],
            "imposto": escolhida["imposto"],
            "outra_modalidade": outra,
        }

    @property
    def dispensa_indicada(self):
        bloco = self.irrf_dados.get("dispensa_de_retencao") or {}
        valor = bloco.get("valor")
        if valor and LACUNA not in str(valor):
            return _dec(valor, "irrf.dispensa"), False
        if bloco.get("valor_indicado"):
            return _dec(bloco["valor_indicado"], "irrf.dispensa.valor_indicado"), True
        return None, True

    # ---- FGTS -------------------------------------------------------------

    def aliquota_fgts(self, aprendiz=False):
        if aprendiz:
            return _dec(self.fgts_dados["aliquota_aprendiz"]["valor"], "fgts.aliquota_aprendiz")
        return _dec(self.fgts_dados["aliquota_geral"]["valor"], "fgts.aliquota_geral")

    def fgts(self, base, aprendiz=False):
        """Depósito do FGTS do mês. Levanta LacunaDeFonte se a alíquota pedida não tem fonte."""
        base = Decimal(base)
        if base < 0:
            raise ValueError("base do FGTS negativa")
        return centavos(base * self.aliquota_fgts(aprendiz))

    # ---- fontes e lacunas -------------------------------------------------

    def fontes(self):
        saida = []
        for nome, dados in (("inss", self.inss_dados), ("irrf", self.irrf_dados), ("fgts", self.fgts_dados)):
            for fonte in dados.get("fontes", []):
                item = {
                    "id": fonte["id"],
                    "url": fonte.get("url"),
                    "sustenta": fonte.get("sustenta"),
                    "vigencia": dados.get("vigencia"),
                    "verificado_em": fonte.get("verificado_em") or dados.get("verificado_em"),
                    "arquivo": self.arquivos[nome]["arquivo"],
                }
                if fonte.get("situacao"):
                    item["situacao"] = fonte["situacao"]
                saida.append(item)
        return saida

    def ressalvas(self):
        """Ressalvas registradas nos dados (fonte a conferir que não chega a ser lacuna)."""
        saida = []
        for nome, dados in (("inss", self.inss_dados), ("irrf", self.irrf_dados), ("fgts", self.fgts_dados)):
            for texto in dados.get("ressalvas", []):
                saida.append({"arquivo": self.arquivos[nome]["arquivo"], "ressalva": texto})
        return saida

    def lacunas(self):
        """Lista os campos dos dados marcados como LACUNA DE FONTE OFICIAL."""
        achadas = []

        def varrer(no, caminho, arquivo):
            if isinstance(no, dict):
                for chave, valor in no.items():
                    if isinstance(valor, str) and LACUNA in valor and chave in ("valor", "situacao"):
                        achadas.append({
                            "arquivo": arquivo,
                            "campo": caminho,
                            "explicacao": no.get("explicacao", ""),
                        })
                    else:
                        varrer(valor, caminho + "." + chave if caminho else chave, arquivo)
            elif isinstance(no, list):
                for i, item in enumerate(no):
                    varrer(item, "%s[%d]" % (caminho, i), arquivo)

        for nome, dados in (("inss", self.inss_dados), ("irrf", self.irrf_dados), ("fgts", self.fgts_dados)):
            varrer(dados, "", self.arquivos[nome]["arquivo"])
        return achadas


def carregar_tabelas(competencia=None, pasta=None):
    """Lê inss-AAAA.json, irrf-AAAA.json e fgts.json vigentes na competência (AAAA-MM).

    Sem competência, usa o ano mais recente que existir em dados/.
    """
    pasta = Path(pasta) if pasta else DADOS_PADRAO
    if competencia:
        data = _competencia(competencia)
        ano = data.year
    else:
        anos = sorted(int(p.stem.split("-")[1]) for p in pasta.glob("inss-*.json"))
        if not anos:
            raise SemTabelaVigente("nenhum inss-AAAA.json em %s" % pasta)
        ano = anos[-1]
        data = dt.date(ano, 1, 1)
    caminhos = {
        "inss": pasta / ("inss-%d.json" % ano),
        "irrf": pasta / ("irrf-%d.json" % ano),
        "fgts": pasta / "fgts.json",
    }
    lidos, arquivos = {}, {}
    for nome, caminho in caminhos.items():
        if not caminho.is_file():
            raise SemTabelaVigente("falta %s para a competência %s" % (caminho.name, data.strftime("%Y-%m")))
        lidos[nome] = json.loads(caminho.read_text(encoding="utf-8"))
        _vigente(lidos[nome], data, caminho.name)
        arquivos[nome] = {"arquivo": "dados/" + caminho.name, "sha256": sha256(caminho)}
    return Tabelas(lidos["inss"], lidos["irrf"], lidos["fgts"], arquivos)


# Funções de atalho, com as tabelas mais recentes de dados/ (ou as passadas em ``tabelas``).


def inss(base, tabelas=None, metodo=None):
    return (tabelas or carregar_tabelas()).inss(base, metodo)


def irrf(base, inss_valor, dependentes=0, pensao=0, tabelas=None):
    """``base`` = rendimentos tributáveis do mês, antes das deduções."""
    return (tabelas or carregar_tabelas()).irrf(base, inss_valor, dependentes, pensao)


def fgts(base, aprendiz=False, tabelas=None):
    return (tabelas or carregar_tabelas()).fgts(base, aprendiz)


# ---------------------------------------------------------------------------
# Conferência


def _sim(texto):
    return str(texto or "").strip().lower() in ("s", "sim", "x", "1", "true", "verdadeiro", "y", "yes")


def ler_relatorio(caminho):
    """Lê o CSV do relatório da folha. Separador ; ou , (detectado pelo cabeçalho)."""
    texto = Path(caminho).read_text(encoding="utf-8-sig")
    linhas = [l for l in texto.splitlines() if l.strip() and not l.lstrip().startswith("#")]
    if not linhas:
        raise ErroDeEntrada("relatório vazio: %s" % caminho)
    separador = ";" if ";" in linhas[0] else ","
    leitor = csv.DictReader(linhas, delimiter=separador)
    cabecalho = [c.strip().lower() for c in (leitor.fieldnames or [])]
    faltam = [c for c in COLUNAS_OBRIGATORIAS if c not in cabecalho]
    if faltam:
        raise ErroDeEntrada("faltam colunas no relatório: %s (veja modelos/relatorio-folha.modelo.csv)" % ", ".join(faltam))
    registros = []
    for numero, linha in enumerate(leitor, start=2):
        linha = {(k or "").strip().lower(): (v or "").strip() for k, v in linha.items()}
        if not linha.get("codigo") and not linha.get("nome"):
            continue
        try:
            dependentes = int(linha.get("dependentes_irrf") or 0)
        except ValueError as erro:
            raise ErroDeEntrada("linha %d: dependentes_irrf não é inteiro" % numero) from erro
        registros.append({
            "linha": numero,
            "codigo": linha.get("codigo", ""),
            "nome": linha.get("nome", ""),
            "aprendiz": _sim(linha.get("aprendiz")),
            "dependentes": dependentes,
            "pensao": ler_valor(linha.get("pensao_alimenticia")) or ZERO,
            "base_inss": ler_valor(linha.get("base_inss")),
            "inss": ler_valor(linha.get("inss")),
            "rendimentos": ler_valor(linha.get("rendimentos_tributaveis_irrf")),
            "irrf": ler_valor(linha.get("irrf")),
            "base_fgts": ler_valor(linha.get("base_fgts")),
            "fgts": ler_valor(linha.get("fgts")),
        })
    if not registros:
        raise ErroDeEntrada("relatório sem funcionários: %s" % caminho)
    return registros


def _perto(a, b, tolerancia):
    return a is not None and b is not None and abs(a - b) <= tolerancia


def _item(reg, item, relatorio, script, situacao, motivo):
    diferenca = None if relatorio is None or script is None else relatorio - script
    return {
        "codigo": reg["codigo"],
        "nome": reg["nome"],
        "item": item,
        "relatorio": relatorio,
        "script": script,
        "diferenca": diferenca,
        "situacao": situacao,
        "motivo": motivo,
    }


def conferir_funcionario(reg, tab, tolerancia):
    """Confere INSS, IRRF e FGTS de uma linha do relatório. Devolve (itens, memória, lacunas tocadas)."""
    itens, lacunas = [], []
    memoria = {"codigo": reg["codigo"], "nome": reg["nome"], "linha": reg["linha"]}
    fonte_inss = tab.inss_dados["fontes"][0]["id"]
    fonte_irrf = tab.irrf_dados["fontes"][0]["id"]
    fonte_reducao = tab.irrf_dados["fontes"][1]["id"]
    fonte_fgts = tab.fgts_dados["fontes"][0]["id"]

    # INSS
    inss_script = None
    inss_ok = False
    if reg["base_inss"] is None or reg["inss"] is None:
        itens.append(_item(reg, "INSS", reg["inss"], None, NAO_CONFERIDO, "base_inss ou inss em branco no relatório"))
    else:
        por_metodo = {m: tab.inss(reg["base_inss"], m) for m in tab.metodos_inss_aceitos}
        padrao = tab.metodo_inss_padrao
        inss_script = por_metodo[padrao]
        memoria["inss"] = {"base": reg["base_inss"], "teto": tab.teto_inss, "por_metodo": por_metodo, "metodo_padrao": padrao}
        if _perto(reg["inss"], inss_script, tolerancia):
            inss_ok = True
            itens.append(_item(reg, "INSS", reg["inss"], inss_script, OK, ""))
        else:
            alternativo = next((m for m, v in por_metodo.items() if m != padrao and _perto(reg["inss"], v, tolerancia)), None)
            if alternativo:
                inss_ok = True
                inss_script = por_metodo[alternativo]
                itens.append(_item(reg, "INSS", reg["inss"], inss_script, OK,
                                   "bate pelo método %s; o método oficial de arredondamento é %s (dados/inss)" % (alternativo, LACUNA)))
                lacunas.append("INSS de %s bate só pelo método %s: arredondamento oficial é %s" % (reg["nome"], alternativo, LACUNA))
            else:
                motivo = "base de %s; pela tabela progressiva de 2026 (%s) o INSS é %s" % (br(reg["base_inss"]), fonte_inss, br(inss_script))
                if reg["base_inss"] > tab.teto_inss:
                    motivo += "; a base passa do teto de %s" % br(tab.teto_inss)
                if _perto(reg["inss"], tab.inss_aliquota_unica(reg["base_inss"]), tolerancia):
                    motivo += "; o relatório parece aplicar uma alíquota só sobre a base toda, e não faixa a faixa"
                itens.append(_item(reg, "INSS", reg["inss"], inss_script, DIVERGE, motivo))

    # IRRF
    if reg["rendimentos"] is None or reg["irrf"] is None:
        itens.append(_item(reg, "IRRF", reg["irrf"], None, NAO_CONFERIDO, "rendimentos_tributaveis_irrf ou irrf em branco no relatório"))
    else:
        if inss_ok:
            inss_para_irrf, nota_inss = reg["inss"], ""
        elif inss_script is not None:
            inss_para_irrf = inss_script
            nota_inss = "; calculado com o INSS do script, porque o do relatório diverge"
        else:
            inss_para_irrf, nota_inss = ZERO, "; sem INSS no relatório, calculado sem a dedução do INSS"
        calc = tab.irrf(reg["rendimentos"], inss_para_irrf, reg["dependentes"], reg["pensao"])
        memoria["irrf"] = calc
        script = calc["imposto"]
        if _perto(reg["irrf"], script, tolerancia):
            itens.append(_item(reg, "IRRF", reg["irrf"], script, OK, nota_inss.lstrip("; ")))
        else:
            dispensa, dispensa_lacuna = tab.dispensa_indicada
            outra = calc["outra_modalidade"]
            if script == 0 and calc["rendimentos"] <= tab.limite_zera_ir:
                motivo = "rendimentos de %s, até %s: o IR fica zerado pela redução da Lei 15.270/2025 (%s)" % (
                    br(calc["rendimentos"]), br(tab.limite_zera_ir), fonte_reducao)
            elif calc["reducao"] > 0 and _perto(reg["irrf"], calc["imposto_tabela"], tolerancia):
                motivo = "o relatório parece não aplicar a redução da Lei 15.270/2025 (%s) de %s" % (fonte_reducao, br(calc["reducao"]))
            elif _perto(reg["irrf"], outra["imposto"], tolerancia):
                motivo = "o relatório parece usar %s; o mais vantajoso é %s (%s)" % (
                    outra["modalidade"].replace("_", " "), calc["modalidade"].replace("_", " "), fonte_irrf)
            elif reg["irrf"] == 0 and dispensa is not None and 0 < script <= dispensa:
                motivo = "imposto de %s: provável dispensa de retenção até %s (Lei 9.430/1996, art. 67)" % (br(script), br(dispensa))
                if dispensa_lacuna:
                    motivo += ", ainda %s na base" % LACUNA
                    lacunas.append("IRRF de %s: dispensa de retenção é %s" % (reg["nome"], LACUNA))
            else:
                motivo = "%s, base %s, imposto da tabela %s, redução %s (%s, %s)" % (
                    calc["modalidade"].replace("_", " "), br(calc["base"]), br(calc["imposto_tabela"]),
                    br(calc["reducao"]), fonte_irrf, fonte_reducao)
            itens.append(_item(reg, "IRRF", reg["irrf"], script, DIVERGE, motivo + nota_inss))

    # FGTS
    if reg["base_fgts"] is None or reg["fgts"] is None:
        itens.append(_item(reg, "FGTS", reg["fgts"], None, NAO_CONFERIDO, "base_fgts ou fgts em branco no relatório"))
    else:
        try:
            script = tab.fgts(reg["base_fgts"], reg["aprendiz"])
        except LacunaDeFonte:
            script = None
            itens.append(_item(reg, "FGTS", reg["fgts"], None, NAO_CONFERIDO,
                               "aprendiz: a alíquota do FGTS do aprendiz é %s (dados/fgts.json); conferir à mão" % LACUNA))
            lacunas.append("FGTS de %s (aprendiz): alíquota é %s" % (reg["nome"], LACUNA))
        else:
            aliquota = tab.aliquota_fgts(reg["aprendiz"])
            memoria["fgts"] = {"base": reg["base_fgts"], "aliquota": aliquota, "aprendiz": reg["aprendiz"], "deposito": script}
            if _perto(reg["fgts"], script, tolerancia):
                itens.append(_item(reg, "FGTS", reg["fgts"], script, OK, ""))
            else:
                motivo = "%s sobre a base de %s (%s) dá %s" % (pct(aliquota), br(reg["base_fgts"]), fonte_fgts, br(script))
                bloco_ap = tab.fgts_dados["aliquota_aprendiz"]
                indicado = bloco_ap.get("valor_indicado") or (bloco_ap["valor"] if LACUNA not in bloco_ap["valor"] else None)
                if not reg["aprendiz"] and indicado and _perto(reg["fgts"], centavos(reg["base_fgts"] * _dec(indicado)), tolerancia):
                    motivo += "; o relatório parece usar a alíquota de aprendiz, mas a linha não está marcada como aprendiz"
                itens.append(_item(reg, "FGTS", reg["fgts"], script, DIVERGE, motivo))
    return itens, memoria, lacunas


def _json_ready(valor):
    if isinstance(valor, Decimal):
        return "%.2f" % valor if valor == centavos(valor) else format(valor, "f")
    if isinstance(valor, dict):
        return {k: _json_ready(v) for k, v in valor.items()}
    if isinstance(valor, (list, tuple)):
        return [_json_ready(v) for v in valor]
    return valor


def conferir(folha, competencia, saida=None, dados=None, tolerancia=TOLERANCIA_PADRAO, agora=None):
    """Roda a conferência e grava conferencia-folha.csv e resumo-conferencia.json em ``saida``."""
    folha = Path(folha)
    tab = carregar_tabelas(competencia, dados)
    tolerancia = Decimal(str(tolerancia))
    registros = ler_relatorio(folha)
    saida = Path(saida) if saida else folha.parent
    saida.mkdir(parents=True, exist_ok=True)

    itens, memorias, lacunas_tocadas = [], [], []
    for reg in registros:
        i, m, l = conferir_funcionario(reg, tab, tolerancia)
        itens.extend(i)
        memorias.append(m)
        lacunas_tocadas.extend(l)

    caminho_csv = saida / "conferencia-folha.csv"
    with caminho_csv.open("w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.writer(arquivo, delimiter=";")
        escritor.writerow(COLUNAS_SAIDA)
        for item in itens:
            escritor.writerow([
                item["codigo"], item["nome"], item["item"], csv_num(item["relatorio"]), csv_num(item["script"]),
                csv_num(item["diferenca"]), item["situacao"], item["motivo"],
            ])

    totais = {"funcionarios": len(registros), "itens": len(itens)}
    for situacao in (OK, DIVERGE, NAO_CONFERIDO):
        totais[situacao] = sum(1 for i in itens if i["situacao"] == situacao)
    divergencias = [i for i in itens if i["situacao"] == DIVERGE]
    nao_conferidos = [i for i in itens if i["situacao"] == NAO_CONFERIDO]
    ressalvas_dados = tab.ressalvas()
    estado = "COM RESSALVA" if divergencias or nao_conferidos or lacunas_tocadas or ressalvas_dados else "PRONTO"
    agora = agora or dt.datetime.now(dt.timezone(dt.timedelta(hours=-3))).replace(microsecond=0).isoformat()
    resumo = {
        "pop": "DP-11",
        "etapa": "conferência da folha por script",
        "competencia": competencia,
        "gerado_em": agora,
        "folha": {"arquivo": folha.name, "sha256": sha256(folha)},
        "dados": list(tab.arquivos.values()),
        "fontes": tab.fontes(),
        "tolerancia": tolerancia,
        "metodo_inss_padrao": tab.metodo_inss_padrao,
        "totais": totais,
        "divergencias": divergencias,
        "nao_conferidos": nao_conferidos,
        "ressalvas_dos_dados": ressalvas_dados,
        "lacunas_que_afetaram": lacunas_tocadas,
        "lacunas_dos_dados": tab.lacunas(),
        "estado_sugerido": estado,
        "nota_estado": "Estado só desta conferência. O pacote do DP-11 fica COM RESSALVA enquanto o POP estiver com conferido_por pendente.",
        "limites": "Confere INSS, IRRF e FGTS a partir das bases do relatório. Não recalcula salário, horas extras, DSR, faltas, adicionais nem piso da CCT.",
        "produzidos": [caminho_csv.name, "resumo-conferencia.json"],
        "memoria": memorias,
    }
    caminho_json = saida / "resumo-conferencia.json"
    caminho_json.write_text(json.dumps(_json_ready(resumo), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return resumo


# ---------------------------------------------------------------------------
# Linha de comando


def _cmd_conferir(args):
    resumo = conferir(args.folha, args.competencia, args.saida, args.dados, args.tolerancia)
    print(json.dumps(_json_ready({
        "competencia": resumo["competencia"],
        "totais": resumo["totais"],
        "estado_sugerido": resumo["estado_sugerido"],
        "divergencias": [
            {"nome": d["nome"], "item": d["item"], "relatorio": d["relatorio"], "script": d["script"], "motivo": d["motivo"]}
            for d in resumo["divergencias"]
        ],
        "saida": [str(Path(args.saida or Path(args.folha).parent) / p) for p in resumo["produzidos"]],
    }), ensure_ascii=False, indent=2))
    return 0


def _cmd_calcular(args):
    tab = carregar_tabelas(args.competencia, args.dados)
    base_inss = ler_valor(args.base_inss)
    rendimentos = ler_valor(args.rendimentos) if args.rendimentos else base_inss
    valor_inss = tab.inss(base_inss)
    resultado = {
        "competencia": args.competencia,
        "inss": {m: tab.inss(base_inss, m) for m in tab.metodos_inss_aceitos},
        "inss_metodo_padrao": tab.metodo_inss_padrao,
        "irrf": tab.irrf(rendimentos, valor_inss, args.dependentes, ler_valor(args.pensao) or ZERO),
        "fontes": [f["id"] for f in tab.fontes()],
    }
    base_fgts = ler_valor(args.base_fgts) if args.base_fgts else base_inss
    try:
        resultado["fgts"] = tab.fgts(base_fgts, args.aprendiz)
    except LacunaDeFonte:
        resultado["fgts"] = LACUNA
    print(json.dumps(_json_ready(resultado), ensure_ascii=False, indent=2))
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Conferência da folha do DP-11 (INSS, IRRF e FGTS de 2026).")
    sub = parser.add_subparsers(dest="comando", required=True)

    p = sub.add_parser("conferir", help="confere o relatório da folha e grava conferencia-folha.csv e resumo-conferencia.json")
    p.add_argument("--folha", required=True, help="CSV no layout de modelos/relatorio-folha.modelo.csv")
    p.add_argument("--competencia", required=True, help="AAAA-MM")
    p.add_argument("--saida", help="pasta de saída (padrão: a pasta do relatório)")
    p.add_argument("--dados", help="pasta dos JSON (padrão: dados/ da skill)")
    p.add_argument("--tolerancia", default=TOLERANCIA_PADRAO, help="diferença aceita em reais (padrão 0.01)")
    p.set_defaults(func=_cmd_conferir)

    c = sub.add_parser("calcular", help="calcula INSS, IRRF e FGTS de um caso só")
    c.add_argument("--competencia", required=True, help="AAAA-MM")
    c.add_argument("--base-inss", required=True)
    c.add_argument("--rendimentos", help="rendimentos tributáveis do IRRF (padrão: a base do INSS)")
    c.add_argument("--dependentes", type=int, default=0)
    c.add_argument("--pensao", default="0")
    c.add_argument("--base-fgts", help="padrão: a base do INSS")
    c.add_argument("--aprendiz", action="store_true")
    c.add_argument("--dados", help="pasta dos JSON (padrão: dados/ da skill)")
    c.set_defaults(func=_cmd_calcular)

    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except (ErroDeEntrada, SemTabelaVigente, LacunaDeFonte, ValueError, OSError) as erro:
        print("ERRO: %s" % erro, file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
