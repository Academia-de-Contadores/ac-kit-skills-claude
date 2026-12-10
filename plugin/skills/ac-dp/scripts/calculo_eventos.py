#!/usr/bin/env python3
"""Contas dos eventos do DP: férias, 13º, aviso prévio, rescisão, horas extras,
DSR, adiantamento, vale-transporte, salário-família, pró-labore, Fator R,
jornada e escala (EC 141/2026, Decreto 13.173/2026), licença-paternidade
(Lei 15.371/2026), saldo de reembolso de salário-maternidade e
salário-família (PER/DCOMP) e o preço do Raio-X 6x1.

Complementa ``calculo_folha.py`` (que confere INSS, IRRF e FGTS da folha do
DP-11) e usa as mesmas tabelas de INSS e IRRF de ``dados/``. Cada subcomando
imprime um JSON com o resultado, a memória da conta, as fontes (id da base) e
as ressalvas; com ``--saida arquivo.json`` grava o mesmo JSON.

Uso (exemplos com os clientes fictícios):
  python3 calculo_eventos.py ferias --salario 3200 --faltas 3 --abono --inicio 2026-12-07
  python3 calculo_eventos.py decimo-terceiro --salario 3200 --admissao 2025-03-03 --ano 2026
  python3 calculo_eventos.py aviso-previo --admissao 2022-01-10 --desligamento 2026-11-30
  python3 calculo_eventos.py rescisao --admissao 2024-02-01 --desligamento 2026-11-30 \
      --salario 2300 --motivo sem_justa_causa --aviso indenizado --saldo-fgts 5980.00
  python3 calculo_eventos.py horas-extras --salario 2300 --horas 10 --dias-uteis 25 --domingos-feriados 5
  python3 calculo_eventos.py dsr --valor 825 --dias-uteis 27 --domingos-feriados 4
  python3 calculo_eventos.py adiantamento --salario 3200 --percentual 40
  python3 calculo_eventos.py vale-transporte --salario 2300 --tarifa 6.00 --viagens-dia 2 --dias 21
  python3 calculo_eventos.py salario-familia --remuneracao 1900 --filhos 2
  python3 calculo_eventos.py pro-labore --valor 4500 --competencia 2026-11 --anexo III
  python3 calculo_eventos.py fator-r --folha-12m 60000 --receita-12m 200000 --faturamento-mes 18000
  python3 calculo_eventos.py preco-raio-x --funcionarios 12 --implantacao
  python3 calculo_eventos.py jornada --dia seg-sex=08:00-12:00,13:00-17:00 --dia sab=08:00-12:00 --data 2026-12-16
  python3 calculo_eventos.py horas-extras --salario 2300 --horas 4 --competencia 2026-12 --data-referencia 2026-12-20
  python3 calculo_eventos.py jornada-mes --competencia 2027-01 --horas-mes 180 --repousos-mes 10 --maior-sequencia 5
  python3 calculo_eventos.py hora-minima --competencia 2026-11
  python3 calculo_eventos.py licenca-paternidade --inicio 2027-03-10
  python3 calculo_eventos.py cpp-cprb --competencia 2027-01 --folha 30000
  python3 calculo_eventos.py saldo-reembolso --credito 2026-08=1500 --compensado 2026-08=900

Regras da casa (as mesmas do calculo_folha.py):
- Todo número de lei vem de ``dados/parametros-trabalhistas.json``,
  ``dados/valores-AAAA.json``, ``dados/inss-AAAA.json`` e ``dados/irrf-AAAA.json``,
  com id de fonte. Campo com LACUNA DE FONTE OFICIAL não é usado.
- Contas em Decimal, arredondadas no centavo só no fim de cada verba.
- O script não decide incidência de INSS, IRRF e FGTS por rubrica nas férias
  e na rescisão: isso é da rubrica do Domínio (Tabelas 03 e 21 do eSocial).
  Para conferir os encargos, use ``calculo_folha.py calcular`` com as bases.

Só biblioteca padrão.
"""

import argparse
import calendar
import datetime as dt
import json
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import calculo_folha as cf  # noqa: E402

LACUNA = cf.LACUNA
ZERO = Decimal("0")
ErroDeEntrada = cf.ErroDeEntrada
LacunaDeFonte = cf.LacunaDeFonte
SemTabelaVigente = cf.SemTabelaVigente
MOTIVOS = ("sem_justa_causa", "pedido_demissao", "acordo", "justa_causa")
AVISOS = ("indenizado", "trabalhado", "nao_cumprido", "dispensado")


def _num(texto, campo):
    """Lê número de dado: aceita '0.06', '30' e fração '1/3'."""
    if isinstance(texto, str) and LACUNA in texto:
        raise LacunaDeFonte(campo)
    t = str(texto)
    if "/" in t:
        a, b = t.split("/", 1)
        return Decimal(a.strip()) / Decimal(b.strip())
    return cf._dec(t, campo)


def _data(texto, campo):
    if isinstance(texto, dt.date):
        return texto
    try:
        return dt.date.fromisoformat(str(texto))
    except ValueError as erro:
        raise ErroDeEntrada("%s deve ser AAAA-MM-DD: %r" % (campo, texto)) from erro


def _valor(texto, campo):
    v = cf.ler_valor(texto) if not isinstance(texto, Decimal) else texto
    if v is None:
        raise ErroDeEntrada("%s vazio" % campo)
    if v < 0:
        raise ErroDeEntrada("%s negativo" % campo)
    return v


def _mais_meses(data, meses):
    mes = data.month - 1 + meses
    ano = data.year + mes // 12
    mes = mes % 12 + 1
    dia = min(data.day, calendar.monthrange(ano, mes)[1])
    return dt.date(ano, mes, dia)


def _n(valor):
    """Decimal sem zeros à direita e sem notação científica (220.00 vira 220; 8.40 vira 8.4)."""
    return format(Decimal(valor).normalize(), "f")


def _anos_completos(inicio, fim):
    anos = fim.year - inicio.year
    if _mais_meses(inicio, 12 * anos) > fim:
        anos -= 1
    return max(0, anos)


class Parametros:
    """Parâmetros de lei (sem prazo), valores do ano e tabelas de INSS e IRRF."""

    def __init__(self, competencia=None, pasta=None):
        self.pasta = Path(pasta) if pasta else cf.DADOS_PADRAO
        self.data = cf._competencia(competencia) if competencia else dt.date.today().replace(day=1)
        caminho = self.pasta / "parametros-trabalhistas.json"
        self.p = json.loads(caminho.read_text(encoding="utf-8"))
        cf._vigente(self.p, self.data, caminho.name)
        caminho_v = self.pasta / ("valores-%d.json" % self.data.year)
        if not caminho_v.is_file():
            raise SemTabelaVigente("falta %s para a competência %s" % (caminho_v.name, self.data.strftime("%Y-%m")))
        self.v = json.loads(caminho_v.read_text(encoding="utf-8"))
        cf._vigente(self.v, self.data, caminho_v.name)
        self.arquivos = ["dados/" + caminho.name, "dados/" + caminho_v.name]
        self._tab = None

    @property
    def tab(self):
        if self._tab is None:
            self._tab = cf.carregar_tabelas(self.data.strftime("%Y-%m"), self.pasta)
            self.arquivos += [a["arquivo"] for a in self._tab.arquivos.values()]
        return self._tab

    def par(self, grupo, chave):
        item = self.p[grupo][chave]
        return _num(item["valor"], "%s.%s" % (grupo, chave))

    def fonte(self, grupo, chave):
        item = self.p[grupo][chave]
        return {"parametro": "%s.%s" % (grupo, chave), "artigo": item.get("artigo"), "fontes": item.get("confirmado_por", [])}

    def ressalvas(self):
        return list(self.p.get("ressalvas", [])) + list(self.v.get("ressalvas", []))

    @property
    def salario_minimo(self):
        return _num(self.v["salario_minimo"]["valor"], "salario_minimo")

    # ---- férias ---------------------------------------------------------

    def dias_ferias(self, faltas):
        faltas = int(faltas)
        if faltas < 0:
            raise ErroDeEntrada("faltas negativas")
        for faixa in self.p["ferias"]["dias_por_faltas"]["faixas"]:
            if faltas <= int(faixa["faltas_ate"]):
                return int(faixa["dias"])
        return 0


def _resultado(prm, nome, dados, memoria, fontes, extras=None):
    ids = []
    for f in fontes:
        for i in f.get("fontes", []):
            if i not in ids and not i.startswith("base:"):
                ids.append(i)
    saida = {
        "calculo": nome,
        "competencia": prm.data.strftime("%Y-%m"),
        "resultado": dados,
        "memoria": memoria,
        "parametros_usados": fontes,
        "fontes": ids,
        "ressalvas": prm.ressalvas(),
        "dados": sorted(set(prm.arquivos)),
        "nao_calcula": "incidência de INSS, IRRF e FGTS por rubrica: conferir no Domínio (Tabelas 03 e 21 do eSocial, dp:dp-019 e dp:dp-023) e com calculo_folha.py calcular",
    }
    if extras:
        saida.update(extras)
    return saida


# ---------------------------------------------------------------------------
# Férias (CLT, arts. 130, 134, 135, 143, 145)


