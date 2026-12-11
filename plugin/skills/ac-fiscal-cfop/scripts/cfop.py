#!/usr/bin/env python3
"""Consulta e conferência de CFOP + CST/CSOSN com a tabela oficial versionada.

Só usa biblioteca padrão do Python 3. Exemplos:

  python3 scripts/cfop.py versao
  python3 scripts/cfop.py codigo 5102
  python3 scripts/cfop.py buscar "bonificação" --sentido saida --destino interna
  python3 scripts/cfop.py operacao "devolvi ao fornecedor"
  python3 scripts/cfop.py conferir --cfop 5.405 --modelo 65 --regime simples --csosn 500
  python3 scripts/cfop.py cardapio cardapio/MODELO-cardapio-cliente.csv
  python3 scripts/cfop.py cardapio cardapio/MODELO-cardapio-cliente.csv --buscar venda

Acrescente --json a qualquer comando para saída estruturada.

O script nunca escolhe o código pela pessoa: ele mostra o que a tabela oficial
diz e o que a SEFAZ rejeitaria. Quem aprova é a responsável técnica.
"""
import argparse
import csv
import datetime as dt
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
DADOS = RAIZ / 'dados'

INDICADORES = ['indNFe', 'indComunica', 'indTransp', 'indDevol', 'indRetor',
               'indAnula', 'indRemes', 'indComb', 'indExcIBSCBS']
COLUNAS_CFOP = ['codigo', 'codigo_sem_ponto', 'inicio_vigencia', 'fim_vigencia',
                *INDICADORES, 'titulo', 'descricao']

PRIMEIRO_DIGITO = {
    '1': ('entrada', 'interna'), '2': ('entrada', 'interestadual'),
    '3': ('entrada', 'exterior'), '5': ('saida', 'interna'),
    '6': ('saida', 'interestadual'), '7': ('saida', 'exterior'),
}
ID_DEST = {'interna': '1', 'interestadual': '2', 'exterior': '3'}
IND_IE_DEST = {'contribuinte': '1', 'isento': '2', 'nao_contribuinte': '9'}

NFCE_CFOP = {'5.101', '5.102', '5.103', '5.104', '5.115', '5.405', '5.656', '5.667', '5.933'}
NFCE_CFOP_TRIBUTADO = {'5.101', '5.102', '5.103', '5.104', '5.115'}
NFCE_CFOP_ST = {'5.405', '5.656', '5.667'}
NFCE_CST = {'00', '20', '40', '41', '60'}
NFCE_CSOSN = {'102', '103', '300', '400', '500'}
NAO_CONTRIB_CST = {'00', '20', '40', '41', '60'}
NAO_CONTRIB_CSOSN = {'102', '103', '300', '400', '500'}
CST_ST = {'10', '30', '60', '70'}
CSOSN_ST = {'201', '202', '203', '500'}
CST_FORA_DO_MOC = {'02', '15', '53', '61'}
CONSERTO = {'1.915', '1.916', '2.915', '2.916', '5.915', '5.916', '6.915', '6.916'}
DEMONSTRACAO_INTERNA = {'1.912', '1.913', '5.912', '5.913'}

NIVEIS = ['ERRO', 'ALERTA', 'ESCALAR', 'INFO']


# ---------------------------------------------------------------- utilidades

def sem_acento(texto):
    texto = unicodedata.normalize('NFKD', str(texto or ''))
    return ''.join(c for c in texto if not unicodedata.combining(c)).lower()


def normalizar_codigo(valor):
    """Aceita 5102, 5.102, 5,102, 5.1 (planilha numérica) e devolve '5.102'."""
    texto = str(valor or '').strip().replace(' ', '')
    if re.fullmatch(r'\d{4}(\.0+)?', texto):
        texto = texto.split('.')[0]
        return texto[0] + '.' + texto[1:]
    m = re.fullmatch(r'(\d)[.,](\d{1,3})', texto)
    if m:
        return m.group(1) + '.' + m.group(2).ljust(3, '0')
    raise ValueError('CFOP inválido: %r (use 4 dígitos, por exemplo 5102 ou 5.102)' % valor)


def normalizar_cst(valor):
    texto = re.sub(r'\D', '', str(valor or ''))
    if not texto:
        return ''
    if len(texto) == 3 and texto[0] in '012345678':
        # Formato "origem + CST" (ex.: 060). A origem fica de fora aqui.
        texto = texto[1:]
    return texto.zfill(2)


def sha256_arquivo(caminho):
    return hashlib.sha256(Path(caminho).read_bytes()).hexdigest()


