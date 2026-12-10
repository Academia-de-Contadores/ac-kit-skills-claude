#!/usr/bin/env python3
"""Monta o pacote da abertura de LTDA no Paraná (SOC-10 e SOC-12) a partir de uma ficha.

Lê a ficha (modelo em modelos/ficha-abertura.exemplo.json) e grava na pasta do
pacote: checklist de documentos e pendências, perguntas da entrevista, taxa da
JUCEPAR pelos dados de dados/jucepar-precos-2026.json, risco pelos dados de
dados/cnae-risco-pr.csv, minuta do contrato social pelo modelo
modelos/contrato-social-ltda.md, dossiê para o Empresa Fácil, mensagem ao
cliente e entrega.md no formato do contrato de entrega.

O script prepara. Gerar a taxa, assinar, protocolar na Junta e na REDESIM,
emitir o CNPJ no MAT e qualquer passo no e-CAC são atos da contadora.

Uso:
  python scripts/montar_abertura.py FICHA.json --saida PASTA [--pop SOC-12] [--hoje AAAA-MM-DD]
Só biblioteca padrão.
"""
import argparse
import datetime as dt
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
import hashlib
import json
from pathlib import Path
import re
import shutil
import sys

AQUI = Path(__file__).resolve().parent
SKILL = AQUI.parent
sys.path.insert(0, str(AQUI))
import classificar_risco  # noqa: E402
import pacote_entrega  # noqa: E402

PRECOS_PADRAO = SKILL / 'dados' / 'jucepar-precos-2026.json'
FONTES_PADRAO = SKILL / 'dados' / 'fontes-abertura.json'
MODELO_CONTRATO = SKILL / 'modelos' / 'contrato-social-ltda.md'
LACUNA = classificar_risco.LACUNA
POPS = ('SOC-10', 'SOC-12')
ASSINATURAS_VALIDAS = ('gov.br prata', 'gov.br ouro', 'certificado a1', 'certificado a3',
                       'certificado em nuvem')
CONJUGES_VEDADOS = ('comunhão universal', 'comunhao universal', 'separação obrigatória',
                    'separacao obrigatoria')
VIABILIDADE = [
    ('estoque_no_local', 'vai ter estoque no local?'),
    ('atendimento_publico_no_local', 'vai ter atendimento ao público no local?'),
    ('capacidade_acima_100_pessoas', 'o local recebe mais de 100 pessoas ao mesmo tempo?'),
    ('subsolo_uso_distinto_estacionamento', 'tem subsolo com uso diferente de estacionamento?'),
    ('inflamavel_acima_1000_litros', 'guarda mais de 1.000 litros de líquido inflamável ou combustível?'),
    ('glp_acima_190_kg', 'guarda mais de 190 kg de GLP?'),
    ('reside_no_local', 'alguém mora no local?'),
    ('pavimento_terreo', 'a atividade fica no pavimento térreo?'),
]
ORDINAIS = ['PRIMEIRA', 'SEGUNDA', 'TERCEIRA', 'QUARTA', 'QUINTA', 'SEXTA', 'SÉTIMA', 'OITAVA',
            'NONA', 'DÉCIMA', 'DÉCIMA PRIMEIRA', 'DÉCIMA SEGUNDA', 'DÉCIMA TERCEIRA',
            'DÉCIMA QUARTA', 'DÉCIMA QUINTA', 'DÉCIMA SEXTA', 'DÉCIMA SÉTIMA', 'DÉCIMA OITAVA',
            'DÉCIMA NONA', 'VIGÉSIMA']
TITULOS = {'SOC-10': 'Documentos para abertura de LTDA', 'SOC-12': 'Abertura de LTDA no Paraná'}

# ---------------------------------------------------------------- números

_UNIDADES = ['zero', 'um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove', 'dez',
             'onze', 'doze', 'treze', 'catorze', 'quinze', 'dezesseis', 'dezessete', 'dezoito',
             'dezenove']
_DEZENAS = ['', '', 'vinte', 'trinta', 'quarenta', 'cinquenta', 'sessenta', 'setenta', 'oitenta',
            'noventa']
_CENTENAS = ['', 'cento', 'duzentos', 'trezentos', 'quatrocentos', 'quinhentos', 'seiscentos',
             'setecentos', 'oitocentos', 'novecentos']
_GRUPOS = [(10 ** 9, 'bilhão', 'bilhões'), (10 ** 6, 'milhão', 'milhões'), (1000, 'mil', 'mil')]