def ferias(prm, salario, faltas=0, dias_gozo=None, abono=False, medias=0, inicio=None, admissao=None):
    salario = _valor(salario, "salário")
    medias = _valor(medias or 0, "médias")
    dias_direito = prm.dias_ferias(faltas)
    if dias_direito == 0:
        raise ErroDeEntrada("mais de 32 faltas no período aquisitivo: sem direito a férias (CLT, art. 130); a contadora confere")
    fr_abono = prm.par("ferias", "abono_pecuniario_fracao_dias")
    dias_abono = int((Decimal(dias_direito) * fr_abono).quantize(Decimal(1), rounding=ROUND_HALF_UP)) if abono else 0
    dias_gozo = int(dias_gozo) if dias_gozo is not None else dias_direito - dias_abono
    if dias_gozo <= 0 or dias_gozo + dias_abono > dias_direito:
        raise ErroDeEntrada("dias de gozo (%d) + abono (%d) passam dos %d dias de direito" % (dias_gozo, dias_abono, dias_direito))
    terco = prm.par("ferias", "terco_constitucional")
    remuneracao = salario + medias
    dia = remuneracao / 30
    valor_ferias = cf.centavos(dia * dias_gozo)
    valor_terco = cf.centavos(dia * dias_gozo * terco)
    valor_abono = cf.centavos(dia * dias_abono)
    terco_abono = cf.centavos(dia * dias_abono * terco)
    total = valor_ferias + valor_terco + valor_abono + terco_abono
    dados = {
        "faltas": int(faltas),
        "dias_de_direito": dias_direito,
        "dias_de_gozo": dias_gozo,
        "dias_de_abono": dias_abono,
        "remuneracao_base": remuneracao,
        "ferias": valor_ferias,
        "terco_ferias": valor_terco,
        "abono_pecuniario": valor_abono,
        "terco_abono": terco_abono,
        "total_bruto": total,
    }
    memoria = [
        "dias de direito com %d faltas: %d (CLT, art. 130)" % (int(faltas), dias_direito),
        "valor do dia = (%s + médias %s) / 30" % (cf.br(salario), cf.br(medias)),
        "férias = dia x %d dias = %s; 1/3 = %s" % (dias_gozo, cf.br(valor_ferias), cf.br(valor_terco)),
    ]
    if abono:
        memoria.append("abono = dia x %d dias = %s; 1/3 do abono = %s (CLT, art. 143)" % (dias_abono, cf.br(valor_abono), cf.br(terco_abono)))
    fontes = [prm.fonte("ferias", "dias_por_faltas"), prm.fonte("ferias", "terco_constitucional")]
    if abono:
        fontes.append(prm.fonte("ferias", "abono_pecuniario_fracao_dias"))
    alertas = []
    if inicio:
        inicio = _data(inicio, "início das férias")
        aviso = inicio - dt.timedelta(days=int(prm.par("ferias", "aviso_antecedencia_dias")))
        pagamento = inicio - dt.timedelta(days=int(prm.par("ferias", "pagamento_antecedencia_dias")))
        dados.update({
            "inicio_gozo": inicio.isoformat(),
            "fim_gozo": (inicio + dt.timedelta(days=dias_gozo - 1)).isoformat(),
            "retorno": (inicio + dt.timedelta(days=dias_gozo)).isoformat(),
            "aviso_ate": aviso.isoformat(),
            "pagamento_ate": pagamento.isoformat(),
        })
        memoria.append("aviso até %s (30 dias antes, CLT, art. 135); pagamento até %s (2 dias antes, CLT, art. 145)" % (aviso.strftime("%d/%m/%Y"), pagamento.strftime("%d/%m/%Y")))
        fontes += [prm.fonte("ferias", "aviso_antecedencia_dias"), prm.fonte("ferias", "pagamento_antecedencia_dias")]
        if admissao:
            admissao = _data(admissao, "admissão")
            anos = _anos_completos(admissao, inicio)
            if anos < 1:
                alertas.append("o primeiro período aquisitivo ainda não terminou na data de início: férias coletivas ou antecipação, conferir")
            else:
                aquisitivo_ini = _mais_meses(admissao, 12 * (anos - 1))
                aquisitivo_fim = _mais_meses(admissao, 12 * anos) - dt.timedelta(days=1)
                concessivo_fim = _mais_meses(admissao, 12 * (anos + 1)) - dt.timedelta(days=1)
                dados.update({
                    "periodo_aquisitivo": "%s a %s" % (aquisitivo_ini.isoformat(), aquisitivo_fim.isoformat()),
                    "concessivo_ate": concessivo_fim.isoformat(),
                })
                memoria.append("período aquisitivo mais recente: %s a %s; conceder até %s (CLT, art. 134)" % (aquisitivo_ini.strftime("%d/%m/%Y"), aquisitivo_fim.strftime("%d/%m/%Y"), concessivo_fim.strftime("%d/%m/%Y")))
                fontes.append(prm.fonte("ferias", "periodo_concessivo_meses"))
                if anos >= 2:
                    alertas.append("há %d períodos aquisitivos completos: confirmar se o anterior já foi gozado; período concessivo vencido manda pagar em dobro (CLT, art. 137), que o script não calcula" % anos)
    dados["alertas"] = alertas
    return _resultado(prm, "ferias", dados, memoria, fontes)


# ---------------------------------------------------------------------------
# 13º salário (Leis 4.090/1962 e 4.749/1965)


def avos_13(prm, ano, admissao=None, desligamento=None):
    """Meses do ano com 15 dias ou mais de trabalho (Lei 4.090, art. 1º, § 2º)."""
    minimo = int(prm.par("decimo_terceiro", "dias_para_avo"))
    avos = 0
    for mes in range(1, 13):
        ini = dt.date(ano, mes, 1)
        fim = dt.date(ano, mes, calendar.monthrange(ano, mes)[1])
        if admissao and admissao > ini:
            ini = admissao
        if desligamento and desligamento < fim:
            fim = desligamento
        if fim >= ini and (fim - ini).days + 1 >= minimo:
            avos += 1
    return avos


def decimo_terceiro(prm, salario, ano=None, avos=None, admissao=None, medias=0, dependentes=0, primeira_paga=None):
    salario = _valor(salario, "salário")
    medias = _valor(medias or 0, "médias")
    ano = int(ano or prm.data.year)
    if avos is None:
        avos = avos_13(prm, ano, _data(admissao, "admissão") if admissao else None)
    avos = int(avos)
    if not 0 <= avos <= 12:
        raise ErroDeEntrada("avos do 13º precisam ficar entre 0 e 12")
    tab = prm.tab
    bruto = cf.centavos((salario + medias) * avos / int(prm.par("decimo_terceiro", "avos_no_ano")))
    primeira = cf.centavos(bruto * prm.par("decimo_terceiro", "fracao_adiantamento"))
    if primeira_paga is not None:
        primeira = _valor(primeira_paga, "1ª parcela paga")
    inss = tab.inss(bruto)
    base_ir = max(ZERO, bruto - inss - int(dependentes or 0) * tab.deducao_dependente)
    imposto_tabela = tab._imposto_tabela(cf.centavos(base_ir))
    reducao = min(imposto_tabela, tab.reducao_bruta(bruto))
    irrf = max(ZERO, cf.centavos(imposto_tabela - reducao))
    segunda = bruto - primeira - inss - irrf
    dados = {
        "ano": ano,
        "avos": avos,
        "bruto": bruto,
        "primeira_parcela": primeira,
        "inss": inss,
        "base_irrf": cf.centavos(base_ir),
        "irrf_tabela": imposto_tabela,
        "reducao_lei_15270": imposto_tabela - irrf,
        "irrf": irrf,
        "segunda_parcela": segunda,
        "liquido_total": bruto - inss - irrf,
        "prazo_primeira": "%d-11-30" % ano,
        "prazo_segunda": "%d-12-20" % ano,
    }
    memoria = [
        "bruto = (%s + médias %s) x %d/12 = %s" % (cf.br(salario), cf.br(medias), avos, cf.br(bruto)),
        "1ª parcela = metade do bruto, sem descontos = %s (até 30/11)" % cf.br(primeira),
        "INSS sobre o bruto, em separado = %s" % cf.br(inss),
        "IRRF exclusivo: base = bruto - INSS - %d dependente(s) = %s; tabela %s; redução %s; IRRF %s" % (int(dependentes or 0), cf.br(base_ir), cf.br(imposto_tabela), cf.br(imposto_tabela - irrf), cf.br(irrf)),
        "2ª parcela = bruto - 1ª - INSS - IRRF = %s (até 20/12)" % cf.br(segunda),
    ]
    fontes = [prm.fonte("decimo_terceiro", k) for k in ("avos_no_ano", "dias_para_avo", "fracao_adiantamento", "prazo_primeira_parcela", "prazo_segunda_parcela", "irrf_sem_desconto_simplificado")]
    fontes.append({"parametro": "tabelas INSS e IRRF", "artigo": "inss-%d.json e irrf-%d.json" % (prm.data.year, prm.data.year), "fontes": ["dp:dp-033", "dp:dp-034", "comum:dp-013"]})
    return _resultado(prm, "decimo_terceiro", dados, memoria, fontes)


# ---------------------------------------------------------------------------
# Aviso prévio (CLT, art. 487; Lei 12.506/2011)


def aviso_previo(prm, admissao, desligamento, quem_avisa="empregador"):
    admissao = _data(admissao, "admissão")
    desligamento = _data(desligamento, "data do aviso")
    if desligamento < admissao:
        raise ErroDeEntrada("data do aviso antes da admissão")
    anos = _anos_completos(admissao, desligamento)
    minimo = int(prm.par("aviso_previo", "minimo_dias"))
    if quem_avisa == "empregador":
        dias = min(int(prm.par("aviso_previo", "maximo_dias")), minimo + int(prm.par("aviso_previo", "dias_por_ano")) * anos)
    elif quem_avisa == "empregado":
        dias = minimo
    else:
        raise ErroDeEntrada("quem avisa: empregador ou empregado")
    dados = {
        "anos_completos": anos,
        "quem_avisa": quem_avisa,
        "dias": dias,
        "projecao_ate": (desligamento + dt.timedelta(days=dias)).isoformat(),
    }
    memoria = ["%d ano(s) completo(s) de casa; aviso dado pelo %s: %d dias" % (anos, quem_avisa, dias)]
    if quem_avisa == "empregado":
        memoria.append("no pedido de demissão o empregado deve só os 30 dias; a proporcionalidade da Lei 12.506 é a favor dele")
    fontes = [prm.fonte("aviso_previo", k) for k in ("minimo_dias", "dias_por_ano", "maximo_dias")]
    return _resultado(prm, "aviso_previo", dados, memoria, fontes)


# ---------------------------------------------------------------------------
# Rescisão (motivos sem justa causa, pedido de demissão, acordo e justa causa)


def _avos_ferias(prm, inicio, fim):
    """Avos de férias de inicio a fim: meses cheios + fração de 15 dias ou mais (CLT, art. 146)."""
    if fim < inicio:
        return 0
    meses = 0
    while _mais_meses(inicio, meses + 1) - dt.timedelta(days=1) <= fim:
        meses += 1
    resto_ini = _mais_meses(inicio, meses)
    if fim >= resto_ini and (fim - resto_ini).days + 1 >= int(prm.par("ferias", "fracao_mes_dias")):
        meses += 1
    return min(meses, 12)