def ler_csv(caminho):
    with open(caminho, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


# ---------------------------------------------------------------- dados

_CACHE = {}


def carregar_cfop(caminho=None):
    caminho = Path(caminho or DADOS / 'cfop.csv')
    chave = ('cfop', str(caminho))
    if chave not in _CACHE:
        tabela = {}
        for linha in ler_csv(caminho):
            tabela[linha['codigo']] = linha
        _CACHE[chave] = tabela
    return _CACHE[chave]


def carregar_codigos(nome):
    chave = ('codigos', nome)
    if chave not in _CACHE:
        _CACHE[chave] = {l['codigo']: l for l in ler_csv(DADOS / nome)}
    return _CACHE[chave]


def carregar_regras():
    if 'regras' not in _CACHE:
        dados = json.loads((DADOS / 'regras-sefaz.json').read_text(encoding='utf-8'))
        _CACHE['regras'] = {r['id']: r for r in dados['regras']}
    return _CACHE['regras']


def carregar_versao():
    return json.loads((DADOS / 'versao.json').read_text(encoding='utf-8'))


def carregar_matriz():
    return ler_csv(DADOS / 'matriz-operacoes.csv')


def linha_cfop(codigo, tabela=None):
    tabela = tabela if tabela is not None else carregar_cfop()
    return tabela.get(normalizar_codigo(codigo))


def resumo_versao():
    v = carregar_versao()['cfop']
    return '%s, publicada em %s, capturada em %s (%s códigos)' % (
        v['documento'], v['publicada_em'], v['capturada_em'], v['total_codigos'])


# ---------------------------------------------------------------- consulta

def consultar_codigo(codigo):
    cod = normalizar_codigo(codigo)
    linha = carregar_cfop().get(cod)
    if not linha:
        return {'codigo': cod, 'existe': False,
                'mensagem': 'CFOP %s não existe na tabela oficial (%s).' % (cod, resumo_versao())}
    sentido, destino = PRIMEIRO_DIGITO[cod[0]]
    marcas = []
    if linha['indNFe'] == '0':
        marcas.append('NÃO pode ser usado em NF-e/NFC-e (indNFe=0)')
    if linha['indDevol'] == '1':
        marcas.append('é CFOP de devolução (indDevol=1): exige finalidade 4 (devolução) ou 2 (complementar)')
    if linha['indRetor'] == '1':
        marcas.append('é CFOP de retorno (indRetor=1)')
    if linha['indRemes'] == '1':
        marcas.append('é CFOP de remessa (indRemes=1)')
    if linha['indAnula'] == '1':
        marcas.append('é CFOP de anulação de valor (indAnula=1)')
    if linha['indComb'] != '0':
        marcas.append('aparece na lista de combustíveis/lubrificantes (indComb=%s)' % linha['indComb'])
    if linha['indExcIBSCBS'] == '1':
        marcas.append('permitido na NF-e de contribuinte exclusivo do IBS/CBS (indExcIBSCBS=1)')
    if cod in NFCE_CFOP:
        marcas.append('aceito na NFC-e (cupom)')
    return {'codigo': cod, 'existe': True, 'sentido': sentido, 'destino': destino,
            'titulo': linha['titulo'], 'descricao': linha['descricao'],
            'inicio_vigencia': linha['inicio_vigencia'], 'fim_vigencia': linha['fim_vigencia'],
            'indicadores': {k: linha[k] for k in INDICADORES}, 'marcas': marcas,
            'versao': resumo_versao()}


def buscar(termo, sentido=None, destino=None, limite=15):
    palavras = [p for p in re.split(r'\s+', sem_acento(termo)) if p]
    if not palavras:
        raise ValueError('Informe um termo de busca.')
    resultados = []
    for cod, linha in carregar_cfop().items():
        s, d = PRIMEIRO_DIGITO[cod[0]]
        if sentido and s != sentido:
            continue
        if destino and d != destino:
            continue
        titulo = sem_acento(linha['titulo'])
        texto = titulo + ' ' + sem_acento(linha['descricao'])
        if all(p in texto for p in palavras):
            pontos = sum(2 for p in palavras if p in titulo) + (1 if linha['indNFe'] == '1' else 0)
            resultados.append((-pontos, cod, linha['titulo']))
    resultados.sort()
    return [{'codigo': c, 'titulo': t} for _, c, t in resultados[:limite]]


def buscar_operacao(termo):
    palavras = [p for p in re.split(r'\s+', sem_acento(termo)) if len(p) > 2]
    tabela = carregar_cfop()
    saida = []
    for linha in carregar_matriz():
        texto = sem_acento(linha['operacao'] + ' ' + linha['palavras_chave'])
        pontos = sum(1 for p in palavras if p in texto)
        if pontos:
            item = dict(linha)
            item['titulos_oficiais'] = {}
            for col in ('cfop_interna', 'cfop_interestadual', 'cfop_exterior'):
                for cod in re.findall(r'\d\.\d{3}', linha[col]):
                    item['titulos_oficiais'][cod] = tabela[cod]['titulo'] if cod in tabela else 'NÃO EXISTE NA TABELA'
            saida.append((-pontos, int(linha['id']), item))
    saida.sort(key=lambda x: (x[0], x[1]))
    return [i for _, _, i in saida[:5]]


# ---------------------------------------------------------------- conferência

def _achado(achados, nivel, regra, mensagem):
    regras = carregar_regras()
    r = regras.get(regra)
    achados.append({
        'nivel': nivel, 'regra': regra,
        'rejeicao': r['rejeicao'] if r else '',
        'aplicacao': r['aplicacao'] if r else '',
        'mensagem': mensagem,
    })


def conferir(cfop, modelo='55', tipo=None, destino=None, regime=None, cst=None, csosn=None,
             finalidade='1', destinatario=None, data=None, exclusivo_ibscbs=False,
             uf_emitente=None, uf_destino=None, presencial=False):
    """Confere a combinação. Devolve dict com 'achados' e 'resultado'.

    Níveis: ERRO (a SEFAZ rejeita ou o código contradiz a própria operação),
    ALERTA (pode ser rejeitada conforme a UF ou depende de exceção),
    ESCALAR (o escritório precisa olhar), INFO (lembrete).
    """
    achados = []
    modelo = str(modelo or '55')
    finalidade = str(finalidade or '1')
    try:
        cod = normalizar_codigo(cfop)
    except ValueError as erro:
        _achado(achados, 'ERRO', 'I08-04', str(erro))
        return _fechar(cfop, achados)
    linha = carregar_cfop().get(cod)
    if not linha:
        _achado(achados, 'ERRO', 'I08-04',
                'CFOP %s não existe na tabela oficial. A SEFAZ rejeita (770).' % cod)
        return _fechar(cod, achados)
    if linha['indNFe'] == '0':
        _achado(achados, 'ERRO', 'I08-04',
                'CFOP %s existe, mas a tabela marca indNFe=0: não pode ser usado em NF-e/NFC-e '
                '(é de serviço de comunicação/transporte). A SEFAZ rejeita (770).' % cod)

    # vigência
    hoje = data or dt.date.today()
    if isinstance(hoje, str):
        hoje = dt.date.fromisoformat(hoje)
    if linha['inicio_vigencia'] and hoje < dt.date.fromisoformat(linha['inicio_vigencia']):
        _achado(achados, 'ERRO', 'IT2023002-VIGENCIA',
                'CFOP %s só vale a partir de %s.' % (cod, linha['inicio_vigencia']))
    if linha['fim_vigencia'] and hoje > dt.date.fromisoformat(linha['fim_vigencia']):
        _achado(achados, 'ERRO', 'IT2023002-VIGENCIA',
                'CFOP %s perdeu a vigência em %s.' % (cod, linha['fim_vigencia']))

    sentido_cfop, destino_cfop = PRIMEIRO_DIGITO[cod[0]]

    # destino a partir das UFs, quando informadas
    if uf_emitente and uf_destino:
        ue, ud = uf_emitente.strip().upper(), uf_destino.strip().upper()
        if ud == 'EX':
            destino_uf = 'exterior'
        elif ue == ud:
            destino_uf = 'interna'
        else:
            destino_uf = 'interestadual'
            if presencial and destinatario == 'nao_contribuinte':
                destino_uf = 'interna'
                _achado(achados, 'INFO', 'I08-70',
                        'Venda presencial a consumidor de outro estado que leva a mercadoria na hora '
                        'é operação interna (CFOP 5.xxx). Conferir se não houve entrega ou frete.')
        if destino and destino != destino_uf:
            _achado(achados, 'ALERTA', 'AC-DADOS',
                    'O destino informado (%s) não bate com as UFs (%s -> %s).' % (destino, ue, ud))
        destino = destino or destino_uf
        if ue == ud and destino_cfop == 'interestadual':
            _achado(achados, 'ERRO', 'I08-90',
                    'CFOP %s é de operação com outro estado, mas emitente e destinatário estão na mesma UF (%s). '
                    'Use o CFOP 5.xxx equivalente.' % (cod, ue))

    if modelo == '65':
        tipo = tipo or 'saida'
        destino = destino or 'interna'
        destinatario = destinatario or 'nao_contribuinte'

    # sentido (entrada x saída)
    if tipo and tipo != sentido_cfop:
        regra = 'I08-10' if tipo == 'saida' else 'I08-20'
        _achado(achados, 'ERRO', regra,
                'CFOP %s é de %s, mas a nota é de %s. O primeiro dígito do CFOP define o sentido '
                '(1, 2, 3 = entrada; 5, 6, 7 = saída).' % (cod, sentido_cfop, tipo))

    # destino (dentro do estado, outro estado, exterior)
    if destino and destino != destino_cfop:
        regra = {'exterior': 'I08-30', 'interestadual': 'I08-40', 'interna': 'I08-50'}[destino_cfop]
        _achado(achados, 'ERRO', regra,
                'CFOP %s é de operação %s, mas a nota foi informada como %s (idDest=%s). '
                'A SEFAZ rejeita.' % (cod, destino_cfop, destino, ID_DEST[destino]))
    if destino_cfop == 'exterior' or destino == 'exterior':
        destinatario = destinatario or 'nao_contribuinte'

    # finalidade x devolução
    if finalidade in ('5', '6'):
        _achado(achados, 'ESCALAR', 'AC-FORA-DO-MOC',
                'Finalidade %s (nota de crédito/débito da reforma) não está no MOC 7.03 usado por esta '
                'skill. O escritório confirma a regra vigente no Portal da NF-e.' % finalidade)
    elif finalidade == '4' and linha['indDevol'] != '1':
        if cod in ('1.949', '2.949') and destinatario == 'nao_contribuinte':
            _achado(achados, 'INFO', 'I08-140',
                    'CFOP %s aceito na devolução de venda para não contribuinte (exceção da regra I08-140).' % cod)
        else:
            _achado(achados, 'ERRO', 'I08-140',
                    'Nota de devolução (finalidade 4) só aceita CFOP de devolução (indDevol=1). '
                    '%s não é de devolução.' % cod)
    elif linha['indDevol'] == '1' and finalidade not in ('2', '4'):
        _achado(achados, 'ERRO', 'I08-144',
                'CFOP %s é de devolução: a nota precisa ter finalidade 4 (devolução) '
                'e referenciar a nota original.' % cod)

    # NFC-e x CFOP
    if modelo == '65':
        if cod not in NFCE_CFOP:
            _achado(achados, 'ERRO', 'I08-150',
                    'NFC-e (cupom) só aceita os CFOP %s. %s não é aceito.' % (', '.join(sorted(NFCE_CFOP)), cod))
        if cod == '5.933':
            _achado(achados, 'INFO', 'I08-160',
                    'CFOP 5.933 na NFC-e exige o grupo de ISSQN no item (serviço).')

    # regime x CST/CSOSN
    cst_bruto = re.sub(r'\D', '', str(cst or ''))
    cst_n = normalizar_cst(cst) if cst not in (None, '') else ''
    csosn_n = re.sub(r'\D', '', str(csosn or ''))
    if len(cst_bruto) == 3 and cst_bruto in carregar_codigos('csosn.csv'):
        _achado(achados, 'ERRO', 'AC-DADOS',
                '%s parece CSOSN (3 dígitos), não CST. Informe em --csosn.' % cst_bruto)
        cst_n = ''
    if cst_n and csosn_n:
        _achado(achados, 'ERRO', 'AC-DADOS', 'Informe CST ou CSOSN, não os dois: o item usa um ou outro.')
    if regime == 'simples' and cst_n:
        _achado(achados, 'ERRO', 'N12-20',
                'Empresa do Simples Nacional (CRT=1) usa CSOSN, não CST. Rejeição 590 onde a UF aplica.')
    if regime == 'normal' and csosn_n:
        _achado(achados, 'ERRO', 'N12a-10',
                'CSOSN é só para empresa do Simples Nacional (CRT=1). Regime normal ou Simples com '
                'excesso de sublimite usa CST. Rejeição 591 onde a UF aplica.')
    if cst_n:
        if cst_n in CST_FORA_DO_MOC:
            _achado(achados, 'ESCALAR', 'AC-FORA-DO-MOC',
                    'CST %s (combustível monofásico) não está no MOC 7.03 usado aqui. Escalar.' % cst_n)
        elif cst_n not in carregar_codigos('cst-icms.csv'):
            _achado(achados, 'ERRO', 'AC-DADOS', 'CST %s não existe na tabela de CST do ICMS.' % cst_n)
    if csosn_n and csosn_n not in carregar_codigos('csosn.csv'):
        _achado(achados, 'ERRO', 'AC-DADOS', 'CSOSN %s não existe na tabela de CSOSN.' % csosn_n)

    # exportação
    if destino_cfop == 'exterior' and sentido_cfop == 'saida' and finalidade != '4':
        if cst_n and cst_n != '41':
            _achado(achados, 'ALERTA', 'N12-10',
                    'Exportação (CFOP 7.xxx) com CST %s: o padrão é CST 41. A SEFAZ pode rejeitar (527).' % cst_n)
        if csosn_n and csosn_n != '300':
            _achado(achados, 'ALERTA', 'N12-10',
                    'Exportação (CFOP 7.xxx) com CSOSN %s: o padrão é CSOSN 300. A SEFAZ pode rejeitar (527).' % csosn_n)

    # NFC-e x CST/CSOSN
    if modelo == '65' and cst_n:
        if cst_n == '90':
            _achado(achados, 'ALERTA', 'N12-30', 'CST 90 na NFC-e só é aceito a critério da UF (766).')
        elif cst_n not in NFCE_CST:
            _achado(achados, 'ERRO', 'N12-30',
                    'NFC-e só aceita CST 00, 20, 40, 41 e 60 (90 a critério da UF). CST %s é rejeitado (766).' % cst_n)
        if cst_n in ('00', '20', '40', '41', '90') and cod not in NFCE_CFOP_TRIBUTADO:
            _achado(achados, 'ERRO', 'N12-40',
                    'Na NFC-e, CST %s só combina com CFOP 5.101, 5.102, 5.103, 5.104 ou 5.115 (382).' % cst_n)
        if cst_n == '60' and cod not in NFCE_CFOP_ST:
            _achado(achados, 'ERRO', 'N12-44',
                    'Na NFC-e, CST 60 só combina com CFOP 5.405, 5.656 ou 5.667 (382).')
    if modelo == '65' and csosn_n:
        if csosn_n == '900':
            _achado(achados, 'ALERTA', 'N12a-20', 'CSOSN 900 na NFC-e só é aceito a critério da UF (383).')
            _achado(achados, 'INFO', 'N12a-34', 'CSOSN 900 na NFC-e não pode trazer dados de ICMS-ST (385).')
        elif csosn_n not in NFCE_CSOSN:
            _achado(achados, 'ERRO', 'N12a-20',
                    'NFC-e só aceita CSOSN 102, 103, 300, 400 e 500 (900 a critério da UF). '
                    'CSOSN %s é rejeitado (383).' % csosn_n)
        if csosn_n in ('103', '400'):
            _achado(achados, 'ALERTA', 'N12a-30',
                    'Algumas UFs não aceitam CSOSN %s na NFC-e (384). Conferir a UF.' % csosn_n)
        if csosn_n in ('102', '103', '300', '400', '900') and cod not in NFCE_CFOP_TRIBUTADO:
            _achado(achados, 'ERRO', 'N12a-40',
                    'Na NFC-e, CSOSN %s só combina com CFOP 5.101, 5.102, 5.103, 5.104 ou 5.115 (386).' % csosn_n)
        if csosn_n == '500' and cod not in NFCE_CFOP_ST:
            _achado(achados, 'ERRO', 'N12a-44',
                    'Na NFC-e, CSOSN 500 só combina com CFOP 5.405, 5.656 ou 5.667 (386).')

    # destinatário não contribuinte / isento (NF-e de saída)
    if modelo == '55' and sentido_cfop == 'saida' and destinatario == 'nao_contribuinte':
        if cst_n and cst_n not in NAO_CONTRIB_CST and cst_n not in CST_FORA_DO_MOC:
            excecao = False
            if cst_n == '50' and (linha['indRetor'] == '1' or linha['indRemes'] == '1'
                                  or cod in ('5.949', '6.949') or finalidade == '4'):
                excecao = True
            if cst_n == '51' and (finalidade == '4' or cod in ('5.123', '5.922', '6.123', '6.922')):
                excecao = True
            if excecao:
                _achado(achados, 'INFO', 'N12-70',
                        'CST %s para não contribuinte entra numa exceção da regra N12-70. Conferir.' % cst_n)
            elif cst_n in ('10', '30', '51'):
                _achado(achados, 'ALERTA', 'N12-70',
                        'CST %s para não contribuinte só passa em exceções (ST interna a critério da UF, '
                        'combustível, operação interna com diferimento). A SEFAZ pode rejeitar (508).' % cst_n)
            else:
                _achado(achados, 'ERRO', 'N12-70',
                        'Para não contribuinte, a NF-e aceita CST 00, 20, 40, 41 e 60. CST %s é rejeitado (508), '
                        'salvo venda de veículo novo.' % cst_n)
        if csosn_n and csosn_n not in NAO_CONTRIB_CSOSN:
            if cod in ('5.915', '5.916', '6.915', '6.916', '5.912', '5.913'):
                _achado(achados, 'INFO', 'N12a-70',
                        'CSOSN %s para não contribuinte entra na exceção de conserto/demonstração.' % csosn_n)
            else:
                _achado(achados, 'ERRO', 'N12a-70',
                        'Para não contribuinte, a NF-e aceita CSOSN 102, 103, 300, 400 e 500. '
                        'CSOSN %s é rejeitado (600).' % csosn_n)
    if modelo == '55' and destinatario == 'isento' and cst_n in ('50', '51'):
        if cst_n == '50' and (cod in CONSERTO or cod in DEMONSTRACAO_INTERNA):
            _achado(achados, 'INFO', 'N12-80', 'CST 50 para contribuinte isento entra na exceção de conserto/demonstração.')
        elif cst_n == '51' and destino == 'interna':
            _achado(achados, 'ALERTA', 'N12-80',
                    'CST 51 para contribuinte isento em operação interna só passa a critério da UF (529).')
        else:
            _achado(achados, 'ERRO', 'N12-80',
                    'Contribuinte isento de inscrição estadual não aceita CST %s (529).' % cst_n)

    # reforma: contribuinte exclusivo do IBS/CBS
    if exclusivo_ibscbs and linha['indExcIBSCBS'] != '1':
        _achado(achados, 'ERRO', 'IT2023002-IBSCBS',
                'CFOP %s não está liberado para NF-e de contribuinte exclusivo do IBS/CBS '
                '(coluna indExcIBSCBS=0 da tabela oficial).' % cod)

    # lembretes que levam ao escritório
    if cod[2:] == '949':
        _achado(achados, 'ESCALAR', 'AC-949',
                'CFOP %s é "outra operação não especificada": último recurso. O escritório confirma '
                'se não existe CFOP específico.' % cod)
    if cst_n in CST_ST or csosn_n in CSOSN_ST or cod[2] == '4':
        _achado(achados, 'INFO', 'AC-ST',
                'Operação com substituição tributária: só vale se o produto (NCM/CEST) estiver na ST do estado. '
                'Isso depende do cadastro do produto, não do CFOP.')
    if not regime and not cst_n and not csosn_n:
        _achado(achados, 'INFO', 'AC-DADOS',
                'Sem regime e sem CST/CSOSN: conferido só o CFOP.')
    return _fechar(cod, achados, linha)


def _fechar(cod, achados, linha=None):
    if any(a['nivel'] == 'ERRO' for a in achados):
        resultado = 'REJEITARIA'
    elif any(a['nivel'] in ('ALERTA', 'ESCALAR') for a in achados):
        resultado = 'CONFERIR COM O ESCRITÓRIO'
    else:
        resultado = 'SEM IMPEDIMENTO NAS REGRAS CONFERIDAS'
    achados.sort(key=lambda a: NIVEIS.index(a['nivel']))
    return {'cfop': cod, 'titulo': linha['titulo'] if linha else '', 'resultado': resultado,
            'achados': achados, 'versao': resumo_versao()}


# ---------------------------------------------------------------- cardápio

COLUNAS_CARDAPIO = ['cliente', 'operacao', 'sentido', 'destino', 'destinatario', 'modelo', 'regime',
                    'finalidade', 'cfop', 'csosn', 'cst', 'origem', 'observacao', 'aprovado_por',
                    'aprovado_em', 'revisar_em']
COLUNAS_OPCIONAIS_CARDAPIO = {'finalidade'}


def conferir_cardapio(caminho, hoje=None):
    hoje = hoje or dt.date.today()
    linhas = ler_csv(caminho)
    faltando = [c for c in COLUNAS_CARDAPIO
                if linhas and c not in linhas[0] and c not in COLUNAS_OPCIONAIS_CARDAPIO]
    if faltando:
        raise ValueError('Cardápio sem as colunas: ' + ', '.join(faltando))
    saida = []
    for n, l in enumerate(linhas, start=2):
        r = conferir(l['cfop'], modelo=l['modelo'] or '55', tipo=l['sentido'] or None,
                     destino=l['destino'] or None, regime=l['regime'] or None, cst=l['cst'] or None,
                     csosn=l['csosn'] or None, finalidade=l.get('finalidade') or '1',
                     destinatario=l['destinatario'] or None, data=hoje)
        problemas = [a for a in r['achados'] if a['nivel'] in ('ERRO', 'ALERTA')]
        if l['origem'] and l['origem'] not in carregar_codigos('origem.csv'):
            problemas.append({'nivel': 'ERRO', 'regra': 'AC-DADOS', 'rejeicao': '', 'aplicacao': '',
                              'mensagem': 'Origem %s não existe (use 0 a 8).' % l['origem']})
        aprovado = bool(l['aprovado_por'].strip() and l['aprovado_em'].strip())
        vencido = False
        if l['revisar_em'].strip():
            try:
                vencido = dt.date.fromisoformat(l['revisar_em'].strip()) < hoje
            except ValueError:
                problemas.append({'nivel': 'ERRO', 'regra': 'AC-DADOS', 'rejeicao': '', 'aplicacao': '',
                                  'mensagem': 'revisar_em fora do formato AAAA-MM-DD.'})
        if any(p['nivel'] == 'ERRO' for p in problemas):
            estado = 'COM ERRO'
        elif not aprovado:
            estado = 'SEM APROVAÇÃO'
        elif vencido:
            estado = 'REVISÃO VENCIDA'
        elif problemas:
            estado = 'APROVADO COM ALERTA'
        else:
            estado = 'APROVADO'
        saida.append({'linha': n, 'operacao': l['operacao'], 'cfop': r['cfop'], 'titulo': r['titulo'],
                      'csosn': l['csosn'], 'cst': l['cst'], 'estado': estado, 'problemas': problemas,
                      'pode_responder_direto': estado == 'APROVADO'})
    return saida


def buscar_no_cardapio(caminho, termo):
    palavras = [p for p in re.split(r'\s+', sem_acento(termo)) if len(p) > 2]
    conferidas = {c['linha']: c for c in conferir_cardapio(caminho)}
    achou = []
    for n, l in enumerate(ler_csv(caminho), start=2):
        texto = sem_acento(l['operacao'] + ' ' + l['observacao'])
        if palavras and all(p in texto for p in palavras):
            item = dict(l)
            item['estado'] = conferidas[n]['estado']
            item['titulo_oficial'] = conferidas[n]['titulo']
            achou.append(item)
    return achou


# ---------------------------------------------------------------- saída

def _imprimir_conferencia(r):
    print('CFOP %s - %s' % (r['cfop'], r['titulo'] or '(não encontrado)'))
    print('Resultado: %s' % r['resultado'])
    for a in r['achados']:
        rej = (' [rejeição %s]' % a['rejeicao']) if a['rejeicao'] else ''
        print('- %s (%s%s): %s' % (a['nivel'], a['regra'], rej, a['mensagem']))
    print('Tabela: %s' % r['versao'])


def main(argv=None):
    p = argparse.ArgumentParser(description='Consulta e conferência de CFOP + CST/CSOSN.')
    p.add_argument('--json', action='store_true', help='saída em JSON')
    sub = p.add_subparsers(dest='comando', required=True)
    sub.add_parser('versao', help='mostra a versão das tabelas')
    c = sub.add_parser('codigo', help='mostra um CFOP da tabela oficial')
    c.add_argument('cfop')
    b = sub.add_parser('buscar', help='procura CFOP por palavra no título e na descrição')
    b.add_argument('termo')
    b.add_argument('--sentido', choices=['entrada', 'saida'])
    b.add_argument('--destino', choices=['interna', 'interestadual', 'exterior'])
    o = sub.add_parser('operacao', help='procura a operação na matriz de operações comuns')
    o.add_argument('termo')
    k = sub.add_parser('conferir', help='confere CFOP x modelo x CST/CSOSN x destino')
    k.add_argument('--cfop', required=True)
    k.add_argument('--modelo', choices=['55', '65'], default='55', help='55 = NF-e, 65 = NFC-e')
    k.add_argument('--tipo', choices=['entrada', 'saida'])
    k.add_argument('--destino', choices=['interna', 'interestadual', 'exterior'])
    k.add_argument('--regime', choices=['simples', 'normal'], help='simples = CRT 1 (e MEI); normal = CRT 2 ou 3')
    k.add_argument('--cst')
    k.add_argument('--csosn')
    k.add_argument('--finalidade', default='1', choices=['1', '2', '3', '4', '5', '6'])
    k.add_argument('--destinatario', choices=['contribuinte', 'isento', 'nao_contribuinte'])
    k.add_argument('--data', help='data de emissão AAAA-MM-DD (padrão: hoje)')
    k.add_argument('--uf-emitente')
    k.add_argument('--uf-destino', help='UF do destinatário ou EX')
    k.add_argument('--presencial', action='store_true', help='venda presencial, cliente leva na hora')
    k.add_argument('--exclusivo-ibscbs', action='store_true', help='emitente contribuinte exclusivo do IBS/CBS')
    m = sub.add_parser('cardapio', help='confere um cardápio de cliente (CSV)')
    m.add_argument('arquivo')
    m.add_argument('--buscar', help='procura uma operação no cardápio')
    a = p.parse_args(argv)

    try:
        if a.comando == 'versao':
            v = carregar_versao()
            if a.json:
                print(json.dumps(v, ensure_ascii=False, indent=2))
            else:
                print('CFOP: ' + resumo_versao())
                print('CST/CSOSN/origem e regras: %s' % v['moc']['documento'])
            return 0
        if a.comando == 'codigo':
            r = consultar_codigo(a.cfop)
            if a.json:
                print(json.dumps(r, ensure_ascii=False, indent=2))
            elif not r['existe']:
                print(r['mensagem'])
            else:
                print('%s - %s' % (r['codigo'], r['titulo']))
                print('Sentido: %s | Destino: %s | Vigência: desde %s%s' % (
                    r['sentido'], r['destino'], r['inicio_vigencia'],
                    (' até ' + r['fim_vigencia']) if r['fim_vigencia'] else ''))
                print('Nota explicativa: %s' % r['descricao'])
                for marca in r['marcas']:
                    print('- ' + marca)
                print('Tabela: %s' % r['versao'])
            return 0 if r['existe'] else 1
        if a.comando == 'buscar':
            r = buscar(a.termo, a.sentido, a.destino)
            if a.json:
                print(json.dumps(r, ensure_ascii=False, indent=2))
            else:
                for i in r:
                    print('%s - %s' % (i['codigo'], i['titulo']))
                if not r:
                    print('Nada encontrado. Tente outra palavra.')
            return 0
        if a.comando == 'operacao':
            r = buscar_operacao(a.termo)
            if a.json:
                print(json.dumps(r, ensure_ascii=False, indent=2))
            else:
                for i in r:
                    print('[%s] %s (%s)' % (i['id'], i['operacao'], i['status']))
                    print('  dentro do estado: %s | outro estado: %s | exterior: %s' % (
                        i['cfop_interna'] or '-', i['cfop_interestadual'] or '-', i['cfop_exterior'] or '-'))
                    print('  CSOSN: %s | CST: %s | escalar: %s' % (i['csosn_sugerido'], i['cst_sugerido'], i['escalar']))
                    for cod, t in i['titulos_oficiais'].items():
                        print('  %s = %s' % (cod, t))
                    if i['conferir_antes']:
                        print('  conferir: %s' % i['conferir_antes'])
                if not r:
                    print('Operação fora da matriz: escalar para o escritório.')
            return 0
        if a.comando == 'conferir':
            r = conferir(a.cfop, a.modelo, a.tipo, a.destino, a.regime, a.cst, a.csosn, a.finalidade,
                         a.destinatario, a.data, a.exclusivo_ibscbs, a.uf_emitente, a.uf_destino, a.presencial)
            if a.json:
                print(json.dumps(r, ensure_ascii=False, indent=2))
            else:
                _imprimir_conferencia(r)
            return 1 if r['resultado'] == 'REJEITARIA' else 0
        if a.comando == 'cardapio':
            if a.buscar:
                r = buscar_no_cardapio(a.arquivo, a.buscar)
                if a.json:
                    print(json.dumps(r, ensure_ascii=False, indent=2))
                else:
                    for i in r:
                        print('%s | CFOP %s (%s) | CSOSN %s | CST %s | %s' % (
                            i['operacao'], i['cfop'], i['titulo_oficial'], i['csosn'] or '-', i['cst'] or '-', i['estado']))
                    if not r:
                        print('Operação fora do cardápio deste cliente.')
                return 0
            r = conferir_cardapio(a.arquivo)
            if a.json:
                print(json.dumps(r, ensure_ascii=False, indent=2))
            else:
                for i in r:
                    print('linha %s | %s | CFOP %s | %s' % (i['linha'], i['operacao'], i['cfop'], i['estado']))
                    for pr in i['problemas']:
                        print('  - %s (%s): %s' % (pr['nivel'], pr['regra'], pr['mensagem']))
            return 1 if any(i['estado'] == 'COM ERRO' for i in r) else 0
    except (ValueError, KeyError, OSError) as erro:
        print('Erro: %s' % erro, file=sys.stderr)
        return 2
    return 2


if __name__ == '__main__':
    raise SystemExit(main())