def _ate_999(n):
    if n == 100:
        return 'cem'
    partes = []
    if n >= 100:
        partes.append(_CENTENAS[n // 100])
        n %= 100
    if n >= 20:
        partes.append(_DEZENAS[n // 10])
        n %= 10
    if n or not partes:
        partes.append(_UNIDADES[n])
    return ' e '.join(partes)


def extenso_inteiro(n):
    """Número inteiro por extenso, em português do Brasil."""
    n = int(n)
    if n < 0:
        raise ValueError('número negativo')
    if n < 1000:
        return _ate_999(n)
    grupos = []
    resto = n
    for valor, singular, plural in _GRUPOS:
        q, resto = divmod(resto, valor)
        if not q:
            continue
        if valor == 1000:
            grupos.append((q, 'mil' if q == 1 else '%s mil' % _ate_999(q)))
        else:
            grupos.append((q, '%s %s' % (extenso_inteiro(q), singular if q == 1 else plural)))
    if resto:
        grupos.append((resto, _ate_999(resto)))
    if len(grupos) == 1:
        return grupos[0][1]
    ultimo = grupos[-1][0]
    ligacao = ' e ' if ultimo < 100 or ultimo % 100 == 0 else ' '
    return ', '.join(t for _, t in grupos[:-1]) + ligacao + grupos[-1][1]


def extenso_reais(valor):
    """Decimal em reais por extenso: Decimal('10000') -> 'dez mil reais'."""
    valor = Decimal(valor).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    inteiro = int(valor)
    centavos = int((valor - inteiro) * 100)
    partes = []
    if inteiro:
        de = ' de' if inteiro % 10 ** 6 == 0 else ''
        partes.append('%s%s %s' % (extenso_inteiro(inteiro), de, 'real' if inteiro == 1 else 'reais'))
    if centavos:
        partes.append('%s %s' % (extenso_inteiro(centavos), 'centavo' if centavos == 1 else 'centavos'))
    return ' e '.join(partes) if partes else 'zero real'


def brl(valor):
    """Decimal('10000') -> '10.000,00'."""
    texto = '{:,.2f}'.format(Decimal(valor).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))
    return texto.replace(',', '#').replace('.', ',').replace('#', '.')


def milhar(n):
    return '{:,}'.format(int(n)).replace(',', '.')


def decimal(valor, campo, erros):
    try:
        resultado = Decimal(str(valor))
    except (InvalidOperation, TypeError):
        erros.append('%s não é um número: %r' % (campo, valor))
        return None
    if resultado <= 0:
        erros.append('%s precisa ser maior que zero' % campo)
        return None
    return resultado


def cpf_valido(cpf):
    d = [int(c) for c in re.sub(r'\D', '', str(cpf or ''))]
    if len(d) != 11 or len(set(d)) == 1:
        return False
    for tam in (9, 10):
        soma = sum(v * (tam + 1 - i) for i, v in enumerate(d[:tam]))
        if (soma * 10 % 11) % 10 != d[tam]:
            return False
    return True


def idade(nascimento, hoje):
    n = dt.date.fromisoformat(nascimento)
    h = dt.date.fromisoformat(hoje)
    return h.year - n.year - ((h.month, h.day) < (n.month, n.day))


def data_br(texto):
    if texto and re.fullmatch(r'\d{4}-\d{2}-\d{2}', str(texto)):
        a, m, d = str(texto).split('-')
        return '%s/%s/%s' % (d, m, a)
    return texto


def juntar(nomes):
    nomes = [n for n in nomes if n]
    if len(nomes) <= 1:
        return ''.join(nomes)
    return ', '.join(nomes[:-1]) + ' e ' + nomes[-1]


def sha256(caminho):
    h = hashlib.sha256()
    with open(caminho, 'rb') as f:
        for bloco in iter(lambda: f.read(65536), b''):
            h.update(bloco)
    return h.hexdigest()

# ---------------------------------------------------------------- dados


def carregar_json(caminho):
    with open(caminho, encoding='utf-8') as f:
        return json.load(f)


def _servico(precos, atalho):
    alvo = precos.get('atalhos', {}).get(atalho)
    if not alvo:
        return None
    return next((s for s in precos['servicos'] if s['ato'] == alvo['ato'] and s['evento'] == alvo['evento']), None)


def taxa_jucepar(precos, hoje, porte=None):
    """Taxa da constituição pelos dados (ato 090, evento 090, mais o evento de enquadramento ME ou EPP).

    Soma os eventos lançados. A tabela não diz se a Junta cobra por ato ou por evento; o
    texto devolvido leva essa ressalva. Dado ausente ou pendente vira LACUNA DE FONTE OFICIAL.
    """
    atalhos = ['constituicao_ltda']
    porte = str(porte or '').upper()
    if porte in ('ME', 'EPP'):
        atalhos.append('enquadramento_%s_na_constituicao' % porte.lower())
    base = {'servicos': atalhos, 'fonte': precos['fonte']['id'], 'vigencia_inicio': precos.get('vigencia_inicio'),
            'reverificar_em': precos.get('reverificar_em'), 'verificado_em': precos.get('verificado_em'),
            'arquivo_base': precos.get('arquivo_base'), 'base_commit': precos.get('base_commit'),
            'cobranca': precos.get('cobranca'), 'itens': []}
    if precos.get('estado') != 'conferido':
        base.update(valor=None, estado='pendente', texto='%s: tabela de preços da JUCEPAR 2026 ainda pendente (%s)' % (
            LACUNA, precos['fonte']['id']))
        return base
    if precos.get('vigencia_inicio') and hoje < precos['vigencia_inicio']:
        base.update(valor=None, estado='fora_da_vigencia', texto='%s: a tabela só vale a partir de %s' % (
            LACUNA, data_br(precos['vigencia_inicio'])))
        return base
    total = Decimal('0')
    for atalho in atalhos:
        servico = _servico(precos, atalho)
        if servico is None or servico.get('valor') in (None, ''):
            base.update(valor=None, estado='ausente', texto='%s: serviço %s não está na tabela (%s)' % (
                LACUNA, atalho, precos['fonte']['id']))
            return base
        valor = Decimal(str(servico['valor']))
        total += valor
        base['itens'].append({'ato': servico['ato'], 'evento': servico['evento'],
                              'descricao': servico['evento_descricao'], 'valor': str(valor),
                              'linha_origem': servico.get('linha_origem')})
    detalhe = ' + '.join('%s/%s %s R$ %s' % (i['ato'], i['evento'], i['descricao'].lower(), brl(i['valor'])) for i in base['itens'])
    base.update(valor=str(total), estado='conferido', texto='R$ %s (%s; %s, vigente desde %s)' % (
        brl(total), detalhe, precos['fonte']['id'], data_br(precos.get('vigencia_inicio'))))
    if precos.get('reverificar_em') and precos['reverificar_em'] <= hoje:
        base['aviso'] = 'tabela da JUCEPAR com reverificação vencida em %s' % data_br(precos['reverificar_em'])
    return base

# ---------------------------------------------------------------- análise da ficha


class Achados:
    def __init__(self, pop):
        self.pop = pop
        self.bloqueios, self.ressalvas, self.avisos = [], [], []
        self.checklist, self.perguntas, self.decisoes, self.faltas = [], [], [], []

    def parar(self, texto):
        if texto not in self.bloqueios:
            self.bloqueios.append(texto)

    def ressalva(self, texto):
        if texto not in self.ressalvas:
            self.ressalvas.append(texto)

    def falta(self, texto, obrigatorio_soc12=True):
        """Entrada que falta: no SOC-12 bloqueia; no SOC-10 é o que o checklist pede ao cliente."""
        self.faltas.append(texto)
        if self.pop == 'SOC-12' and obrigatorio_soc12:
            self.parar('falta entrada obrigatória: ' + texto)

    def pergunta(self, prioridade, texto):
        self.perguntas.append((prioridade, texto))

    def item(self, grupo, item, situacao, arquivo='', origem='cliente'):
        self.checklist.append({'grupo': grupo, 'item': item, 'situacao': situacao,
                               'arquivo': arquivo, 'origem': origem})


def _vazio(valor):
    return valor is None or (isinstance(valor, str) and not valor.strip()) or valor == []


def _doc(achados, grupo, item, arquivo, pasta_entradas, texto_falta):
    if _vazio(arquivo):
        achados.item(grupo, item, 'faltando')
        achados.falta(texto_falta)
        return
    if pasta_entradas is not None and not (Path(pasta_entradas) / arquivo).is_file():
        achados.item(grupo, item, 'faltando', arquivo)
        achados.falta('%s (o arquivo %s não está em entradas/)' % (texto_falta, arquivo))
        return
    achados.item(grupo, item, 'recebido', arquivo)


def analisar_socios(ficha, achados, hoje, pasta_entradas):
    socios = ficha.get('socios') or []
    ficticio = bool(ficha.get('ficticio'))
    if not socios:
        achados.parar('ficha sem sócios')
        return
    cpfs = {}
    for s in socios:
        nome = s.get('nome') or '[sócio sem nome]'
        grupo = 'Sócio: ' + nome
        cpfs[re.sub(r'\D', '', str(s.get('cpf') or ''))] = s
        if s.get('pessoa_juridica'):
            achados.parar('%s é pessoa jurídica: tratar com a contadora (POP SOC-10, pare se)' % nome)
        nacionalidade = str(s.get('nacionalidade') or '').lower()
        if not nacionalidade:
            achados.item(grupo, 'nacionalidade', 'faltando')
            achados.falta('nacionalidade de %s' % nome)
        elif not nacionalidade.startswith('brasileir'):
            achados.parar('%s é estrangeiro (RNM no lugar do RG): tratar com a contadora (POP SOC-10, pare se)' % nome)
        if s.get('data_nascimento'):
            if idade(s['data_nascimento'], hoje) < 18:
                achados.parar('%s é menor de idade: tratar com a contadora (POP SOC-10, pare se)' % nome)
        else:
            achados.item(grupo, 'data de nascimento', 'faltando')
            achados.falta('data de nascimento de %s' % nome)
        if _vazio(s.get('cpf')):
            achados.item(grupo, 'CPF', 'faltando')
            achados.falta('CPF de %s' % nome)
        elif not cpf_valido(s['cpf']):
            if ficticio:
                achados.avisos.append('CPF de %s com dígito verificador inválido (ficha fictícia, de propósito)' % nome)
            else:
                achados.parar('CPF de %s com dígito verificador inválido: conferir o documento (POP SOC-10, pare se)' % nome)
        doc = s.get('documento_identidade') or {}
        _doc(achados, grupo, 'documento de identidade (CNH ou RG), frente e verso',
             (s.get('documentos') or {}).get('identidade'), pasta_entradas,
             'documento de identidade de %s (CNH ou RG, frente e verso)' % nome)
        _doc(achados, grupo, 'CPF (pode estar na CNH ou no RG)', (s.get('documentos') or {}).get('cpf'),
             pasta_entradas, 'documento com o CPF de %s' % nome)
        if _vazio(doc.get('numero')):
            achados.falta('número do documento de identidade de %s' % nome)
        for campo, rotulo in (('residencia', 'endereço residencial completo, com complemento'),
                              ('naturalidade', 'cidade de nascimento'), ('profissao', 'profissão'),
                              ('estado_civil', 'estado civil')):
            if _vazio(s.get(campo)):
                achados.item(grupo, rotulo, 'faltando')
                achados.falta('%s de %s' % (rotulo, nome))
            else:
                achados.item(grupo, rotulo, 'informado')
        civil = str(s.get('estado_civil') or '').lower()
        if civil.startswith('casad'):
            if _vazio(s.get('regime_bens')) or _vazio(s.get('conjuge_cpf')):
                achados.item(grupo, 'regime de bens e CPF do cônjuge', 'faltando')
                achados.falta('regime de bens e CPF do cônjuge de %s' % nome)
                achados.pergunta(6, 'Qual o regime de bens do casamento de %s e o CPF do cônjuge?' % nome)
            else:
                achados.item(grupo, 'regime de bens e CPF do cônjuge', 'informado')
        assinatura = str(s.get('assinatura') or '').lower().strip()
        if not assinatura:
            achados.falta('forma de assinatura de %s' % nome)
            achados.pergunta(5, 'Como %s vai assinar: gov.br prata ou ouro, certificado A1 ou A3, ou certificado em nuvem?' % nome)
        elif assinatura not in ASSINATURAS_VALIDAS:
            achados.parar('%s sem forma aceita de assinar (%s): a Junta pede gov.br prata ou ouro, certificado A1, A3 ou em nuvem (POP SOC-12, passo 4.6; societario:PR-07)' % (nome, s.get('assinatura')))
    # cônjuges sócios entre si (CC art. 977)
    for s in socios:
        outro = cpfs.get(re.sub(r'\D', '', str(s.get('conjuge_cpf') or '')))
        regime = str(s.get('regime_bens') or '').lower()
        if outro is not None and outro is not s and any(r in regime for r in CONJUGES_VEDADOS):
            achados.parar('%s e %s são casados entre si em %s: o Código Civil, art. 977, não permite que contratem sociedade (comum:FED-01)' % (
                s.get('nome'), outro.get('nome'), s.get('regime_bens')))


def calcular_quotas(ficha, achados):
    empresa = ficha.get('empresa') or {}
    erros = []
    capital = decimal(empresa.get('capital_social'), 'capital social', erros)
    valor_quota = decimal(empresa.get('valor_quota'), 'valor da quota', erros)
    socios = ficha.get('socios') or []
    for erro in erros:
        achados.parar(erro)
    if capital is None or valor_quota is None:
        return None
    total = capital / valor_quota
    if total != total.to_integral_value():
        achados.parar('capital de R$ %s não se divide em quotas de R$ %s' % (brl(capital), brl(valor_quota)))
        return None
    total = int(total)
    linhas, soma = [], 0
    for s in socios:
        try:
            q = int(s.get('quotas'))
        except (TypeError, ValueError):
            achados.parar('quotas de %s não informadas' % s.get('nome'))
            return None
        if q <= 0:
            achados.parar('quotas de %s precisam ser maiores que zero' % s.get('nome'))
            return None
        soma += q
        linhas.append({'socio': s.get('nome'), 'quotas': q, 'valor': str(valor_quota * q),
                       'percentual': str((Decimal(q) * 100 / Decimal(total)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))})
    if soma != total:
        achados.parar('a soma das quotas dos sócios (%s) é diferente do total (%s = R$ %s / R$ %s)' % (
            milhar(soma), milhar(total), brl(capital), brl(valor_quota)))
        return None
    return {'capital': str(capital), 'valor_quota': str(valor_quota), 'total_quotas': total, 'socios': linhas}


def analisar_empresa(ficha, achados, pasta_entradas):
    empresa = ficha.get('empresa') or {}
    socios = ficha.get('socios') or []
    nomes = [n for n in empresa.get('nomes_pretendidos') or [] if n]
    if not nomes:
        achados.falta('nome da empresa (duas ou três opções para a viabilidade)')
        achados.pergunta(11, 'Quais são duas ou três opções de nome para a empresa?')
    else:
        achados.item('Empresa', 'nome da empresa (opções para a viabilidade)', 'informado')
        if len(nomes) < 2:
            achados.ressalva('só uma opção de nome: o POP SOC-10 pede duas ou três para a viabilidade')
        for nome in nomes:
            if not re.search(r'\b(ltda\.?|limitada)\s*$', nome, flags=re.I):
                achados.ressalva('o nome "%s" não termina com "Limitada" ou "Ltda." (Código Civil, art. 1.158)' % nome)
    if _vazio(empresa.get('capital_social')):
        achados.item('Empresa', 'capital social', 'faltando')
        achados.falta('capital social pretendido')
    else:
        achados.item('Empresa', 'capital social', 'informado')
    cnaes = empresa.get('cnaes') or []
    if not cnaes:
        achados.item('Empresa', 'atividades (CNAEs)', 'faltando')
        achados.parar('atividades sem CNAE: a escolha de CNAE é da contadora (POP SOC-10, pare se)')
    else:
        achados.item('Empresa', 'atividades (CNAEs)', 'informado')
        if not empresa.get('cnaes_definidos_pela_contadora'):
            achados.parar('CNAEs ainda não definidos pela contadora (POP SOC-11 e SOC-12, pare se)')
        principais = [c for c in cnaes if c.get('principal')]
        if len(principais) != 1:
            achados.parar('marque exatamente um CNAE principal (há %d)' % len(principais))
        for c in cnaes:
            try:
                classificar_risco.normalizar_cnae(c.get('codigo'))
            except ValueError as erro:
                achados.parar(str(erro))
            if _vazio(c.get('descricao')):
                achados.falta('descrição do CNAE %s (CNAE 2.3, comum:RFB-17)' % c.get('codigo'))
            elif re.search(r'n[aã]o especificad', c['descricao'], flags=re.I) and _vazio(empresa.get('objeto_social')):
                achados.ressalva('o CNAE %s diz "não especificado anteriormente": o objeto precisa descrever a atividade real (POP SOC-12, pontos de atenção)' % c['codigo'])
    if empresa.get('objeto_social') and re.search(r'n[aã]o especificad', empresa['objeto_social'], flags=re.I):
        achados.ressalva('o objeto social contém "não especificado anteriormente" (POP SOC-12, pontos de atenção)')
    contato = empresa.get('contato') or {}
    if _vazio(contato.get('email')) or _vazio(contato.get('telefone')):
        achados.falta('e-mail e telefone da empresa (vão para o CNPJ)', obrigatorio_soc12=True)
        achados.pergunta(10, 'Qual e-mail e telefone vão constar no CNPJ?')
    integ = empresa.get('integralizacao') or {}
    forma = str(integ.get('forma') or '').lower()
    if not forma:
        achados.falta('forma e prazo de integralização do capital')
        achados.pergunta(7, 'O capital vai ser integralizado em dinheiro no ato, em dinheiro até uma data, ou com bens?')
    elif 'bem' in forma or 'imóv' in forma or 'imov' in forma:
        achados.parar('integralização com bens: avaliação, ITCMD e descrição dos bens ficam com a contadora (Código Civil, art. 1.055, § 1º; pergunta do ITCMD na FCN, POP SOC-12, passo 3.7)')
    adm = empresa.get('administracao') or {}
    administradores = [s for s in socios if s.get('administrador')]
    if not administradores and not adm.get('nao_socios'):
        achados.parar('ninguém foi indicado como administrador')
    if len(administradores) + len(adm.get('nao_socios') or []) > 1 and _vazio(adm.get('modo')):
        achados.falta('modo de administração (isolada ou em conjunto)')
        achados.pergunta(8, 'A administração vai ser isolada (cada administrador age sozinho) ou em conjunto?')
    if adm.get('nao_socios'):
        achados.ressalva('administrador não sócio: a minuta precisa da qualificação dele e do quórum do Código Civil, art. 1.061; conferir com a contadora')
    if len(socios) == 1:
        achados.avisos.append('sociedade com um só sócio (Código Civil, art. 1.052, § 1º): a minuta usa as opções de sócio único do modelo do FED-15, Cap. III (capital, falecimento e fecho)')
    if _vazio(empresa.get('inicio_atividades')):
        achados.falta('data de início das atividades')
        achados.pergunta(9, 'Em que data a empresa começa as atividades?')
    regime = empresa.get('regime_tributario') or {}
    if not regime.get('definido_pela_contadora') or _vazio(regime.get('regime')):
        if achados.pop == 'SOC-12':
            achados.parar('regime tributário e opção pelo Simples não definidos pela contadora: desde 01/12/2025 o CNPJ só sai depois da escolha do regime no MAT (societario:RFB-11)')
        else:
            achados.decisoes.append('Definir o regime tributário antes da abertura (o CNPJ só sai depois da escolha no MAT, societario:RFB-11)')
    if 'simples' in str(regime.get('regime') or '').lower() and regime.get('ibs_cbs') not in ('simples', 'regular'):
        achados.decisoes.append('Decidir com a contadora se o IBS e a CBS vão dentro do DAS ou no regime regular '
                                '(regime_tributario.ibs_cbs = "simples" ou "regular"; LC 214/2025 e Res. CGSN 186/2026, '
                                'alterada pela Res. CGSN 194/2026, comum:FED-57): empresa com CNPJ de 31/10 a 31/12/2026 '
                                'não segue o prazo geral e decide na abertura; a opção vale por semestre e o prazo de cada '
                                'semestre de 2027 em diante a contadora confere no ato do CGSN')
    tipo = str(empresa.get('tipo_contrato') or '').lower()
    if not tipo:
        achados.decisoes.append('Escolher contrato padrão ou próprio (POP SOC-12, passo 4.2)')
        if achados.pop == 'SOC-12':
            achados.falta('escolha entre contrato padrão e contrato próprio')
    elif tipo.startswith('padr'):
        achados.avisos.append('contrato padrão: o Empresa Fácil gera o texto; a minuta serve só para conferir os dados')
    clausulas = empresa.get('clausulas') or {}
    for campo, texto in (('regencia_supletiva_sa', 'regência supletiva pelas normas da S/A (Código Civil, art. 1.053, parágrafo único)'),
                         ('exclusao_justa_causa', 'exclusão extrajudicial de sócio por justa causa (Código Civil, art. 1.085)')):
        if clausulas.get(campo) is None:
            achados.decisoes.append('Decidir se o contrato terá ' + texto)
    docs = empresa.get('documentos') or {}
    if achados.pop == 'SOC-12':
        _doc(achados, 'Empresa', 'termo de aprovação SOC-11 com o aceite do cliente',
             docs.get('termo_aprovacao_soc11'), pasta_entradas, 'termo de aprovação SOC-11 com o aceite do cliente')
        if _vazio((ficha.get('contador_solicitante') or {}).get('crc')):
            achados.falta('dados do contador solicitante (nome e CRC)')


def analisar_endereco(ficha, achados, pasta_entradas):
    end = ficha.get('endereco') or {}
    empresa = ficha.get('empresa') or {}
    if str(end.get('uf') or '').upper() != 'PR':
        achados.parar('endereço fora do Paraná (UF %s): o piloto cobre só o Paraná' % (end.get('uf') or 'vazia'))
    faltam = [c for c in ('logradouro', 'numero', 'bairro', 'cep', 'municipio') if _vazio(end.get(c))]
    if faltam:
        achados.item('Endereço da empresa', 'endereço completo, com complemento', 'faltando')
        achados.falta('endereço completo da empresa (%s)' % ', '.join(faltam))
    else:
        achados.item('Endereço da empresa', 'endereço completo, com complemento', 'informado')
    docs = empresa.get('documentos') or {}
    if _vazio(end.get('indicacao_fiscal')):
        _doc(achados, 'Endereço da empresa', 'indicação fiscal ou inscrição imobiliária (carnê do IPTU)',
             docs.get('iptu_indicacao_fiscal'), pasta_entradas,
             'indicação fiscal ou inscrição imobiliária do endereço (carnê do IPTU)')
        if not _vazio(docs.get('iptu_indicacao_fiscal')):
            achados.falta('número da indicação fiscal (ler no carnê do IPTU recebido)')
    else:
        achados.item('Endereço da empresa', 'indicação fiscal ou inscrição imobiliária (carnê do IPTU)',
                     'informado', docs.get('iptu_indicacao_fiscal') or '')
    residencial = end.get('residencial')
    if residencial is None:
        achados.pergunta(1, 'O endereço da empresa é residencial (casa ou apartamento onde alguém mora)?')
        achados.falta('se o endereço é residencial')
    if end.get('atividade_no_endereco') is None:
        achados.pergunta(2, 'A atividade vai ser exercida no endereço, fora dele (no cliente ou em outro local) ou só online?')
        achados.falta('se a atividade é exercida no endereço, fora dele ou online')
    if _vazio(end.get('natureza_imovel')):
        achados.pergunta(4, 'O imóvel é próprio, alugado ou cedido?')
        achados.falta('natureza do imóvel (próprio, alugado ou cedido)', obrigatorio_soc12=True)
    if residencial:
        achados.ressalva('endereço residencial: o uso do solo é decidido na consulta de viabilidade da prefeitura (Curitiba: societario:PR-19 e societario:PR-21); informar tipo de unidade e forma de atuação conforme a atividade real (POP SOC-12, passo 2.6)')
    if residencial or end.get('atividade_no_endereco'):
        complementar = ficha.get('viabilidade_complementar') or {}
        abertas = [texto for chave, texto in VIABILIDADE if complementar.get(chave) is None]
        if abertas:
            achados.pergunta(3, 'Sobre o local (perguntas complementares da viabilidade): ' + ' '.join(abertas))
            achados.falta('respostas complementares da viabilidade (%d em aberto)' % len(abertas))
    unidades = empresa.get('tipo_unidade')
    unidades = [unidades] if isinstance(unidades, str) else list(unidades or [])
    if not unidades or ('Unidade Produtiva' in unidades and not empresa.get('forma_atuacao')):
        achados.decisoes.append('Escolher tipo de unidade e forma de atuação conforme a atividade real (POP SOC-12, passo 2.6)')


def objeto_social(empresa):
    if empresa.get('objeto_social'):
        return empresa['objeto_social'].rstrip('.')
    cnaes = sorted(empresa.get('cnaes') or [], key=lambda c: not c.get('principal'))
    descricoes = [c.get('descricao') for c in cnaes if c.get('descricao')]
    if not descricoes:
        return None
    return '; '.join(d[0].lower() + d[1:] for d in descricoes)

# ---------------------------------------------------------------- minuta


def preencher_modelo(modelo, valores, flags):
    """Preenche {{campo}}, resolve {{#se flag}}...{{/se}}, numera {{clausula}} e separa as notas de fonte."""
    texto = re.sub(r'\{\{#se (\w+)\}\}(.*?)\{\{/se\}\}',
                   lambda m: m.group(2) if flags.get(m.group(1)) else '', modelo, flags=re.S)
    contador = iter(ORDINAIS)
    texto = re.sub(r'\{\{clausula\}\}', lambda m: next(contador), texto)

    def valor(m):
        v = valores.get(m.group(1))
        return '[PREENCHER: %s]' % m.group(1) if _vazio(v) else str(v)
    texto = re.sub(r'\{\{(\w+)\}\}', valor, texto)
    notas, corpo, secao = [], [], 'Título e preâmbulo'
    secoes = {secao: {'incisos': [], 'linhas': []}}
    for linha in texto.split('\n'):
        if linha.startswith('## '):
            secao = linha[3:].strip()
            secoes[secao] = {'incisos': [], 'linhas': []}
        m = re.fullmatch(r'\s*<!--\s*(.*?)\s*-->\s*', linha)
        if m:
            if m.group(1).startswith('fonte:'):
                notas.append((secao, m.group(1)[len('fonte:'):].strip()))
            elif m.group(1).startswith('obrigatoria:'):
                secoes[secao]['incisos'].append(m.group(1).split(':', 1)[1].strip())
            continue
        corpo.append(linha)
        secoes[secao]['linhas'].append(linha)
    texto = '\n'.join(corpo)
    texto = re.sub(r'\n{3,}', '\n\n', texto).strip() + '\n'
    return texto, notas, {nome: {'incisos': s['incisos'], 'texto': '\n'.join(s['linhas'])} for nome, s in secoes.items()}


CLAUSULAS_OBRIGATORIAS = [
    ('I', 'nome empresarial'),
    ('II', 'capital em moeda corrente, quota de cada sócio, forma e prazo de integralização'),
    ('III', 'endereço completo da sede (e das filiais, quando houver)'),
    ('IV', 'objeto social'),
    ('V', 'prazo de duração da sociedade'),
    ('VI', 'data de encerramento do exercício social, quando não coincide com o ano civil'),
    ('VII', 'pessoa(s) natural(is) incumbida(s) da administração, com poderes e atribuições'),
    ('VIII', 'qualificação do administrador não sócio designado no contrato'),
    ('IX', 'participação de cada sócio nos lucros e nas perdas'),
    ('X', 'foro ou cláusula arbitral'),
]
FONTE_CLAUSULAS = 'FED-15, Cap. II, Seção I, item 4'


def conferir_clausulas(secoes, ficha):
    """Confere os 10 incisos do FED-15, Cap. II, Seção I, item 4 na minuta gerada."""
    empresa = ficha.get('empresa') or {}
    end = ficha.get('endereco') or {}
    nao_socios = (empresa.get('administracao') or {}).get('nao_socios') or []
    fim = str(empresa.get('fim_exercicio') or '31 de dezembro').strip().lower()
    resultado = []
    for inciso, descricao in CLAUSULAS_OBRIGATORIAS:
        achadas = [(nome, s) for nome, s in secoes.items() if inciso in s['incisos']]
        item = {'inciso': inciso, 'clausula': descricao, 'fonte': FONTE_CLAUSULAS}
        if inciso == 'VIII' and not nao_socios:
            item.update(situacao='não se aplica', detalhe='nenhum administrador não sócio')
        elif not achadas:
            item.update(situacao='falta', detalhe='o modelo não tem cláusula marcada para este inciso')
        elif any('[PREENCHER' in s['texto'] for _, s in achadas):
            campos = sorted(set(re.findall(r'\[PREENCHER: ([^\]]+)\]', ' '.join(s['texto'] for _, s in achadas))))
            item.update(situacao='incompleta', detalhe='%s: falta %s' % (achadas[0][0], ', '.join(campos)))
        else:
            item.update(situacao='ok', detalhe=achadas[0][0])
        if inciso == 'III' and end.get('filiais'):
            item.update(situacao='incompleta', detalhe='a ficha tem filial e o modelo do piloto não traz cláusula de filial (modelo do FED-15, Cap. III, "Das filiais")')
        if inciso == 'VI' and item['situacao'] == 'ok' and fim == '31 de dezembro':
            item['detalhe'] += ' (coincide com o ano civil; cláusula mantida como no modelo)'
        resultado.append(item)
    return resultado


def _qualificar(pessoa):
    """Qualificação do preâmbulo: FED-15, Cap. II, Seção I, item 3, I."""
    estado_civil = pessoa.get('estado_civil') or '[PREENCHER: estado civil]'
    if str(pessoa.get('estado_civil') or '').lower().startswith('casad'):
        estado_civil += ' sob o regime de %s' % (pessoa.get('regime_bens') or '[PREENCHER: regime de bens]')
    partes = ['**%s**' % str(pessoa.get('nome') or '[PREENCHER: nome]').upper(),
              pessoa.get('nacionalidade') or '[PREENCHER: nacionalidade]', estado_civil]
    if str(pessoa.get('estado_civil') or '').lower().startswith('solteir'):
        partes.append('nascido(a) em %s' % (data_br(pessoa.get('data_nascimento')) or '[PREENCHER: data de nascimento]'))
    partes += [pessoa.get('profissao') or '[PREENCHER: profissão]',
               'CPF nº %s' % (pessoa.get('cpf') or '[PREENCHER: CPF]'),
               'residente e domiciliado(a) em %s' % (pessoa.get('residencia') or '[PREENCHER: endereço residencial]')]
    return ', '.join(partes)


def _texto_prazo(empresa):
    prazo = str(empresa.get('prazo') or 'indeterminado').strip().lower()
    inicio = empresa.get('inicio_atividades')
    if prazo != 'indeterminado':
        return None
    if _vazio(inicio) or str(inicio).strip().lower() in ('na data do registro', 'data do registro', 'registro'):
        return 'A presente sociedade terá o prazo de duração indeterminado e iniciará suas atividades a partir do registro do contrato social.'
    data = data_br(inicio)
    if not re.fullmatch(r'\d{2}/\d{2}/\d{4}', data or ''):
        return None
    return 'A presente sociedade terá o prazo de duração indeterminado e iniciará suas atividades em %s.' % data


def _texto_integralizacao(empresa, varios):
    integ = empresa.get('integralizacao') or {}
    if str(integ.get('forma') or '').strip().lower() != 'moeda corrente':
        return None
    quem = 'pelos sócios da seguinte forma:' if varios else 'pelo sócio único.'
    if integ.get('momento') == 'no ato':
        return 'O capital encontra-se subscrito e integralizado ' + quem
    if integ.get('data_limite'):
        inicio = data_br(integ.get('data_inicio')) or '[PREENCHER: data de início da integralização]'
        return 'O capital encontra-se subscrito e será integralizado até %s, em moeda corrente do País, a partir de %s%s' % (
            data_br(integ['data_limite']), inicio, ', sendo distribuídas conforme segue:' if varios else '.')
    return None


def montar_minuta(ficha, quotas, modelo_texto):
    empresa = ficha.get('empresa') or {}
    end = ficha.get('endereco') or {}
    socios = ficha.get('socios') or []
    varios = len(socios) > 1
    adm = empresa.get('administracao') or {}
    nomes = [n for n in empresa.get('nomes_pretendidos') or [] if n]
    denominacao = nomes[0] if nomes else None
    administradores = [s.get('nome') for s in socios if s.get('administrador')]
    nao_socios = adm.get('nao_socios') or []
    plural_adm = len(administradores) + len(nao_socios) > 1
    modo = adm.get('modo') or (None if plural_adm else 'isoladamente')
    texto_adm = None
    if administradores or nao_socios:
        designados = ['**%s**' % str(n).upper() for n in administradores]
        designados += [_qualificar(n) for n in nao_socios]
        texto_adm = '%s na função de %s da sociedade %s, com os poderes e atribuições de gerir e administrar os negócios da sociedade, representá-la ativa e passivamente, judicial e extrajudicialmente, perante órgãos públicos, instituições financeiras, entidades privadas e terceiros em geral, bem como praticar todos os demais atos necessários à consecução dos objetivos ou à defesa dos interesses e direitos da sociedade, autorizado o uso do nome empresarial %s, vedado, no entanto, em atividades estranhas ao objeto como fiança, aval, endosso.' % (
            'Ficam investidos' if plural_adm else 'Fica investido(a)', 'administradores' if plural_adm else 'administrador(a)',
            juntar(designados), modo or '[PREENCHER: isoladamente ou em conjunto]')
    endereco = None
    if not any(_vazio(end.get(c)) for c in ('logradouro', 'numero', 'bairro', 'municipio', 'cep')):
        endereco = '%s, %s%s, %s, %s/%s, CEP %s' % (
            end['logradouro'], end['numero'], ', ' + end['complemento'] if end.get('complemento') else '',
            end['bairro'], end['municipio'], end.get('uf') or 'PR', end['cep'])
    quadro = None
    if quotas and varios:
        linhas = ['| Sócio | Nº de quotas | Valor (R$) | Percentual |', '|---|---:|---:|---:|']
        for q in quotas['socios']:
            linhas.append('| %s | %s | %s | %s%% |' % (q['socio'], milhar(q['quotas']), brl(q['valor']),
                                                       q['percentual'].replace('.', ',')))
        linhas.append('| **Total** | **%s** | **%s** | **100%%** |' % (milhar(quotas['total_quotas']), brl(quotas['capital'])))
        quadro = '\n'.join(linhas)
    porte = str(empresa.get('porte') or '').upper()
    clausulas = empresa.get('clausulas') or {}
    fantasia = empresa.get('nome_fantasia')
    if denominacao and fantasia:
        texto_nome = 'A Sociedade girará sob o nome empresarial de **%s** (doravante denominada “sociedade”), podendo adotar, para fins de exploração comercial, o nome fantasia de **%s**.' % (denominacao.upper(), fantasia)
    elif denominacao:
        texto_nome = 'A sociedade adotará o seguinte nome empresarial: **%s**.' % denominacao.upper()
    else:
        texto_nome = None
    if varios:
        falecimento = ('Falecendo ou interditado o sócio, o(s) sócio(s) remanescente(s) decidirá(ão) se a sociedade continuará suas atividades com os herdeiros e sucessores e o incapaz. Não sendo de interesse do(s) remanescente(s), deverá proceder com o devido pagamento ao(s) herdeiro(s) na forma da lei (art. 1.031 do Código Civil), cabendo aos remanescentes a prática dos atos de registro da dissolução parcial.')
    else:
        falecimento = ('Falecendo ou interditado o sócio único, a sociedade continuará suas atividades com os herdeiros e sucessores e o incapaz. Não sendo possível ou inexistindo interesse destes, a sociedade será dissolvida.')
    regencia = ('Por este ato determina-se a regência supletiva da sociedade pelo regramento da sociedade anônima, conforme dispõe o parágrafo único do art. 1.053 do Código Civil.'
                if clausulas.get('regencia_supletiva_sa') else
                'Nos casos omissos aplicar-se-ão as disposições gerais da legislação em vigor sobre sociedades, especialmente o Código Civil, Lei nº 10.406, de 10 de janeiro de 2002.')
    valores = {
        'denominacao_maiusculas': denominacao.upper() if denominacao else None, 'texto_nome': texto_nome,
        'qualificacao_socios': ';\n\n'.join(_qualificar(s) for s in socios) + ('.' if socios else ''),
        'resolvem': 'Resolvem' if varios else 'Resolve',
        'endereco_sede': endereco, 'objeto_social': objeto_social(empresa),
        'texto_prazo': _texto_prazo(empresa),
        'capital_valor': brl(quotas['capital']) if quotas else None,
        'capital_extenso': extenso_reais(quotas['capital']) if quotas else None,
        'total_quotas': milhar(quotas['total_quotas']) if quotas else None,
        'valor_quota': brl(quotas['valor_quota']) if quotas else None,
        'valor_quota_extenso': extenso_reais(quotas['valor_quota']) if quotas else None,
        'texto_integralizacao': _texto_integralizacao(empresa, varios), 'quadro_quotas': quadro if varios else '',
        'texto_administracao': texto_adm,
        'o_administrador': 'Os administradores' if plural_adm else 'O(A) administrador(a)',
        'o_administrador_prestara': 'os administradores prestarão' if plural_adm else 'o(a) administrador(a) prestará',
        'declara': 'declaram' if plural_adm else 'declara', 'esta_impedido': 'estão impedidos' if plural_adm else 'está impedido(a)',
        'o_socio_administrador': 'os sócios administradores' if plural_adm else 'o(a) sócio(a) administrador(a)',
        'destino_lucros': 'aos sócios os lucros ou perdas apurados na proporção de suas quotas' if varios else 'ao sócio único os lucros ou perdas apurados',
        'fim_exercicio': empresa.get('fim_exercicio') or '31 de dezembro',
        'porte_extenso': {'ME': 'Microempresa - ME', 'EPP': 'Empresa de Pequeno Porte - EPP'}.get(porte),
        'texto_regencia': regencia, 'texto_falecimento': falecimento,
        'foro': '%s/%s' % (end['municipio'], end.get('uf') or 'PR') if end.get('municipio') else None,
        'estarem_justos': 'estarem justos e contratados' if varios else 'estar justo(a) e contratado(a)',
        'obrigam_se': 'obrigam-se' if varios else 'obriga-se',
        'pelos_socios': 'pelos sócios' if varios else 'pelo sócio',
        'local_data': '%s/%s, [PREENCHER: data de assinatura]' % (end.get('municipio') or '[PREENCHER: município]', end.get('uf') or 'PR'),
        'assinaturas': '\n\n'.join('**%s**  \nassinatura eletrônica (%s)' % (
            str(s.get('nome') or '[PREENCHER: nome]').upper(), s.get('assinatura') or '[PREENCHER: forma de assinatura]') for s in socios),
    }
    flags = {
        'varios_socios': varios,
        'objeto_na_sede': end.get('atividade_no_endereco') is True,
        'pro_labore': clausulas.get('pro_labore', True) is not False,
        'exclusao_justa_causa': bool(clausulas.get('exclusao_justa_causa')) and varios,
        'enquadramento': bool(empresa.get('enquadramento_em_clausula')) and porte in ('ME', 'EPP'),
        'visto_advogado': porte not in ('ME', 'EPP'),
    }
    corpo, notas, secoes = preencher_modelo(modelo_texto, valores, flags)
    pendentes = sorted(set(re.findall(r'\[PREENCHER: ([^\]]+)\]', corpo)))
    obrigatorias = conferir_clausulas(secoes, ficha)
    linhas = [corpo, '---', '', '## Notas para a contadora (apagar antes de protocolar)', '',
              'Minuta de trabalho gerada por script a partir de `modelos/contrato-social-ltda.md`, que segue o modelo '
              'de contrato social de constituição do Manual de Registro de Sociedade Limitada (societario:FED-15, '
              'Cap. III, compilado até a IN DREI 01/2024). A contadora confere a minuta e escolhe as opções do modelo '
              'antes de usar no Empresa Fácil.', '',
              '### Cláusulas obrigatórias (%s)' % FONTE_CLAUSULAS, '',
              '| Inciso | Cláusula | Situação | Onde ou o que falta |', '|---|---|---|---|']
    linhas += ['| %s | %s | %s | %s |' % (c['inciso'], c['clausula'], c['situacao'], c['detalhe'].replace('|', '/')) for c in obrigatorias]
    linhas += ['', '### Base de cada cláusula', '', '| Cláusula | Base |', '|---|---|']
    linhas += ['| %s | %s |' % (secao, nota.replace('|', '/')) for secao, nota in notas]
    if pendentes:
        linhas += ['', 'Campos ainda a preencher: ' + '; '.join(pendentes) + '.']
    return '\n'.join(linhas) + '\n', pendentes, obrigatorias

# ---------------------------------------------------------------- montagem


def contexto_risco(ficha):
    """Monta o contexto do classificar_risco a partir da ficha."""
    empresa = ficha.get('empresa') or {}
    end = ficha.get('endereco') or {}
    comp = ficha.get('viabilidade_complementar') or {}
    risco = ficha.get('risco') or {}
    unidades = empresa.get('tipo_unidade')
    unidades = [unidades] if isinstance(unidades, str) else list(unidades or [])
    return {
        'tipos_unidade': [u for u in unidades if u],
        'formas_atuacao': [f for f in empresa.get('forma_atuacao') or [] if f],
        'residencial': end.get('residencial'),
        'reside_no_local': comp.get('reside_no_local'),
        'atendimento_publico': comp.get('atendimento_publico_no_local'),
        'estoque': comp.get('estoque_no_local'),
        'carga_descarga': comp.get('carga_descarga_no_local'),
        'atividade_no_endereco': end.get('atividade_no_endereco'),
        'incendio_baixo': risco.get('incendio_baixo'),
        'respostas_estadual': risco.get('respostas_estadual') or {},
        'cnae_curitiba': risco.get('cnae_curitiba') or {},
    }


def _fonte_entra(info, municipio, risco):
    if info.get('municipio') and info['municipio'] != classificar_risco.chave_municipio(municipio):
        return False
    if info.get('so_se') == 'licenciamento':
        consolidado = (risco or {}).get('consolidado', {})
        return consolidado.get('estadual') != 'baixo' or consolidado.get('municipal') not in ('baixo', None)
    return True


def montar(ficha, pop='SOC-12', hoje=None, precos=None, dados_risco=None, fontes=None,
           modelo_texto=None, pasta_entradas=None, permitir_ficticia=False, pop_conferido_por='pendente'):
    """Analisa a ficha e devolve o resultado completo (sem gravar nada)."""
    if pop not in POPS:
        raise ValueError('POP deve ser SOC-10 ou SOC-12')
    hoje = hoje or dt.date.today().isoformat()
    precos = precos or carregar_json(PRECOS_PADRAO)
    fontes = fontes or carregar_json(FONTES_PADRAO)
    modelo_texto = modelo_texto if modelo_texto is not None else MODELO_CONTRATO.read_text(encoding='utf-8')
    achados = Achados(pop)
    analisar_socios(ficha, achados, hoje, pasta_entradas)
    analisar_empresa(ficha, achados, pasta_entradas)
    analisar_endereco(ficha, achados, pasta_entradas)
    quotas = calcular_quotas(ficha, achados)
    empresa = ficha.get('empresa') or {}
    end = ficha.get('endereco') or {}
    municipio = end.get('municipio') or ''
    codigos = [c.get('codigo') for c in empresa.get('cnaes') or [] if c.get('codigo')]
    try:
        risco = classificar_risco.classificar(codigos, municipio, end.get('uf') or 'PR', dados_risco, hoje,
                                              contexto_risco(ficha), permitir_ficticia)
    except ValueError as erro:
        achados.parar('classificação de risco não rodou: %s' % erro)
        risco = None
    if risco:
        if risco['lacunas']:
            ids = sorted({f['id'] for f in risco['fontes'] if f['estado'] != 'conferido'} |
                         ({'societario:PR-27'} if 'pinhais' in classificar_risco.chave_municipio(municipio) else set()))
            achados.ressalva('%s na classificação de risco (%s). Tratamento: conferir o nível no resultado da consulta de viabilidade do Empresa Fácil antes de orientar o cliente sobre alvará e licenças.' % (
                LACUNA, '; '.join(ids) or 'sem tabela municipal'))
        achados.avisos.extend(risco['avisos'])
        consolidado = risco['consolidado']
        fora_baixo = consolidado.get('municipal') in ('medio', 'alto', classificar_risco.MEDIO_OU_ALTO) or \
            consolidado.get('estadual') == classificar_risco.FORA_LISTA
        if fora_baixo:
            achados.ressalva('atividade fora do baixo risco: licenças e vistorias depois do CNPJ (%s)' % '; '.join(risco['efeitos']))
        if classificar_risco.A_CONFIRMAR in consolidado.values():
            achados.ressalva('risco ainda a confirmar (estadual %s; municipal %s): depende das respostas da entrevista e das escolhas da contadora listadas abaixo' % (
                consolidado.get('estadual'), consolidado.get('municipal')))
        for item in risco['confirmar']:
            achados.ressalva('nível a confirmar na consulta de viabilidade: ' + item)
        for condicao in risco['condicoes']:
            achados.ressalva('baixo risco com condição a confirmar: ' + condicao)
        for pergunta in risco['perguntas']:
            if pergunta['para'] == 'cliente':
                achados.pergunta(2, pergunta['texto'])
            elif pergunta['texto'] not in achados.decisoes:
                achados.decisoes.append(pergunta['texto'])
    taxa = taxa_jucepar(precos, hoje, empresa.get('porte'))
    if taxa['valor'] is None:
        achados.ressalva('%s. Tratamento: o valor oficial aparece na guia gerada no Empresa Fácil; a contadora confere antes de pagar.' % taxa['texto'])
    else:
        achados.ressalva('taxa da JUCEPAR calculada pela soma dos eventos (R$ %s); %s. Tratamento: conferir o valor da guia gerada no Empresa Fácil antes de pagar.' % (
            brl(taxa['valor']), taxa.get('cobranca') or 'regra de cobrança não confirmada'))
        if taxa.get('aviso'):
            achados.ressalva(taxa['aviso'])
    minuta, campos_minuta, obrigatorias = montar_minuta(ficha, quotas, modelo_texto)
    for c in obrigatorias:
        if c['situacao'] in ('falta', 'incompleta'):
            texto = 'minuta sem cláusula obrigatória completa: inciso %s (%s), %s; %s' % (
                c['inciso'], c['clausula'], c['detalhe'], FONTE_CLAUSULAS + ', societario:FED-15')
            if pop == 'SOC-12':
                achados.parar(texto)
            else:
                achados.ressalva(texto)
    perguntas = []
    for _, texto in sorted(achados.perguntas, key=lambda p: p[0]):
        if texto not in perguntas:
            perguntas.append(texto)
    lista_fontes = []
    for fid, info in fontes['fontes'].items():
        if not _fonte_entra(info, municipio, risco):
            continue
        item = {'id': fid, 'nome': info['nome'], 'vigencia': info.get('vigencia'),
                'verificado_em': info.get('verificado_em')}
        if fid == precos['fonte']['id']:
            item['verificado_em'] = precos.get('verificado_em')
        elif risco and fid in {f['id'] for f in risco['fontes']}:
            item['verificado_em'] = next(f['verificado_em'] for f in risco['fontes'] if f['id'] == fid)
        if info.get('nota'):
            item['nota'] = info['nota']
        lista_fontes.append(item)
    reverificar = sorted(d for d in [precos.get('reverificar_em')] + [f.get('reverificar_em') for f in (risco or {}).get('fontes', [])] if d)
    if pop_conferido_por in (None, '', 'pendente'):
        motivos_ressalva = ['POP %s ainda não conferido pela Day' % pop]
    else:
        motivos_ressalva = []
    sem_verificacao = [f['id'] for f in lista_fontes if not f['verificado_em']]
    if sem_verificacao:
        motivos_ressalva.append('fonte sem verificado_em (catálogo parcial ou inacessível): %s' % ', '.join(sem_verificacao))
    if reverificar and reverificar[0] <= hoje:
        motivos_ressalva.append('reverificação vencida em %s' % data_br(reverificar[0]))
    estado = 'BLOQUEADO' if achados.bloqueios else ('COM RESSALVA' if achados.ressalvas or motivos_ressalva else 'PRONTO')
    return {
        'pop': pop, 'cliente': ficha.get('cliente'), 'competencia': ficha.get('competencia'),
        'gerado_em': hoje, 'ficticio': bool(ficha.get('ficticio')), 'pop_conferido_por': pop_conferido_por or 'pendente',
        'estado_sugerido': estado, 'bloqueios': achados.bloqueios, 'ressalvas': achados.ressalvas,
        'avisos': achados.avisos, 'motivos_ressalva_pop': motivos_ressalva,
        'checklist': achados.checklist, 'faltas': achados.faltas,
        'entrevista': {'agora': perguntas[:3], 'depois': perguntas[3:]},
        'decisoes_contadora': achados.decisoes, 'taxa': taxa, 'risco': risco, 'quotas': quotas,
        'minuta': minuta, 'campos_minuta': campos_minuta, 'clausulas_obrigatorias': obrigatorias,
        'fontes': lista_fontes, 'reverificar_em': reverificar[0] if reverificar else None,
        'atos_da_contadora': atos_da_contadora(pop),
    }


def atos_da_contadora(pop):
    atos = ['Aprovar e enviar a mensagem ao cliente (a IA não envia)']
    if pop == 'SOC-12':
        atos += [
            'Fazer a consulta de viabilidade e preencher a FCN no Empresa Fácil com o dossiê (societario:PR-16)',
            'Gerar a taxa da Junta e conferir o valor da guia antes de pagar',
            'Mandar o link de assinatura aos sócios (SOC-13) e protocolar depois da compensação da taxa',
            'Depois do deferimento: escolher o regime e emitir o CNPJ no MAT pelo gov.br dela (societario:RFB-11); portal da RFB: só a contadora, sem robô (Termo de Uso da RFB, item 7.2.2, softwares:ECAC-06)',
            'Autorização de acesso no Portal de Serviços da Receita (SOC-18): o cliente concede pelo gov.br dele e a contadora valida em até 30 dias, no navegador dela; nada automatizado (comum:RFB-28, art. 13; softwares:ECAC-06, item 7.2.2)',
        ]
    return atos


# ---------------------------------------------------------------- textos


def _lista(itens, vazio='nenhum'):
    return '\n'.join('- ' + i for i in itens) if itens else '- ' + vazio


def render_checklist(resultado):
    linhas = ['| Grupo | Item | Situação | Arquivo |', '|---|---|---|---|']
    for c in resultado['checklist']:
        linhas.append('| %s | %s | %s | %s |' % (c['grupo'], c['item'], c['situacao'], c['arquivo'] or ''))
    return '\n'.join(linhas)


def render_dossie(ficha, resultado):
    empresa = ficha.get('empresa') or {}
    end = ficha.get('endereco') or {}
    q = resultado['quotas']
    risco = resultado['risco'] or {'cnaes': [], 'consolidado': {}, 'efeitos': [], 'lacunas': []}
    taxa = resultado['taxa']
    cnaes = sorted(empresa.get('cnaes') or [], key=lambda c: not c.get('principal'))
    linhas = ['# Dossiê de abertura · %s · %s' % (resultado['cliente'], resultado['pop']), '',
              'Estado sugerido: **%s**. Preparado por script para a contadora conferir e digitar no Empresa Fácil. '
              'Nada foi enviado, gerado, assinado ou protocolado.' % resultado['estado_sugerido'], '']
    if resultado['ficticio']:
        linhas += ['> Ficha fictícia: nenhum dado aqui é de cliente real.', '']
    linhas += ['## 1. Consulta de viabilidade', '',
               '- Nomes pretendidos: %s' % '; '.join(empresa.get('nomes_pretendidos') or []),
               '- Natureza jurídica e porte: %s; %s' % (empresa.get('natureza_juridica') or '[PREENCHER]', empresa.get('porte') or '[PREENCHER]'),
               '- Endereço: %s, %s%s, %s, %s/%s, CEP %s' % (end.get('logradouro'), end.get('numero'),
                                                          ', ' + end['complemento'] if end.get('complemento') else '',
                                                          end.get('bairro'), end.get('municipio'), end.get('uf'), end.get('cep')),
               '- Indicação fiscal: %s' % (end.get('indicacao_fiscal') or 'FALTA'),
               '- Natureza do imóvel: %s; residencial: %s; área: %s m²' % (
                   end.get('natureza_imovel') or 'a perguntar',
                   {True: 'sim', False: 'não'}.get(end.get('residencial'), 'a perguntar'), end.get('area_m2') or 'a informar'),
               '- Exerce atividade no endereço: %s' % {True: 'sim', False: 'não'}.get(end.get('atividade_no_endereco'), 'a perguntar'),
               '- Objeto: %s' % (objeto_social(empresa) or '[PREENCHER]'),
               '- Tipo de unidade: %s; forma de atuação: %s' % (empresa.get('tipo_unidade') or 'a definir',
                                                                ', '.join(empresa.get('forma_atuacao') or []) or 'a definir'),
               '', '| CNAE | Descrição | Principal |', '|---|---|---|']
    linhas += ['| %s | %s | %s |' % (c.get('codigo'), c.get('descricao'), 'sim' if c.get('principal') else 'não') for c in cnaes]
    complementar = ficha.get('viabilidade_complementar') or {}
    linhas += ['', 'Perguntas complementares da viabilidade:', '']
    linhas += ['- %s %s' % (texto[0].upper() + texto[1:], {True: 'Sim.', False: 'Não.'}.get(complementar.get(chave), 'A perguntar.'))
               for chave, texto in VIABILIDADE]
    linhas += ['', '## 2. FCN', '']
    if q:
        integ = empresa.get('integralizacao') or {}
        linhas += ['- Capital social: R$ %s (%s), %s quotas de R$ %s' % (brl(q['capital']), extenso_reais(q['capital']),
                                                                       milhar(q['total_quotas']), brl(q['valor_quota'])),
                   '- Integralização: %s, %s' % (integ.get('forma') or 'a definir',
                                                integ.get('momento') or data_br(integ.get('data_limite')) or 'a definir'),
                   '', '| Sócio | Quotas | Valor (R$) | % | Administra | Assina por |', '|---|---:|---:|---:|---|---|']
        por_nome = {s.get('nome'): s for s in ficha.get('socios') or []}
        for linha in q['socios']:
            s = por_nome.get(linha['socio'], {})
            linhas.append('| %s | %s | %s | %s | %s | %s |' % (linha['socio'], milhar(linha['quotas']), brl(linha['valor']),
                                                              linha['percentual'].replace('.', ','),
                                                              'sim' if s.get('administrador') else 'não', s.get('assinatura') or 'a perguntar'))
    else:
        linhas.append('- Quadro de quotas: não calculado (ver bloqueios)')
    contato = empresa.get('contato') or {}
    adm = empresa.get('administracao') or {}
    clausulas = empresa.get('clausulas') or {}
    sim_nao = {True: 'sim', False: 'não'}
    linhas += ['', '- Início das atividades: %s; prazo: %s' % (data_br(empresa.get('inicio_atividades')) or 'a definir', empresa.get('prazo') or 'indeterminado'),
               '- Contato no CNPJ: %s; %s' % (contato.get('email') or 'FALTA', contato.get('telefone') or 'FALTA'),
               '- Administração: %s' % (adm.get('modo') or 'a definir'),
               '- Cláusulas: regência supletiva pela S/A: %s; exclusão por justa causa: %s; foro: %s; fim do exercício: %s' % (
                   sim_nao.get(clausulas.get('regencia_supletiva_sa'), 'a decidir'), sim_nao.get(clausulas.get('exclusao_justa_causa'), 'a decidir'),
                   end.get('municipio') or 'a definir', empresa.get('fim_exercicio') or '31 de dezembro'),
               '- Contador solicitante: %s (%s)' % ((ficha.get('contador_solicitante') or {}).get('nome') or 'FALTA',
                                                    (ficha.get('contador_solicitante') or {}).get('crc') or 'FALTA'),
               '- Regime tributário: %s (%s)' % ((empresa.get('regime_tributario') or {}).get('regime') or 'a definir',
                                                 'definido pela contadora' if (empresa.get('regime_tributario') or {}).get('definido_pela_contadora') else 'NÃO definido pela contadora'),
               '', '## 3. Taxa da Junta', '', '- ' + taxa['texto']]
    linhas += ['- ato %s, evento %s: %s, R$ %s (linha %s de %s)' % (i['ato'], i['evento'], i['descricao'], brl(i['valor']),
                                                                    i['linha_origem'], taxa.get('arquivo_base')) for i in taxa.get('itens', [])]
    if taxa.get('cobranca'):
        linhas.append('- Atenção: ' + taxa['cobranca'])
    linhas += ['',
               '## 4. Contrato social', '',
               '- Tipo: %s' % (empresa.get('tipo_contrato') or 'a decidir pela contadora'),
               '- Minuta: `minuta-contrato-social.md` (modelo do FED-15, Cap. III; ver notas no fim dela)',
               '- Cláusulas obrigatórias (%s): %s' % (FONTE_CLAUSULAS, '; '.join(
                   '%s %s' % (c['inciso'], c['situacao']) for c in resultado['clausulas_obrigatorias'])), '',
               '## 5. Risco e licenças', '']
    for item in risco['cnaes']:
        linhas.append('- %s %s: estadual %s (%s); municipal %s (%s)' % (
            item['cnae'], item.get('descricao', ''), item['estadual']['nivel'], item['estadual'].get('motivo', ''),
            item['municipal']['nivel'], item['municipal'].get('motivo', '')))
    linhas.append('- Consolidado (maior nível, critério conservador): estadual %s; municipal %s' % (
        risco['consolidado'].get('estadual'), risco['consolidado'].get('municipal')))
    linhas += ['- ' + e for e in risco['efeitos']]
    linhas += ['', '## 6. Checklist de documentos (SOC-10)', '', render_checklist(resultado), '',
               '## 7. Entrevista', '', 'Perguntar agora:', '', _lista(resultado['entrevista']['agora']), '',
               'Depois:', '', _lista(resultado['entrevista']['depois']), '',
               '## 8. Para a contadora decidir e fazer', '', _lista(resultado['decisoes_contadora'] + resultado['atos_da_contadora']), '',
               '## 9. Bloqueios e ressalvas', '', 'Bloqueios:', '', _lista(resultado['bloqueios']), '',
               'Ressalvas:', '', _lista(resultado['ressalvas']), '']
    return '\n'.join(linhas) + '\n'


def render_mensagem(ficha, resultado):
    faltas = [c for c in resultado['checklist'] if c['situacao'] == 'faltando']
    perguntas = resultado['entrevista']['agora'] + resultado['entrevista']['depois']
    linhas = ['# Mensagem ao cliente (rascunho: enviar só depois do ok da contadora)', '',
              'Olá! Para seguirmos com a abertura da %s, precisamos de:' % (ficha.get('cliente') or 'empresa'), '']
    if not faltas and not perguntas:
        linhas += ['Nada pendente do seu lado por enquanto. Vamos seguir com a consulta de viabilidade.']
    else:
        linhas += ['- %s (%s)' % (c['item'], c['grupo']) for c in faltas]
        linhas += ['- ' + p for p in perguntas]
    linhas += ['', 'Pode mandar por aqui mesmo. Obrigada!']
    return '\n'.join(linhas) + '\n'

# ---------------------------------------------------------------- pacote


FICHA_DOC = 'ficha da abertura em JSON (modelo em modelos/ficha-abertura.exemplo.json)'
# Documentos da ficha do POP (entradas obrigatórias que mudam o resultado) que a ficha JSON traz.
DOCUMENTOS_NA_FICHA = [
    ('indicação fiscal ou inscrição imobiliária do endereço', lambda f: not _vazio((f.get('endereco') or {}).get('indicacao_fiscal'))),
    ('CNAEs, objeto e tipo de unidade definidos pela contadora', lambda f: bool((f.get('empresa') or {}).get('cnaes_definidos_pela_contadora'))
     and bool((f.get('empresa') or {}).get('cnaes')) and bool((f.get('empresa') or {}).get('tipo_unidade'))),
    ('capital social, quotas, datas de integralização e início das atividades', lambda f: not _vazio((f.get('empresa') or {}).get('capital_social'))
     and bool((f.get('empresa') or {}).get('integralizacao'))),
    ('escolha entre contrato padrão e contrato próprio, com a minuta se for próprio', lambda f: not _vazio((f.get('empresa') or {}).get('tipo_contrato'))),
]


def documento_da_ficha(ficha):
    """Texto do campo documento da entrada: o nome da ficha e os documentos da ficha do POP que ela traz."""
    return '; '.join([FICHA_DOC] + [doc for doc, tem in DOCUMENTOS_NA_FICHA if tem(ficha)])


def ler_entradas(entrega):
    """Lê as entradas já registradas no entrega.md (por pacote_entrega.py registrar-entrada)."""
    if not Path(entrega).is_file():
        return []
    dados, _ = pacote_entrega.ler_entrega(Path(entrega).parent)
    return [e for e in dados.get('entradas') or [] if isinstance(e, dict) and e.get('arquivo')]


def render_entrega(resultado, entradas, produzidos, hora):
    r = resultado
    ressalvas = r['ressalvas'] + r['motivos_ressalva_pop']
    if r['bloqueios']:
        motivo = '%d bloqueio(s)' % len(r['bloqueios'])
    elif ressalvas:
        motivo = '%d ressalva(s)' % len(ressalvas)
    else:
        motivo = 'tudo conferido'
    competencia = r['competencia'] or r['gerado_em'][:7]
    dados = {
        'pop': r['pop'], 'pop_conferido_por': r['pop_conferido_por'], 'skill': 'ac-societario',
        'cliente': r['cliente'], 'competencia': competencia, 'gerado_em': hora, 'estado': r['estado_sugerido'],
        'entradas': entradas, 'produzidos': produzidos,
        'fontes': [{'id': f['id'], 'vigencia': f['vigencia'], 'verificado_em': f['verificado_em']} for f in r['fontes']],
        'reverificar_em': r['reverificar_em'], 'ressalvas': ressalvas, 'bloqueios': r['bloqueios'],
    }
    ano, mes = competencia.split('-')[:2]
    corpo = ['# %s %s · %s · %s/%s' % (r['pop'], TITULOS[r['pop']], r['cliente'], mes, ano),
             'Estado: %s (%s)' % (r['estado_sugerido'], motivo), '',
             '## Entradas', '']
    corpo += ['- %s (sha256 %s)' % (e['arquivo'], (e.get('sha256') or '')[:12]) for e in entradas] or ['- nenhuma']
    corpo += ['', '## O que foi produzido', '']
    corpo += ['- ' + p for p in produzidos]
    corpo += ['', '## Conferências', '',
              '| Conferência | Resultado |', '|---|---|',
              '| Documentos e dados do checklist SOC-10 | %d recebido(s) ou informado(s), %d faltando |' % (
                  sum(1 for c in r['checklist'] if c['situacao'] != 'faltando'),
                  sum(1 for c in r['checklist'] if c['situacao'] == 'faltando')),
              '| Quotas somam o capital | %s |' % ('sim: %s quotas, R$ %s' % (milhar(r['quotas']['total_quotas']), brl(r['quotas']['capital'])) if r['quotas'] else 'não calculado'),
              '| Taxa da JUCEPAR | %s |' % r['taxa']['texto'].replace('|', '/'),
              '| Risco consolidado | estadual %s; municipal %s |' % (
                  (r['risco'] or {}).get('consolidado', {}).get('estadual'), (r['risco'] or {}).get('consolidado', {}).get('municipal')),
              '| Cláusulas obrigatórias da minuta (%s) | %s |' % (FONTE_CLAUSULAS, '; '.join(
                  '%s %s' % (c['inciso'], c['situacao']) for c in r['clausulas_obrigatorias'])),
              '| Campos da minuta a preencher | %s |' % ('; '.join(r['campos_minuta']) or 'nenhum'),
              '', '## Fontes', '']
    corpo += ['- %s (%s), vigência: %s, verificada em %s%s' % (
        f['id'], f['nome'], f['vigencia'] or 'a confirmar', f['verificado_em'] or 'PENDENTE',
        '; ' + f['nota'] if f.get('nota') else '') for f in r['fontes']]
    corpo += ['', '## Pendências e lacunas', '']
    corpo += ['- ' + x for x in r['faltas'] + [l for l in ((r['risco'] or {}).get('lacunas') or [])]] or ['- nenhuma']
    corpo += ['', '## Para a contadora decidir', '']
    numerados = r['bloqueios'] + ressalvas + r['decisoes_contadora'] + r['atos_da_contadora']
    corpo += ['%d. %s' % (i, x) for i, x in enumerate(numerados, start=1)]
    corpo += ['', '## Estado final', '',
              '%s. Ato externo: protocolo na Junta e na REDESIM, assinatura, taxa e CNPJ são da contadora; '
              'a IA não opera o Empresa Fácil, o gov.br nem o e-CAC.' % r['estado_sugerido'], '']
    return pacote_entrega._montar_entrega(dados, '\n'.join(corpo))


def gravar_pacote(ficha_path, saida, resultado, ficha, hora=None):
    saida = Path(saida)
    (saida / 'entradas').mkdir(parents=True, exist_ok=True)
    entrega = saida / 'entrega.md'
    entradas = ler_entradas(entrega)
    nome_ficha = 'entradas/' + Path(ficha_path).name
    destino = saida / nome_ficha
    if Path(ficha_path).resolve() != destino.resolve():
        shutil.copyfile(ficha_path, destino)
    entradas = [e for e in entradas if e['arquivo'] != nome_ficha]
    entradas.insert(0, {'arquivo': nome_ficha, 'sha256': sha256(destino), 'documento': documento_da_ficha(ficha)})
    arquivos = {
        'dossie-abertura.md': render_dossie(ficha, resultado),
        'minuta-contrato-social.md': resultado['minuta'],
        'mensagem-cliente.md': render_mensagem(ficha, resultado),
    }
    dados = {k: v for k, v in resultado.items() if k != 'minuta'}
    arquivos['abertura.json'] = json.dumps(dados, ensure_ascii=False, indent=2) + '\n'
    for nome, texto in arquivos.items():
        (saida / nome).write_text(texto, encoding='utf-8')
    hora = hora or dt.datetime.now(dt.timezone(dt.timedelta(hours=-3))).replace(microsecond=0).isoformat()
    entrega.write_text(render_entrega(resultado, entradas, sorted(arquivos), hora), encoding='utf-8')
    return sorted(arquivos) + ['entrega.md']


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    parser.add_argument('ficha')
    parser.add_argument('--saida', required=True, help='pasta do pacote (Clientes/<cliente>/<AAAA-MM>/<POP>/)')
    parser.add_argument('--pop', default='SOC-12', choices=POPS)
    parser.add_argument('--hoje', help='data de geração AAAA-MM-DD (padrão: hoje)')
    parser.add_argument('--hora', help='gerado_em completo (ISO), para pacotes reproduzíveis')
    parser.add_argument('--pop-conferido-por', default='pendente')
    parser.add_argument('--conferir-arquivos', action='store_true',
                        help='marca como faltando o documento citado na ficha que não está em entradas/')
    args = parser.parse_args(argv)
    ficha = carregar_json(args.ficha)
    pasta_entradas = Path(args.saida) / 'entradas' if args.conferir_arquivos else None
    resultado = montar(ficha, args.pop, args.hoje, pasta_entradas=pasta_entradas,
                       pop_conferido_por=args.pop_conferido_por)
    gravados = gravar_pacote(args.ficha, args.saida, resultado, ficha, args.hora)
    print(json.dumps({'estado_sugerido': resultado['estado_sugerido'], 'bloqueios': resultado['bloqueios'],
                      'ressalvas': resultado['ressalvas'], 'gravados': gravados}, ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main())