def rescisao(prm, admissao, desligamento, salario, motivo, aviso="indenizado", medias=0, faltas=0,
             ferias_vencidas=0, saldo_fgts=None, primeira_13_paga=0):
    if motivo not in MOTIVOS:
        raise ErroDeEntrada("motivo não coberto pelo script (%s): use %s; outros motivos (fim de contrato a prazo, culpa recíproca) a contadora calcula no Domínio" % (motivo, ", ".join(MOTIVOS)))
    if aviso not in AVISOS:
        raise ErroDeEntrada("aviso: %s" % ", ".join(AVISOS))
    admissao = _data(admissao, "admissão")
    desligamento = _data(desligamento, "desligamento")
    if desligamento < admissao:
        raise ErroDeEntrada("desligamento antes da admissão")
    salario = _valor(salario, "salário")
    medias = _valor(medias or 0, "médias")
    remuneracao = salario + medias
    dia = remuneracao / 30
    verbas, memoria, fontes, pendencias = [], [], [], []

    def verba(nome, valor, conta, artigo):
        verbas.append({"verba": nome, "valor": cf.centavos(valor), "conta": conta, "artigo": artigo})

    # saldo de salário (dias do mês, no máximo 30)
    dias_saldo = min(desligamento.day, 30)
    verba("saldo de salário", salario / 30 * dias_saldo, "%s / 30 x %d dias" % (cf.br(salario), dias_saldo), "salário dos dias trabalhados no mês")

    # aviso prévio
    dias_aviso, indenizado = 0, False
    if motivo in ("sem_justa_causa", "acordo"):
        av = aviso_previo(prm, admissao, desligamento, "empregador")["resultado"]
        dias_aviso = av["dias"]
        fontes += [prm.fonte("aviso_previo", k) for k in ("minimo_dias", "dias_por_ano", "maximo_dias")]
        if aviso == "indenizado":
            indenizado = True
            if motivo == "acordo":
                fr = prm.par("rescisao", "fracao_aviso_acordo")
                valor = dia * dias_aviso * fr
                verba("aviso prévio indenizado (metade, acordo)", valor, "%s / 30 x %d dias x 1/2" % (cf.br(remuneracao), dias_aviso), "CLT, art. 484-A, I, a")
                fontes.append(prm.fonte("rescisao", "fracao_aviso_acordo"))
            else:
                verba("aviso prévio indenizado", dia * dias_aviso, "%s / 30 x %d dias" % (cf.br(remuneracao), dias_aviso), "CLT, art. 487; Lei 12.506/2011")
        elif aviso == "trabalhado":
            memoria.append("aviso trabalhado: os dias já entram no saldo de salário; conferir a redução de jornada (CLT, art. 488) no Domínio")
    elif motivo == "pedido_demissao":
        dias_aviso = int(prm.par("aviso_previo", "minimo_dias"))
        if aviso == "nao_cumprido":
            verba("desconto do aviso prévio não cumprido", -(salario / 30 * dias_aviso), "- %s / 30 x %d dias" % (cf.br(salario), dias_aviso), "CLT, art. 487, § 2º")
            pendencias.append("desconto do aviso não cumprido: confirmar que o empregado não foi dispensado do aviso pela empresa")
        dias_aviso = 0
    projecao = desligamento + dt.timedelta(days=dias_aviso) if indenizado else desligamento
    memoria.append("data para avos (com a projeção do aviso indenizado): %s" % projecao.strftime("%d/%m/%Y"))

    # 13º proporcional
    if motivo != "justa_causa":
        total_13 = ZERO
        for ano in range(desligamento.year, projecao.year + 1):
            avos = avos_13(prm, ano, admissao if admissao.year == ano else None, projecao if projecao.year == ano else None)
            if ano == desligamento.year:
                total_13 += remuneracao * avos / 12
                memoria.append("13º de %d: %d/12 avos" % (ano, avos))
            else:
                total_13 += remuneracao * avos / 12
                memoria.append("13º de %d (projeção do aviso): %d/12 avos" % (ano, avos))
        verba("13º salário proporcional", total_13, "%s x avos / 12" % cf.br(remuneracao), "Lei 4.090/1962, arts. 1º e 3º; Súmula 157 do TST no pedido de demissão")
        paga = _valor(primeira_13_paga or 0, "1ª parcela paga")
        if paga > 0:
            verba("desconto da 1ª parcela do 13º já paga", -paga, "valor informado", "Lei 4.749/1965")
        fontes += [prm.fonte("decimo_terceiro", "dias_para_avo")]

    # férias vencidas
    terco = prm.par("ferias", "terco_constitucional")
    dias_direito = prm.dias_ferias(faltas)
    n_venc = int(ferias_vencidas or 0)
    if n_venc:
        valor = remuneracao * n_venc
        verba("férias vencidas", valor, "%s x %d período(s)" % (cf.br(remuneracao), n_venc), "CLT, art. 146, caput")
        verba("1/3 sobre férias vencidas", valor * terco, "férias vencidas / 3", "CF, art. 7º, XVII; Súmula 328 do TST")
        pendencias.append("férias vencidas: se o período concessivo já passou, a CLT, art. 137, manda pagar em dobro; o script não calcula a dobra")
    # férias proporcionais
    if motivo != "justa_causa":
        anos = _anos_completos(admissao, projecao)
        inicio_periodo = _mais_meses(admissao, 12 * anos)
        avos_f = _avos_ferias(prm, inicio_periodo, projecao)
        valor = remuneracao * Decimal(dias_direito) / 30 * avos_f / 12
        verba("férias proporcionais", valor, "%s x %d/30 dias x %d/12 avos" % (cf.br(remuneracao), dias_direito, avos_f), "CLT, art. 146, parágrafo único; Súmulas 171 e 261 do TST")
        verba("1/3 sobre férias proporcionais", valor * terco, "férias proporcionais / 3", "CF, art. 7º, XVII; Súmula 328 do TST")
        memoria.append("férias proporcionais: período aberto desde %s, %d/12 avos, %d dias de direito (%d faltas)" % (inicio_periodo.strftime("%d/%m/%Y"), avos_f, dias_direito, int(faltas)))
        fontes.append(prm.fonte("ferias", "fracao_mes_dias"))
    fontes += [prm.fonte("ferias", "terco_constitucional"), prm.fonte("ferias", "dias_por_faltas")]

    # multa do FGTS
    multa = None
    if motivo in ("sem_justa_causa", "acordo"):
        chave = "multa_fgts_sem_justa_causa" if motivo == "sem_justa_causa" else "multa_fgts_acordo"
        aliquota = prm.par("rescisao", chave)
        fontes.append(prm.fonte("rescisao", chave))
        if saldo_fgts is None:
            pendencias.append("saldo do FGTS para fins rescisórios não informado: multa não calculada (pegar no FGTS Digital ou no Domínio)")
        else:
            saldo = _valor(saldo_fgts, "saldo do FGTS")
            multa = cf.centavos(saldo * aliquota)
            memoria.append("multa do FGTS = %s x %s = %s (paga por guia no FGTS Digital, fora do TRCT)" % (cf.br(saldo), cf.pct(aliquota), cf.br(multa)))

    prazo = desligamento + dt.timedelta(days=int(prm.par("rescisao", "prazo_pagamento_dias")))
    fontes.append(prm.fonte("rescisao", "prazo_pagamento_dias"))
    total = sum((v["valor"] for v in verbas), ZERO)
    dados = {
        "motivo": motivo,
        "aviso": aviso,
        "admissao": admissao.isoformat(),
        "desligamento": desligamento.isoformat(),
        "dias_aviso": dias_aviso if motivo != "pedido_demissao" else int(prm.par("aviso_previo", "minimo_dias")),
        "projecao_aviso_ate": projecao.isoformat(),
        "verbas": verbas,
        "total_bruto_verbas": total,
        "multa_fgts": multa,
        "pagamento_ate": prazo.isoformat(),
        "pendencias": pendencias,
    }
    memoria.append("pagamento das verbas até %s (10 dias do término, CLT, art. 477, § 6º)" % prazo.strftime("%d/%m/%Y"))
    return _resultado(prm, "rescisao", dados, memoria, fontes)


# ---------------------------------------------------------------------------
# Horas extras e DSR (CLT, art. 59; Lei 605/1949)


def dsr(prm, valor, dias_uteis, domingos_feriados):
    valor = _valor(valor, "valor variável")
    dias_uteis = int(dias_uteis)
    if dias_uteis <= 0:
        raise ErroDeEntrada("dias úteis precisa ser maior que zero")
    resultado = cf.centavos(valor / dias_uteis * int(domingos_feriados))
    dados = {"valor_variavel": valor, "dias_uteis": dias_uteis, "domingos_feriados": int(domingos_feriados), "dsr": resultado}
    memoria = ["DSR = %s / %d dias úteis x %d domingos e feriados = %s" % (cf.br(valor), dias_uteis, int(domingos_feriados), cf.br(resultado))]
    return _resultado(prm, "dsr", dados, memoria, [prm.fonte("dsr", "formula")])


def divisor_legal(prm, data):
    """Divisor legal do salário-hora na data (220 até 15/12/2026, 210 até 15/12/2027, 200 depois; Decreto 13.173/2026)."""
    item = prm.p["horas_extras"]["divisor_legal"]
    faixa = _faixa_vigente(item, data, "horas_extras.divisor_legal")
    return _num(faixa["valor"], "horas_extras.divisor_legal"), faixa


def horas_extras(prm, salario, horas, adicional=None, divisor=None, jornada_semanal=None, dias_uteis=None, domingos_feriados=None,
                 data_referencia=None):
    """Horas extras com o divisor da data. Vale o menor divisor entre o legal da data, o da jornada contratual e o
    informado (CCT ou contrato): o mais favorável ao empregado (Decreto 13.173/2026, art. 5º, parágrafo único)."""
    salario = _valor(salario, "salário")
    horas = _valor(horas, "horas")
    minimo = prm.par("horas_extras", "adicional_minimo")
    adicional = _num(adicional, "adicional") if adicional is not None else minimo
    if adicional > 1:
        adicional = adicional / 100
    if adicional < minimo:
        raise ErroDeEntrada("adicional de %s abaixo do mínimo legal de %s (CLT, art. 59, § 1º)" % (cf.pct(adicional), cf.pct(minimo)))
    ref = _data(data_referencia, "data de referência") if data_referencia else prm.data
    legal, faixa = divisor_legal(prm, ref)
    alertas = []
    candidatos = [(legal, "legal em %s (%s)" % (ref.strftime("%d/%m/%Y"), faixa["artigo"]))]
    if jornada_semanal:
        jornada = Decimal(str(jornada_semanal))
        candidatos.append((jornada / 6 * 30, "jornada contratual de %sh (%s / 6 x 30)" % (_n(jornada), _n(jornada))))
    if divisor is not None:
        candidatos.append((_num(divisor, "divisor"), "informado (CCT ou contrato)"))
    escolhido, origem = min(candidatos, key=lambda c: c[0])
    for valor_c, origem_c in candidatos:
        if valor_c > escolhido:
            alertas.append("divisor %s (%s) é maior que %s (%s): vale o mais favorável ao empregado (Decreto 13.173/2026, art. 5º, parágrafo único)"
                           % (_n(valor_c), origem_c, _n(escolhido), origem))
    alertas.append("divisor %s (%s); conferir se a CCT do cliente traz divisor menor" % (_n(escolhido), origem))
    if not data_referencia:
        fim_mes = _mais_meses(prm.data.replace(day=1), 1) - dt.timedelta(days=1)
        for v in prm.p["horas_extras"]["divisor_legal"]["vigencias"]:
            ini = dt.date.fromisoformat(v["inicio"]) if v.get("inicio") else None
            if ini and prm.data < ini <= fim_mes:
                alertas.append("a partir de %s o divisor legal passa a %s (%s): calcule à parte as horas feitas desde essa data (--data-referencia)"
                               % (ini.strftime("%d/%m/%Y"), v["valor"], v["artigo"]))
    divisor = escolhido
    hora = salario / divisor
    valor = cf.centavos(hora * (1 + adicional) * horas)
    dados = {"valor_hora": cf.centavos(hora), "divisor": divisor, "divisor_legal": legal, "data_referencia": ref.isoformat(),
             "adicional": adicional, "horas": horas, "valor_horas_extras": valor, "alertas": alertas}
    memoria = ["divisor = menor entre %s = %s" % ("; ".join("%s (%s)" % (_n(v), o) for v, o in candidatos), _n(divisor)),
               "hora normal = %s / %s = %s" % (cf.br(salario), _n(divisor), cf.br(hora)),
               "horas extras = hora x (1 + %s) x %s h = %s" % (cf.pct(adicional), _n(horas), cf.br(valor))]
    fontes = [prm.fonte("horas_extras", "adicional_minimo"), prm.fonte("horas_extras", "divisor_formula"),
              {"parametro": "horas_extras.divisor_legal", "artigo": faixa["artigo"], "fontes": faixa.get("confirmado_por", [])},
              prm.fonte("horas_extras", "divisor_mais_favoravel")]
    if dias_uteis:
        d = dsr(prm, valor, dias_uteis, domingos_feriados or 0)["resultado"]["dsr"]
        dados["dsr_sobre_extras"] = d
        memoria.append("DSR sobre as extras = %s / %s x %s = %s" % (cf.br(valor), dias_uteis, domingos_feriados or 0, cf.br(d)))
        fontes.append(prm.fonte("dsr", "formula"))
    return _resultado(prm, "horas_extras", dados, memoria, fontes)


def hora_minima(prm, data_referencia=None):
    """Salário mínimo do ano dividido pelo divisor legal da data (conta de conferência do horista, DP-04)."""
    ref = _data(data_referencia, "data de referência") if data_referencia else prm.data
    legal, faixa = divisor_legal(prm, ref)
    sm = prm.salario_minimo
    hora = cf.centavos(sm / legal)
    dados = {"salario_minimo": sm, "divisor_legal": legal, "data_referencia": ref.isoformat(), "hora_minima": hora,
             "alertas": ["LACUNA DE FONTE OFICIAL: não há ato que diga se o valor-hora do salário mínimo sobe com o divisor 210; "
                         "o decreto do salário mínimo traz o valor por hora (R$ 7,37 em 2026, dp:dp-035). Pare e chame a contadora antes de usar o valor com divisor 210."]
             if legal != 220 else []}
    memoria = ["hora mínima = %s / %s = %s" % (cf.br(sm), _n(legal), cf.br(hora))]
    fontes = [{"parametro": "salario_minimo", "artigo": "decreto do salário mínimo do ano", "fontes": prm.v["salario_minimo"].get("confirmado_por", [])},
              {"parametro": "horas_extras.divisor_legal", "artigo": faixa["artigo"], "fontes": faixa.get("confirmado_por", [])}]
    return _resultado(prm, "hora_minima", dados, memoria, fontes)


def licenca_paternidade(pasta, inicio, empresa_cidada=False):
    """Dias de licença e salário-paternidade pela data de início e fim da estabilidade (Lei 15.371/2026)."""
    pasta = Path(pasta) if pasta else cf.DADOS_PADRAO
    p = json.loads((pasta / "parametros-trabalhistas.json").read_text(encoding="utf-8"))
    lp = p["licenca_paternidade"]
    inicio = _data(inicio, "início da licença")
    faixa = _faixa_vigente(lp, inicio, "licenca_paternidade")
    dias = int(_num(faixa["valor"], "licenca_paternidade"))
    extra = int(_num(lp["empresa_cidada_dias_a_mais"]["valor"], "empresa_cidada")) if empresa_cidada else 0
    total = dias + extra
    fim = inicio + dt.timedelta(days=total - 1)
    estab = _mais_meses(fim, int(_num(lp["estabilidade_meses_apos_fim"]["valor"], "estabilidade")))
    ids = []
    for item in (faixa, lp["estabilidade_meses_apos_fim"]) + ((lp["empresa_cidada_dias_a_mais"],) if empresa_cidada else ()):
        for i in item.get("confirmado_por", []):
            if i not in ids:
                ids.append(i)
    dados = {"inicio": inicio.isoformat(), "dias_lei": dias, "dias_empresa_cidada": extra, "dias_total": total,
             "fim_licenca": fim.isoformat(), "estabilidade_ate": estab.isoformat(),
             "quem_paga": "a empresa paga o salário-paternidade na folha e pede o reembolso à Previdência (Lei 8.213, art. 73-D)",
             "alertas": ["dispensa sem justa causa vedada até %s; dispensa que frustre a licença gera indenização em dobro (Lei 15.371/2026, art. 4º)" % estab.strftime("%d/%m/%Y")]}
    memoria = ["dias = %d (%s)%s = %d" % (dias, faixa["artigo"], " + %d da Empresa Cidadã" % extra if extra else "", total),
               "fim = %s + %d dias - 1 = %s; estabilidade até 1 mês depois = %s" % (inicio.strftime("%d/%m/%Y"), total, fim.strftime("%d/%m/%Y"), estab.strftime("%d/%m/%Y"))]
    return {"calculo": "licenca_paternidade", "resultado": dados, "memoria": memoria, "fontes": ids,
            "dados": ["dados/parametros-trabalhistas.json"],
            "ressalvas": ["o reembolso do salário-paternidade depende de regulamento da Previdência (Lei 8.213, art. 73-D, § 1º): conferir como compensar antes da primeira competência de 2027"]}


def cpp_cprb(pasta, competencia, folha=None):
    """Contribuição patronal sobre a folha de quem optou pela CPRB, na reoneração gradual (Lei 14.973/2024)."""
    pasta = Path(pasta) if pasta else cf.DADOS_PADRAO
    data = cf._competencia(competencia)
    caminho = pasta / ("cprb-%d.json" % data.year)
    if not caminho.is_file():
        raise SemTabelaVigente("falta %s para a competência %s (a partir de 2028 a folha volta aos 20%% cheios; conferir a lei)" % (caminho.name, data.strftime("%Y-%m")))
    d = json.loads(caminho.read_text(encoding="utf-8"))
    cf._vigente(d, data, caminho.name)
    cheia = _num(d["aliquota_cheia_art22"]["valor"], "aliquota_cheia_art22")
    fracao = _num(d["fracao_folha"]["valor"], "fracao_folha")
    aliq = cheia * fracao
    dados = {"competencia": data.strftime("%Y-%m"), "aliquota_folha": aliq, "fracao_folha": fracao, "fracao_cprb": _num(d["fracao_cprb"]["valor"], "fracao_cprb"),
             "decimo_terceiro_sem_contribuicao": d["decimo_terceiro_sem_contribuicao_na_substituicao"]["valor"] == "sim",
             "alertas": ["só para empresa dos setores da Lei 12.546/2011 que optou pela CPRB no ano; sem a opção, a parte da empresa é de %s" % cf.pct(cheia)]}
    memoria = ["alíquota sobre a folha = %s x %s = %s (%s)" % (cf.pct(cheia), _n(fracao), cf.pct(aliq), d["fracao_folha"]["artigo"]),
               "CPRB = alíquota cheia da atividade x %s (%s)" % (_n(dados["fracao_cprb"]), d["fracao_cprb"]["artigo"])]
    if folha is not None:
        base = _valor(folha, "folha")
        dados["folha"] = base
        dados["contribuicao_folha"] = cf.centavos(base * aliq)
        memoria.append("contribuição sobre a folha = %s x %s = %s" % (cf.br(base), cf.pct(aliq), cf.br(dados["contribuicao_folha"])))
    ids = []
    for f in d["fontes"]:
        ids.append(f["id"])
    return {"calculo": "cpp_cprb", "resultado": dados, "memoria": memoria, "fontes": ids, "dados": ["dados/" + caminho.name],
            "ressalvas": ["a alíquota cheia da CPRB depende da atividade (Lei 12.546/2011, arts. 7º-A e 8º-A) e do CNAE: o script não a escolhe",
                          "RAT/FAP e terceiros não mudam com a reoneração: seguem no Domínio"]}


# ---------------------------------------------------------------------------
# Adiantamento salarial (percentual do parâmetro do cliente, DP-26)


def adiantamento(prm, salario, percentual, dias=None):
    salario = _valor(salario, "salário")
    perc = _num(percentual, "percentual")
    if perc > 1:
        perc = perc / 100
    if not ZERO < perc <= 1:
        raise ErroDeEntrada("percentual do adiantamento fora de 0 a 100%")
    base = salario
    memoria = []
    if dias is not None:
        base = salario / 30 * int(dias)
        memoria.append("proporcional: %s / 30 x %d dias = %s" % (cf.br(salario), int(dias), cf.br(base)))
    valor = cf.centavos(base * perc)
    memoria.append("adiantamento = %s x %s = %s" % (cf.br(base), cf.pct(perc), cf.br(valor)))
    dados = {"salario": salario, "percentual": perc, "dias": dias, "adiantamento": valor}
    fontes = [{"parametro": "percentual do adiantamento", "artigo": "parâmetro do cliente no Domínio (DP-26) ou cláusula da CCT; não é número de lei", "fontes": []}]
    return _resultado(prm, "adiantamento", dados, memoria, fontes)


# ---------------------------------------------------------------------------
# Vale-transporte (Lei 7.418/1985, art. 4º, parágrafo único)


def vale_transporte(prm, salario, custo=None, tarifa=None, viagens_dia=None, dias=None):
    salario = _valor(salario, "salário básico")
    memoria = []
    if custo is None:
        if tarifa is None or viagens_dia is None or dias is None:
            raise ErroDeEntrada("informe o custo do mês ou tarifa, viagens por dia e dias")
        tarifa = _valor(tarifa, "tarifa")
        vales = int(viagens_dia) * int(dias)
        custo = tarifa * vales
        memoria.append("vales = %d por dia x %d dias = %d; custo = %d x %s = %s" % (int(viagens_dia), int(dias), vales, vales, cf.br(tarifa), cf.br(custo)))
    else:
        custo = _valor(custo, "custo")
        vales = None
    teto_aliq = prm.par("vale_transporte", "teto_desconto_salario_basico")
    teto = cf.centavos(salario * teto_aliq)
    desconto = min(teto, cf.centavos(custo))
    empresa = cf.centavos(custo) - desconto
    memoria.append("teto do desconto = %s x %s = %s; desconto = menor entre teto e custo = %s; empresa paga %s" % (cf.br(salario), cf.pct(teto_aliq), cf.br(teto), cf.br(desconto), cf.br(empresa)))
    dados = {"vales": vales, "custo": cf.centavos(custo), "teto_desconto": teto, "desconto_empregado": desconto, "parte_empresa": empresa}
    return _resultado(prm, "vale_transporte", dados, memoria, [prm.fonte("vale_transporte", "teto_desconto_salario_basico")])


# ---------------------------------------------------------------------------
# Salário-família (valores do ano)


def salario_familia(prm, remuneracao, filhos):
    remuneracao = _valor(remuneracao, "remuneração")
    filhos = int(filhos)
    cota = _num(prm.v["salario_familia"]["cota"]["valor"], "salario_familia.cota")
    limite = _num(prm.v["salario_familia"]["remuneracao_maxima"]["valor"], "salario_familia.remuneracao_maxima")
    tem_direito = remuneracao <= limite
    total = cf.centavos(cota * filhos) if tem_direito else ZERO
    memoria = ["remuneração %s %s limite %s" % (cf.br(remuneracao), "até o" if tem_direito else "acima do", cf.br(limite)),
               "salário-família = %d filho(s) x %s = %s" % (filhos, cf.br(cota), cf.br(total))]
    dados = {"remuneracao": remuneracao, "filhos": filhos, "cota": cota, "limite": limite, "tem_direito": tem_direito, "salario_familia": total,
             "alertas": ["a idade de cada filho e a certidão a contadora confere (idade limite ainda é LACUNA DE FONTE OFICIAL em dados/valores-%d.json)" % prm.data.year]}
    fontes = [{"parametro": "salario_familia", "artigo": "valores do ano", "fontes": prm.v["salario_familia"]["cota"]["confirmado_por"]}]
    return _resultado(prm, "salario_familia", dados, memoria, fontes)


# ---------------------------------------------------------------------------
# Pró-labore (Lei 8.212/1991) e Fator R (LC 123/2006)


def pro_labore(prm, valor, dependentes=0, anexo=None):
    valor = _valor(valor, "pró-labore")
    tab = prm.tab
    alertas = []
    if valor < prm.salario_minimo:
        alertas.append("pró-labore abaixo do salário mínimo de %s (%s): o POP DP-34 diz que nunca pode ser menor; conferir" % (prm.data.year, cf.br(prm.salario_minimo)))
    aliquota = prm.par("pro_labore", "aliquota_retida")
    base = min(valor, tab.teto_inss)
    inss = cf.centavos(base * aliquota)
    ir = tab.irrf(valor, inss, dependentes)
    liquido = valor - inss - ir["imposto"]
    anexos_das = [a.strip() for a in prm.p["pro_labore"]["cpp_dentro_do_das_anexos"]["valor"].split(",")]
    cpp, nota_cpp = None, None
    if anexo:
        anexo = str(anexo).upper()
        if anexo in anexos_das:
            cpp = ZERO
            nota_cpp = "Simples no Anexo %s: a parte da empresa (CPP) vai dentro do DAS" % anexo
        else:
            cpp = cf.centavos(valor * prm.par("pro_labore", "aliquota_empresa"))
            nota_cpp = "parte da empresa de %s sobre o pró-labore (%s)" % (cf.pct(prm.par("pro_labore", "aliquota_empresa")), "Simples no Anexo IV" if anexo == "IV" else "fora do Simples")
    venc = _mais_meses(prm.data, 1).replace(day=int(prm.par("pro_labore", "dia_vencimento")))
    dados = {
        "pro_labore": valor,
        "base_inss": base,
        "inss_retido": inss,
        "irrf": ir["imposto"],
        "irrf_modalidade": ir["modalidade"],
        "irrf_reducao_lei_15270": ir["reducao"],
        "liquido": liquido,
        "cpp_empresa": cpp,
        "nota_cpp": nota_cpp,
        "vencimento_guia": venc.isoformat(),
        "alertas": alertas,
    }
    memoria = ["INSS = %s x %s = %s (base limitada ao teto %s)" % (cf.br(base), cf.pct(aliquota), cf.br(inss), cf.br(tab.teto_inss)),
               "IRRF (%s) = %s, redução da Lei 15.270 de %s" % (ir["modalidade"], cf.br(ir["imposto"]), cf.br(ir["reducao"])),
               "líquido = %s" % cf.br(liquido),
               "guia vence em %s" % venc.strftime("%d/%m/%Y")]
    if nota_cpp:
        memoria.append(nota_cpp + ": " + cf.br(cpp))
    fontes = [prm.fonte("pro_labore", "aliquota_retida"), prm.fonte("pro_labore", "dia_vencimento"),
              {"parametro": "tabelas INSS e IRRF", "artigo": "teto do INSS e IRRF mensal", "fontes": ["dp:dp-033", "dp:dp-034", "comum:dp-013"]}]
    if anexo:
        fontes += [prm.fonte("pro_labore", "cpp_dentro_do_das_anexos"), prm.fonte("pro_labore", "aliquota_empresa")]
    return _resultado(prm, "pro_labore", dados, memoria, fontes)


def fator_r(prm, folha_12m, receita_12m, faturamento_mes=None):
    folha = _valor(folha_12m, "folha de 12 meses")
    receita = _valor(receita_12m, "receita de 12 meses")
    if receita <= 0:
        raise ErroDeEntrada("receita de 12 meses precisa ser maior que zero")
    limite = prm.par("fator_r", "limite")
    razao = folha / receita
    minima = cf.centavos(receita * limite)
    falta = max(ZERO, minima - folha)
    dados = {
        "folha_12m": folha,
        "receita_12m": receita,
        "fator_r": razao.quantize(Decimal("0.0001")),
        "limite": limite,
        "anexo": "III" if razao >= limite else "V",
        "folha_minima_12m": minima,
        "falta_na_folha_12m": falta,
    }
    memoria = ["Fator R = folha 12 meses %s / receita 12 meses %s = %s%%" % (cf.br(folha), cf.br(receita), (razao * 100).quantize(Decimal("0.01"))),
               "%s 28%%: atividade no Anexo %s" % ("igual ou acima de" if razao >= limite else "abaixo de", dados["anexo"])]
    if falta:
        memoria.append("faltam %s de folha nos 12 meses para chegar a 28%%" % cf.br(falta))
    if faturamento_mes is not None:
        fat = _valor(faturamento_mes, "faturamento do mês")
        regra = cf.centavos(fat * limite)
        dados["pro_labore_regra_pratica"] = regra
        memoria.append("regra prática do DP-32: pró-labore = 28%% do faturamento do mês = %s (não substitui o Fator R dos 12 meses, que o Fiscal confere)" % cf.br(regra))
    dados["alertas"] = ["a folha do Fator R inclui salários, pró-labore e encargos (CPP e FGTS) dos 12 meses; o Fiscal confere a soma no PGDAS-D"]
    return _resultado(prm, "fator_r", dados, memoria, [prm.fonte("fator_r", "limite")])


# ---------------------------------------------------------------------------
# Preço do Raio-X 6x1 (régua interna do DPE-02)


def preco_raio_x(pasta, funcionarios, implantacao=False, ccts=1):
    pasta = Path(pasta) if pasta else cf.DADOS_PADRAO
    r = json.loads((pasta / "regua-raio-x.json").read_text(encoding="utf-8"))
    n = int(funcionarios)
    if n <= 0:
        raise ErroDeEntrada("número de funcionários precisa ser maior que zero")
    rev = r["revisao"]
    revisao = Decimal(rev["base"]) + max(0, n - int(rev["funcionarios_na_base"])) * Decimal(rev["por_funcionario_adicional"])
    memoria = ["revisão = R$ 500 + (%d - 5) x R$ 50 = %s" % (n, cf.br(revisao)) if n > 5 else "revisão = R$ 500 (até 5 funcionários)"]
    preco = revisao
    if implantacao:
        preco += Decimal(r["implantacao_adicional"])
        memoria.append("com implantação: + R$ 300 = %s" % cf.br(preco))
    alertas = []
    if int(ccts) > 1:
        preco = cf.centavos(preco * (1 + Decimal(r["mais_de_uma_cct"]["acrescimo"])))
        memoria.append("mais de uma CCT: + 20%% = %s (o POP diz 'cerca de'; a contadora confirma)" % cf.br(preco))
        alertas.append("acréscimo de 20% por mais de uma CCT é 'cerca de' no POP: confirmar")
    ac = r["acompanhamento"]
    acompanhamento = Decimal(ac["base"]) + max(0, n - int(ac["funcionarios_na_base"])) * Decimal(ac["por_funcionario_adicional"])
    pagamento = "à vista no aceite" if preco <= Decimal(r["pagamento"]["a_vista_ate"]) else "50% no aceite + 50% na entrega"
    dados = {"funcionarios": n, "revisao": revisao, "implantacao": bool(implantacao), "ccts": int(ccts), "preco": preco,
             "acompanhamento_mensal_sugerido": acompanhamento, "pagamento": pagamento, "alertas": alertas}
    memoria.append("acompanhamento sugerido = R$ 150 + R$ 10 por funcionário acima de 10 = %s/mês" % cf.br(acompanhamento))
    return {"calculo": "preco_raio_x", "resultado": dados, "memoria": memoria, "fontes": [],
            "fonte_interna": r["fonte_interna"], "dados": ["dados/regua-raio-x.json"],
            "ressalvas": ["preço interno do método (DPE-02); margem conferida no FIN-03 antes de enviar a proposta"]}


# ---------------------------------------------------------------------------
# Jornada e escala (CLT, arts. 58, 59, 66 e 71; EC 141/2026)

DIAS_SEMANA = ("seg", "ter", "qua", "qui", "sex", "sab", "dom")


def _minutos(hhmm, campo):
    try:
        h, m = hhmm.strip().split(":")
        h, m = int(h), int(m)
    except ValueError as erro:
        raise ErroDeEntrada("%s: horário deve ser HH:MM, veio %r" % (campo, hhmm)) from erro
    if not (0 <= h <= 24 and 0 <= m < 60) or h * 60 + m > 24 * 60:
        raise ErroDeEntrada("%s: horário fora do dia: %r" % (campo, hhmm))
    return h * 60 + m


def _hm(minutos):
    return "%dh%02d" % divmod(int(minutos), 60)


def ler_escala(itens):
    """Lê ['seg-sex=08:00-12:00,13:00-17:00', 'sab=08:00-12:00'] em {dia: [(inicio, fim)]}."""
    escala = {}
    for item in itens:
        if "=" not in item:
            raise ErroDeEntrada("dia deve vir como dia=HH:MM-HH:MM[,HH:MM-HH:MM]: %r" % item)
        dias, periodos = item.split("=", 1)
        dias = dias.strip().lower()
        if "-" in dias:
            a, b = dias.split("-", 1)
            if a not in DIAS_SEMANA or b not in DIAS_SEMANA or DIAS_SEMANA.index(a) > DIAS_SEMANA.index(b):
                raise ErroDeEntrada("intervalo de dias inválido: %r (use seg, ter, qua, qui, sex, sab, dom)" % dias)
            lista = DIAS_SEMANA[DIAS_SEMANA.index(a):DIAS_SEMANA.index(b) + 1]
        else:
            if dias not in DIAS_SEMANA:
                raise ErroDeEntrada("dia inválido: %r (use seg, ter, qua, qui, sex, sab, dom)" % dias)
            lista = (dias,)
        faixas = []
        for per in periodos.split(","):
            if "-" not in per:
                raise ErroDeEntrada("período deve ser HH:MM-HH:MM: %r" % per)
            ini, fim = per.split("-", 1)
            ini, fim = _minutos(ini, dias), _minutos(fim, dias)
            if fim <= ini:
                raise ErroDeEntrada("%s: período %r passa da meia-noite ou está invertido; o script não trata turno que vira o dia" % (dias, per))
            faixas.append((ini, fim))
        faixas.sort()
        for (_, f1), (i2, _) in zip(faixas, faixas[1:]):
            if i2 < f1:
                raise ErroDeEntrada("%s: períodos sobrepostos" % dias)
        for d in lista:
            if d in escala:
                raise ErroDeEntrada("dia %s informado duas vezes" % d)
            escala[d] = faixas
    if not escala:
        raise ErroDeEntrada("escala vazia")
    return escala


def _faixa_vigente(item, data, campo):
    for v in item["vigencias"]:
        ini = dt.date.fromisoformat(v["inicio"]) if v.get("inicio") else None
        fim = dt.date.fromisoformat(v["fim"]) if v.get("fim") else None
        if (ini is None or data >= ini) and (fim is None or data <= fim):
            return v
    raise SemTabelaVigente("%s sem faixa para %s" % (campo, data.isoformat()))


def jornada(pasta, dias, data=None):
    """Horas por dia e por semana, intervalos, interjornada e repousos contra o limite da data."""
    pasta = Path(pasta) if pasta else cf.DADOS_PADRAO
    caminho = pasta / "parametros-trabalhistas.json"
    p = json.loads(caminho.read_text(encoding="utf-8"))
    data = _data(data, "data") if data else dt.date.today()
    cf._vigente(p, max(data, dt.date.fromisoformat(p["vigencia"]["inicio"])), caminho.name)
    j = p["jornada"]
    escala = ler_escala(dias) if not isinstance(dias, dict) else dias
    lim_dia = _num(j["limite_diario_horas"]["valor"], "jornada.limite_diario_horas") * 60
    max_dia = _num(j["maximo_diario_com_extras_horas"]["valor"], "jornada.maximo_diario_com_extras_horas") * 60
    inter = _num(j["interjornada_horas"]["valor"], "jornada.interjornada_horas") * 60
    faixas_int = [(_num(f["acima_de_horas"], "intervalo") * 60, _num(f["minimo_minutos"], "intervalo")) for f in j["intervalo_intrajornada"]["faixas"]]
    sem = _faixa_vigente(j["limite_semanal_horas"], data, "jornada.limite_semanal_horas")
    rep = _faixa_vigente(j["repousos_semanais_dias"], data, "jornada.repousos_semanais_dias")
    lim_sem = _num(sem["valor"], "limite_semanal") * 60
    repousos_min = int(_num(rep["valor"], "repousos"))
    tol = None
    if j.get("tolerancia_diaria_sem_acordo"):
        try:
            tol = _faixa_vigente(j["tolerancia_diaria_sem_acordo"], data, "jornada.tolerancia_diaria_sem_acordo")
        except SemTabelaVigente:
            tol = None
    n_dias = len([d for d in DIAS_SEMANA if d in escala])
    lim_tol = _num(tol["valor"], "tolerancia") * 60 if tol and n_dias <= int(tol["dias_por_semana_maximo"]) else None
    alertas, por_dia, total = [], [], 0
    for d in DIAS_SEMANA:
        if d not in escala:
            continue
        faixas = escala[d]
        trab = sum(f - i for i, f in faixas)
        pausas = [i2 - f1 for (_, f1), (i2, _) in zip(faixas, faixas[1:])]
        maior = max(pausas) if pausas else 0
        total += trab
        a_dia = []
        if trab > max_dia:
            a_dia.append("%s: %s passa de %s por dia (8 horas mais 2 extras, CLT art. 59): pare e chame a contadora" % (d, _hm(trab), _hm(max_dia)))
        elif lim_tol is not None and trab <= lim_tol:
            a_dia.append("%s: %s passa de %s por dia: sem acordo coletivo sobre a nova jornada, até %s por dia em até %s dias é permitido sem hora extra pelos minutos a mais até %s (%s); com acordo, vale o acordo"
                         % (d, _hm(trab), _hm(lim_dia), _hm(lim_tol), tol["dias_por_semana_maximo"], dt.date.fromisoformat(tol["fim"]).strftime("%d/%m/%Y"), tol["artigo"]))
        elif trab > lim_dia:
            a_dia.append("%s: %s passa de %s por dia: só com acordo de compensação ou banco de horas (CLT art. 59) ou como hora extra" % (d, _hm(trab), _hm(lim_dia)))
        for acima, minimo in faixas_int:
            if trab > acima:
                if maior < minimo:
                    a_dia.append("%s: %s de trabalho com maior intervalo de %s; o mínimo é %s (CLT art. 71, artigo não lido pela base)" % (d, _hm(trab), _hm(maior), _hm(minimo)))
                break
        alertas += a_dia
        por_dia.append({"dia": d, "periodos": ["%02d:%02d-%02d:%02d" % (divmod(i, 60) + divmod(f, 60)) for i, f in faixas],
                        "trabalhado": _hm(trab), "minutos": trab, "maior_intervalo": _hm(maior), "alertas": a_dia})
    trabalhados = [d for d in DIAS_SEMANA if d in escala]
    for n, d in enumerate(DIAS_SEMANA):
        prox = DIAS_SEMANA[(n + 1) % 7]
        if d in escala and prox in escala:
            folga = 24 * 60 - escala[d][-1][1] + escala[prox][0][0]
            if folga < inter:
                alertas.append("%s para %s: %s entre jornadas; o mínimo é %s (CLT art. 66, artigo não lido pela base)" % (d, prox, _hm(folga), _hm(inter)))
    repousos = 7 - len(trabalhados)
    if total > lim_sem:
        alertas.append("semana de %s passa do limite de %s em %s (%s)" % (_hm(total), _hm(lim_sem), data.strftime("%d/%m/%Y"), sem["artigo"]))
    if repousos < repousos_min:
        alertas.append("%d dia(s) de repouso na semana; o mínimo é %d em %s (%s); só com norma coletiva vale a média do mês (Portaria MTE 2.041/2026, art. 4º, § 3º): use jornada-mes"
                       % (repousos, repousos_min, data.strftime("%d/%m/%Y"), rep["artigo"]))
    marcos = []
    for item, nome in ((j["limite_semanal_horas"], "limite semanal"), (j["repousos_semanais_dias"], "repousos")):
        for v in item["vigencias"]:
            if v.get("inicio") and dt.date.fromisoformat(v["inicio"]) > data:
                ok = total <= _num(v["valor"], nome) * 60 if nome == "limite semanal" else repousos >= int(_num(v["valor"], nome))
                marcos.append({"a_partir_de": v["inicio"], "regra": "%s: %s" % (nome, v["valor"] + (" horas" if nome == "limite semanal" else " dia(s)")),
                               "escala_atende": ok, "artigo": v["artigo"]})
    marcos.sort(key=lambda m: m["a_partir_de"])
    dados = {"data_referencia": data.isoformat(), "escala": "%dx%d" % (len(trabalhados), repousos),
             "dias_trabalhados": trabalhados, "repousos_na_semana": repousos, "repousos_minimos": repousos_min,
             "semana": _hm(total), "semana_minutos": total, "limite_semanal": _hm(lim_sem),
             "excede_semana_em": _hm(max(0, total - lim_sem)), "por_dia": por_dia, "proximas_regras": marcos,
             "alertas": alertas}
    memoria = ["semana = soma dos períodos de cada dia = %s; limite em %s = %s (%s)" % (_hm(total), data.strftime("%d/%m/%Y"), _hm(lim_sem), sem["artigo"]),
               "repousos = 7 - %d dias trabalhados = %d; mínimo %d (%s)" % (len(trabalhados), repousos, repousos_min, rep["artigo"])]
    ids = []
    for item in (j["limite_diario_horas"], j["maximo_diario_com_extras_horas"], sem, rep, j["intervalo_intrajornada"], j["interjornada_horas"]) + ((tol,) if lim_tol is not None else ()):
        for i in item.get("confirmado_por", []):
            if i not in ids:
                ids.append(i)
    return {"calculo": "jornada", "resultado": dados, "memoria": memoria, "fontes": ids,
            "dados": ["dados/parametros-trabalhistas.json"],
            "ressalvas": list(p.get("ressalvas", [])) + [
                "EC 141/2026, art. 5º: lei complementar pode dar transição a MEI, ME e EPP (não editada em 30/11/2026); conferir antes de aplicar a data a esses clientes",
                "a CCT do cliente pode ter regra própria de compensação; o script não lê a CCT",
                "trabalho noturno e turno que vira o dia não são tratados; 12x36, turnos de revezamento e escalas de mais de uma semana vão pela média do mês (jornada-mes, Decreto 13.173/2026)",
                "a tolerância de 8h24 por dia vem de cautelar do STF (ADIs 8.041 e 8.042) ainda sem referendo do plenário: conferir no STF antes de entregar"]}


def jornada_mes(pasta, competencia, horas_no_mes, repousos_no_mes, maior_sequencia_trabalho=None, data=None):
    """Limite semanal e 2 repousos pela média do mês-calendário (Decreto 13.173/2026, arts. 2º e 3º; Portaria MTE 2.041/2026).

    Para 12x36, turnos de revezamento e regime compensatório por norma coletiva. Semanas do mês = dias do mês / 7.
    """
    pasta = Path(pasta) if pasta else cf.DADOS_PADRAO
    p = json.loads((pasta / "parametros-trabalhistas.json").read_text(encoding="utf-8"))
    j = p["jornada"]
    mes = cf._competencia(competencia)
    dias_mes = calendar.monthrange(mes.year, mes.month)[1]
    ref = _data(data, "data") if data else mes.replace(day=dias_mes)
    sem = _faixa_vigente(j["limite_semanal_horas"], ref, "jornada.limite_semanal_horas")
    rep = _faixa_vigente(j["repousos_semanais_dias"], ref, "jornada.repousos_semanais_dias")
    horas = _valor(horas_no_mes, "horas no mês")
    repousos = int(repousos_no_mes)
    if repousos < 0 or repousos > dias_mes:
        raise ErroDeEntrada("repousos no mês fora de 0 a %d" % dias_mes)
    semanas = Decimal(dias_mes) / 7
    media_horas = (horas / semanas).quantize(Decimal("0.01"), ROUND_HALF_UP)
    media_rep = (Decimal(repousos) / semanas).quantize(Decimal("0.01"), ROUND_HALF_UP)
    lim = _num(sem["valor"], "limite semanal")
    rep_min = int(_num(rep["valor"], "repousos"))
    alertas = []
    if horas / semanas > lim:
        alertas.append("média de %s h por semana passa do limite de %s h em %s (%s): compensar ou pagar como hora extra, conforme a norma coletiva"
                       % (media_horas, _n(lim), ref.strftime("%d/%m/%Y"), sem["artigo"]))
    if Decimal(repousos) / semanas < rep_min:
        alertas.append("média de %s repouso(s) por semana abaixo de %d (%s)" % (media_rep, rep_min, rep["artigo"]))
    for item in (j["limite_semanal_horas"], j["repousos_semanais_dias"]):
        for v in item["vigencias"]:
            ini = dt.date.fromisoformat(v["inicio"]) if v.get("inicio") else None
            if ini and mes < ini <= mes.replace(day=dias_mes):
                alertas.append("a regra muda em %s (%s): este mês foi conferido pela regra de %s; apure as duas partes do mês com a contadora"
                               % (ini.strftime("%d/%m/%Y"), v["artigo"], ref.strftime("%d/%m/%Y")))
    maximo_seq = int(_num(j["repouso_a_cada_dias_trabalhados_maximo"]["valor"], "repouso a cada dias"))
    if maior_sequencia_trabalho is not None and int(maior_sequencia_trabalho) > maximo_seq:
        alertas.append("%d dias seguidos de trabalho sem repouso; no regime compensatório o máximo é %d (%s)"
                       % (int(maior_sequencia_trabalho), maximo_seq, j["repouso_a_cada_dias_trabalhados_maximo"]["artigo"]))
    dados = {"competencia": mes.strftime("%Y-%m"), "data_referencia": ref.isoformat(), "dias_no_mes": dias_mes,
             "semanas_no_mes": semanas.quantize(Decimal("0.0001"), ROUND_HALF_UP), "horas_no_mes": horas,
             "media_horas_semana": media_horas, "limite_semanal": lim, "repousos_no_mes": repousos,
             "media_repousos_semana": media_rep, "repousos_minimos_semana": rep_min, "alertas": alertas}
    memoria = ["semanas do mês = %d / 7 = %s" % (dias_mes, dados["semanas_no_mes"]),
               "média de horas = %s / %s = %s (limite %s, %s)" % (_n(horas), dados["semanas_no_mes"], media_horas, _n(lim), sem["artigo"]),
               "média de repousos = %d / %s = %s (mínimo %d, %s)" % (repousos, dados["semanas_no_mes"], media_rep, rep_min, rep["artigo"])]
    ids = []
    for item in (sem, rep, j["apuracao_pela_media_mensal"], j["repouso_a_cada_dias_trabalhados_maximo"]):
        for i in item.get("confirmado_por", []):
            if i not in ids:
                ids.append(i)
    return {"calculo": "jornada_mes", "resultado": dados, "memoria": memoria, "fontes": ids,
            "dados": ["dados/parametros-trabalhistas.json"],
            "ressalvas": list(p.get("ressalvas", [])) + [
                "a regra de arredondamento dos repousos do mês da Portaria MTE 2.041/2026 (art. 4º, § 4º) não foi lida na íntegra: o script compara só a média",
                "a média mensal vale para 12x36, turnos de revezamento e regime compensatório previsto em norma coletiva; escala semanal fixa vai pelo comando jornada"]}


# ---------------------------------------------------------------------------
# Saldo a reembolsar de salário-maternidade e salário-família (DP-25)


def _pares(itens, campo):
    saida = {}
    for item in itens or []:
        if "=" not in item:
            raise ErroDeEntrada("%s deve vir como AAAA-MM=valor: %r" % (campo, item))
        comp, valor = item.split("=", 1)
        comp = comp.strip()
        try:
            dt.date.fromisoformat(comp + "-01")
        except ValueError as erro:
            raise ErroDeEntrada("%s: competência deve ser AAAA-MM: %r" % (campo, comp)) from erro
        saida[comp] = saida.get(comp, ZERO) + _valor(valor, campo)
    return saida


def saldo_reembolso(creditos, compensados=()):
    """Saldo por competência = crédito (salário-maternidade e salário-família pagos) - valores já compensados."""
    cred = _pares(creditos, "crédito")
    comp = _pares(compensados, "compensado")
    if not cred:
        raise ErroDeEntrada("informe ao menos um crédito (--credito AAAA-MM=valor)")
    sem_credito = sorted(set(comp) - set(cred))
    if sem_credito:
        raise ErroDeEntrada("compensação em competência sem crédito: %s; confira a planilha de controle de créditos" % ", ".join(sem_credito))
    linhas, total, alertas = [], ZERO, []
    for c in sorted(cred):
        saldo = cf.centavos(cred[c] - comp.get(c, ZERO))
        if saldo < 0:
            raise ErroDeEntrada("%s: compensado (%s) maior que o crédito (%s); pare e confira a planilha" % (c, cf.br(comp[c]), cf.br(cred[c])))
        linhas.append({"competencia": c, "credito": cf.centavos(cred[c]), "compensado": cf.centavos(comp.get(c, ZERO)), "saldo": saldo})
        total += saldo
        if saldo == 0:
            alertas.append("%s: crédito já todo compensado; não entra no pedido" % c)
    memoria = ["%s: %s - %s = %s" % (l["competencia"], cf.br(l["credito"]), cf.br(l["compensado"]), cf.br(l["saldo"])) for l in linhas]
    memoria.append("saldo a pedir = %s" % cf.br(total))
    return {"calculo": "saldo_reembolso", "resultado": {"competencias": linhas, "saldo_total": cf.centavos(total), "alertas": alertas},
            "memoria": memoria, "fontes": [], "fonte_interna": "POP DP-25 (planilha de controle de créditos)",
            "ressalvas": ["conta de conferência da planilha; o direito ao crédito e a forma do pedido (reembolso ou restituição) são conferidos pela contadora no PER/DCOMP (dp:dp-151)"]}


# ---------------------------------------------------------------------------
# Linha de comando


def _imprimir(resultado, saida=None):
    texto = json.dumps(cf._json_ready(resultado), ensure_ascii=False, indent=2) + "\n"
    if saida:
        Path(saida).parent.mkdir(parents=True, exist_ok=True)
        Path(saida).write_text(texto, encoding="utf-8")
    sys.stdout.write(texto)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description="Contas dos eventos do DP (férias, 13º, rescisão, horas extras, pró-labore e outras).")
    sub = ap.add_subparsers(dest="comando", required=True)

    def novo(nome, ajuda, competencia=True):
        p = sub.add_parser(nome, help=ajuda)
        if competencia:
            p.add_argument("--competencia", help="AAAA-MM das tabelas (padrão: mês atual)")
        p.add_argument("--dados", help="pasta dos JSON (padrão: dados/ da skill)")
        p.add_argument("--saida", help="grava o JSON neste arquivo")
        return p

    p = novo("ferias", "dias de direito, férias, 1/3, abono e prazos de aviso e pagamento")
    p.add_argument("--salario", required=True)
    p.add_argument("--faltas", type=int, default=0, help="faltas injustificadas no período aquisitivo")
    p.add_argument("--dias-gozo", type=int)
    p.add_argument("--abono", action="store_true", help="vende 1/3 das férias")
    p.add_argument("--medias", default="0")
    p.add_argument("--inicio", help="AAAA-MM-DD do início do gozo")
    p.add_argument("--admissao", help="AAAA-MM-DD, para o período aquisitivo e o concessivo")

    p = novo("decimo-terceiro", "13º: avos, 1ª e 2ª parcelas, INSS e IRRF exclusivo")
    p.add_argument("--salario", required=True)
    p.add_argument("--ano", type=int)
    p.add_argument("--avos", type=int)
    p.add_argument("--admissao")
    p.add_argument("--medias", default="0")
    p.add_argument("--dependentes", type=int, default=0)
    p.add_argument("--primeira-paga")

    p = novo("aviso-previo", "dias de aviso prévio proporcional e projeção")
    p.add_argument("--admissao", required=True)
    p.add_argument("--desligamento", required=True, help="data do aviso")
    p.add_argument("--quem-avisa", choices=("empregador", "empregado"), default="empregador")

    p = novo("rescisao", "verbas da rescisão por motivo, multa do FGTS e prazo de pagamento")
    p.add_argument("--admissao", required=True)
    p.add_argument("--desligamento", required=True, help="último dia trabalhado ou data do aviso indenizado")
    p.add_argument("--salario", required=True)
    p.add_argument("--motivo", required=True, choices=MOTIVOS)
    p.add_argument("--aviso", default="indenizado", choices=AVISOS)
    p.add_argument("--medias", default="0")
    p.add_argument("--faltas", type=int, default=0, help="faltas no período aquisitivo aberto")
    p.add_argument("--ferias-vencidas", type=int, default=0, help="períodos completos não gozados")
    p.add_argument("--saldo-fgts", help="saldo para fins rescisórios")
    p.add_argument("--primeira-13-paga", default="0")

    p = novo("horas-extras", "valor das horas extras e DSR sobre elas")
    p.add_argument("--salario", required=True)
    p.add_argument("--horas", required=True)
    p.add_argument("--adicional", help="padrão: o mínimo legal (50%%)")
    p.add_argument("--divisor", help="divisor da CCT ou do contrato; vale o menor entre ele, o legal da data e o da jornada")
    p.add_argument("--jornada-semanal")
    p.add_argument("--data-referencia", help="AAAA-MM-DD em que as horas foram feitas (padrão: primeiro dia da competência)")
    p.add_argument("--dias-uteis", type=int)
    p.add_argument("--domingos-feriados", type=int)

    p = novo("dsr", "DSR sobre valor variável (horista, comissão, horas extras)")
    p.add_argument("--valor", required=True)
    p.add_argument("--dias-uteis", type=int, required=True)
    p.add_argument("--domingos-feriados", type=int, required=True)

    p = novo("adiantamento", "adiantamento salarial pelo percentual do cliente")
    p.add_argument("--salario", required=True)
    p.add_argument("--percentual", required=True, help="do parâmetro do cliente (DP-26), ex.: 40")
    p.add_argument("--dias", type=int, help="dias para o proporcional (admissão no mês)")

    p = novo("vale-transporte", "vales do mês, desconto de até 6% e parte da empresa")
    p.add_argument("--salario", required=True, help="salário básico")
    p.add_argument("--custo")
    p.add_argument("--tarifa")
    p.add_argument("--viagens-dia", type=int)
    p.add_argument("--dias", type=int)

    p = novo("salario-familia", "cota do salário-família pela remuneração")
    p.add_argument("--remuneracao", required=True)
    p.add_argument("--filhos", type=int, required=True)

    p = novo("pro-labore", "INSS retido, IRRF, líquido, CPP e vencimento da guia")
    p.add_argument("--valor", required=True)
    p.add_argument("--dependentes", type=int, default=0)
    p.add_argument("--anexo", help="anexo do Simples (I a V) ou FORA para fora do Simples")

    p = novo("fator-r", "Fator R dos 12 meses e a regra prática do DP-32")
    p.add_argument("--folha-12m", required=True)
    p.add_argument("--receita-12m", required=True)
    p.add_argument("--faturamento-mes")

    p = novo("preco-raio-x", "preço da revisão de escala pela régua do DPE-02", competencia=False)
    p.add_argument("--funcionarios", type=int, required=True)
    p.add_argument("--implantacao", action="store_true")
    p.add_argument("--ccts", type=int, default=1)

    p = novo("jornada", "horas por dia e por semana, intervalos e repousos contra o limite da data (EC 141/2026)", competencia=False)
    p.add_argument("--dia", action="append", required=True, help="dia=HH:MM-HH:MM[,HH:MM-HH:MM]; dia: seg a dom ou faixa seg-sex")
    p.add_argument("--data", help="AAAA-MM-DD de referência (padrão: hoje)")

    p = novo("jornada-mes", "limite semanal e 2 repousos pela média do mês (12x36, revezamento, compensação por norma coletiva)", competencia=False)
    p.add_argument("--competencia", required=True, help="AAAA-MM")
    p.add_argument("--horas-mes", required=True, help="horas trabalhadas no mês, sem intervalos")
    p.add_argument("--repousos-mes", type=int, required=True, help="dias de repouso no mês")
    p.add_argument("--maior-sequencia", type=int, help="maior número de dias seguidos de trabalho no mês")
    p.add_argument("--data", help="AAAA-MM-DD da regra a usar (padrão: último dia do mês)")

    p = novo("hora-minima", "salário mínimo do ano dividido pelo divisor legal da data (conferência do horista)")
    p.add_argument("--data-referencia", help="AAAA-MM-DD (padrão: primeiro dia da competência)")

    p = novo("cpp-cprb", "parte da empresa sobre a folha de quem optou pela CPRB (10% em 2026, 15% em 2027)", competencia=False)
    p.add_argument("--competencia", required=True, help="AAAA-MM")
    p.add_argument("--folha", help="total da folha do mês (opcional)")

    p = novo("licenca-paternidade", "dias de licença e salário-paternidade e fim da estabilidade (Lei 15.371/2026)", competencia=False)
    p.add_argument("--inicio", required=True, help="AAAA-MM-DD do início da licença")
    p.add_argument("--empresa-cidada", action="store_true", help="empresa no Programa Empresa Cidadã (mais 15 dias)")

    p = novo("saldo-reembolso", "saldo de salário-maternidade e salário-família a pedir no PER/DCOMP (DP-25)", competencia=False)
    p.add_argument("--credito", action="append", required=True, help="AAAA-MM=valor pago (repita)")
    p.add_argument("--compensado", action="append", help="AAAA-MM=valor já compensado (repita)")

    a = ap.parse_args(argv)
    try:
        if a.comando == "preco-raio-x":
            return _imprimir(preco_raio_x(a.dados, a.funcionarios, a.implantacao, a.ccts), a.saida)
        if a.comando == "jornada":
            return _imprimir(jornada(a.dados, a.dia, a.data), a.saida)
        if a.comando == "jornada-mes":
            return _imprimir(jornada_mes(a.dados, a.competencia, a.horas_mes, a.repousos_mes, a.maior_sequencia, a.data), a.saida)
        if a.comando == "cpp-cprb":
            return _imprimir(cpp_cprb(a.dados, a.competencia, a.folha), a.saida)
        if a.comando == "licenca-paternidade":
            return _imprimir(licenca_paternidade(a.dados, a.inicio, a.empresa_cidada), a.saida)
        if a.comando == "saldo-reembolso":
            return _imprimir(saldo_reembolso(a.credito, a.compensado or ()), a.saida)
        prm = Parametros(a.competencia, a.dados)
        if a.comando == "ferias":
            r = ferias(prm, a.salario, a.faltas, a.dias_gozo, a.abono, a.medias, a.inicio, a.admissao)
        elif a.comando == "decimo-terceiro":
            r = decimo_terceiro(prm, a.salario, a.ano, a.avos, a.admissao, a.medias, a.dependentes, a.primeira_paga)
        elif a.comando == "aviso-previo":
            r = aviso_previo(prm, a.admissao, a.desligamento, a.quem_avisa)
        elif a.comando == "rescisao":
            r = rescisao(prm, a.admissao, a.desligamento, a.salario, a.motivo, a.aviso, a.medias, a.faltas,
                         a.ferias_vencidas, a.saldo_fgts, a.primeira_13_paga)
        elif a.comando == "horas-extras":
            r = horas_extras(prm, a.salario, a.horas, a.adicional, a.divisor, a.jornada_semanal, a.dias_uteis, a.domingos_feriados,
                             a.data_referencia)
        elif a.comando == "hora-minima":
            r = hora_minima(prm, a.data_referencia)
        elif a.comando == "dsr":
            r = dsr(prm, a.valor, a.dias_uteis, a.domingos_feriados)
        elif a.comando == "adiantamento":
            r = adiantamento(prm, a.salario, a.percentual, a.dias)
        elif a.comando == "vale-transporte":
            r = vale_transporte(prm, a.salario, a.custo, a.tarifa, a.viagens_dia, a.dias)
        elif a.comando == "salario-familia":
            r = salario_familia(prm, a.remuneracao, a.filhos)
        elif a.comando == "pro-labore":
            r = pro_labore(prm, a.valor, a.dependentes, a.anexo)
        else:
            r = fator_r(prm, a.folha_12m, a.receita_12m, a.faturamento_mes)
        return _imprimir(r, a.saida)
    except (ErroDeEntrada, SemTabelaVigente, LacunaDeFonte, ValueError, OSError) as erro:
        print("ERRO: %s" % erro, file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
