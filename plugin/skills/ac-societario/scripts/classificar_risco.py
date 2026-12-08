#!/usr/bin/env python3
"""Classifica o risco de CNAEs no Paraná pelos dados datados da skill.

Esfera estadual: Decreto PR 3.434/2023, Anexo Único (societario:PR-14). O anexo
só lista baixo risco; CNAE com "desde que..." vira pergunta, não baixo automático.
Esfera municipal: em Curitiba, Decreto 2.350/2025, Anexos I a VII (societario:PR-17),
com as condições do art. 7º (tipo de unidade, forma de atuação, residência).
Sem dado conferido, a resposta é LACUNA DE FONTE OFICIAL. O script nunca deduz
nível de risco por semelhança de atividade.

Uso:
  python scripts/classificar_risco.py --municipio Curitiba 8599-6/03 8599-6/04
  python scripts/classificar_risco.py --municipio Curitiba 9602-5/01 --contexto ctx.json
  python scripts/classificar_risco.py --checar-dados
Só biblioteca padrão.
"""
import argparse
import csv
import datetime as dt
import json
from pathlib import Path
import re
import sys
import unicodedata

SKILL = Path(__file__).resolve().parents[1]
TABELA_PADRAO = SKILL / 'dados' / 'cnae-risco-pr.csv'
META_PADRAO = SKILL / 'dados' / 'cnae-risco-pr.meta.json'
LACUNA = 'LACUNA DE FONTE OFICIAL'
FORA_LISTA = 'fora_da_lista_baixo_risco'
A_CONFIRMAR = 'a_confirmar'
MEDIO_OU_ALTO = 'medio_ou_alto'
ORDEM = {'baixo': 1, 'medio': 2, MEDIO_OU_ALTO: 3, 'alto': 4}
COLUNAS = ['cnae', 'cnae_detalhe', 'descricao', 'esfera', 'municipio', 'nivel', 'anexo',
           'condicao', 'fonte_id', 'estado', 'observacao']
ESTADOS = {'pendente', 'conferido'}
NIVEIS_CURITIBA_POR_ANEXO = {'I': 'baixo', 'II': 'baixo', 'III': 'baixo', 'IV': 'baixo',
                            'V': 'medio', 'VI': 'alto', 'VII': 'depende'}


def normalizar_cnae(valor):
    """Aceita 6201-5/01, 6201501 ou 62.01-5-01 e devolve 6201-5/01."""
    digitos = re.sub(r'\D', '', str(valor))
    if len(digitos) != 7:
        raise ValueError('CNAE inválido (precisa de 7 dígitos): %r' % valor)
    return '%s-%s/%s' % (digitos[:4], digitos[4], digitos[5:])


def _chave(texto):
    texto = unicodedata.normalize('NFKD', str(texto or ''))
    texto = ''.join(c for c in texto if not unicodedata.combining(c)).lower().strip()
    return re.sub(r'\s+', ' ', texto)


def chave_municipio(nome):
    """'São José dos Pinhais/PR' -> 'sao jose dos pinhais'."""
    return re.sub(r'\s*[/-]\s*pr$', '', _chave(nome))


def carregar(tabela=TABELA_PADRAO, meta=META_PADRAO):
    with open(tabela, newline='', encoding='utf-8') as f:
        leitor = csv.DictReader(f)
        colunas = leitor.fieldnames or []
        linhas = list(leitor)
    with open(meta, encoding='utf-8') as f:
        dados_meta = json.load(f)
    return {'colunas': colunas, 'linhas': linhas, 'meta': dados_meta}


def _esferas(meta):
    saida = [('estadual', None, meta['esferas']['estadual'])]
    for chave, conf in sorted(meta['esferas'].get('municipal', {}).items()):
        saida.append(('municipal', chave, conf))
    return saida


def validar_dados(dados):
    """Confere o esquema da tabela e da meta. Devolve a lista de erros."""
    erros = []
    if dados['colunas'] != COLUNAS:
        return ['colunas diferentes do esquema: %s' % dados['colunas']]
    meta = dados['meta']
    validos = set(meta.get('niveis_validos', []))
    if validos != {'baixo', 'medio', 'alto', 'depende'}:
        erros.append('niveis_validos deve ser baixo, medio, alto e depende')
    municipais = meta['esferas'].get('municipal', {})
    for rotulo, chave, conf in _esferas(meta):
        if conf.get('estado') not in ESTADOS:
            erros.append('%s %s: estado inválido' % (rotulo, chave or ''))
        if conf.get('estado') == 'conferido':
            for campo in ('verificado_em', 'arquivo_base', 'vigencia_inicio'):
                if not conf.get(campo):
                    erros.append('%s %s: conferido sem %s' % (rotulo, chave or '', campo))
    vistos = set()
    for n, linha in enumerate(dados['linhas'], start=2):
        onde = 'linha %d' % n
        try:
            if normalizar_cnae(linha['cnae']) != linha['cnae']:
                erros.append('%s: CNAE fora do formato 0000-0/00' % onde)
        except ValueError as erro:
            erros.append('%s: %s' % (onde, erro))
        chave_linha = (linha['esfera'], chave_municipio(linha['municipio']), linha['cnae'], linha['cnae_detalhe'])
        if chave_linha in vistos:
            erros.append('%s: linha repetida %s' % (onde, chave_linha))
        vistos.add(chave_linha)
        if linha['estado'] not in ESTADOS:
            erros.append('%s: estado inválido %r' % (onde, linha['estado']))
        if linha['estado'] == 'pendente' and linha['nivel']:
            erros.append('%s: nível preenchido com estado pendente' % onde)
        if linha['estado'] == 'conferido' and linha['nivel'] not in validos:
            erros.append('%s: nível inválido %r' % (onde, linha['nivel']))
        if linha['esfera'] == 'estadual':
            conf = meta['esferas']['estadual']
            if linha['municipio'] or linha['cnae_detalhe']:
                erros.append('%s: linha estadual com município ou desdobramento' % onde)
            if linha['nivel'] not in ('', 'baixo'):
                erros.append('%s: a lista estadual só traz baixo risco' % onde)
        elif linha['esfera'] == 'municipal':
            conf = municipais.get(chave_municipio(linha['municipio']))
            if conf is None:
                erros.append('%s: município sem tabela declarada na meta' % onde)
                continue
            if linha['estado'] == 'conferido' and NIVEIS_CURITIBA_POR_ANEXO.get(linha['anexo']) != linha['nivel']:
                erros.append('%s: nível %s não bate com o Anexo %s' % (onde, linha['nivel'], linha['anexo']))
        else:
            erros.append('%s: esfera inválida %r' % (onde, linha['esfera']))
            continue
        if linha['fonte_id'] != conf['fonte_id']:
            erros.append('%s: fonte_id diferente da meta (%s)' % (onde, conf['fonte_id']))
        if linha['estado'] == 'conferido' and conf.get('estado') != 'conferido':
            erros.append('%s: linha conferida numa tabela ainda pendente' % onde)
    return erros


def _somar_meses(data, meses):
    ano, mes = divmod(data.month - 1 + meses, 12)
    ano, mes = data.year + ano, mes + 1
    dias = [31, 29 if ano % 4 == 0 and (ano % 100 or ano % 400 == 0) else 28,
            31, 30, 31, 30, 31, 31, 30, 31, 30, 31][mes - 1]
    return dt.date(ano, mes, min(data.day, dias))


def _reverificar_em(conf):
    if conf.get('reverificar_em'):
        return conf['reverificar_em']
    if conf.get('estado') != 'conferido' or not conf.get('verificado_em') or not conf.get('reverificar_a_cada_meses'):
        return None
    base = dt.date.fromisoformat(str(conf['verificado_em'])[:10])
    return _somar_meses(base, int(conf['reverificar_a_cada_meses'])).isoformat()

# ------------------------------------------------------------ esfera estadual


def _estadual(linhas, conf, cnae, respostas):
    if conf.get('estado') != 'conferido':
        return {'nivel': LACUNA, 'motivo': 'tabela estadual ainda pendente (%s)' % conf['fonte_id']}
    achadas = [l for l in linhas if l['esfera'] == 'estadual' and l['cnae'] == cnae]
    if any(l['estado'] != 'conferido' for l in achadas):
        return {'nivel': LACUNA, 'motivo': 'linha do CNAE ainda pendente (%s)' % conf['fonte_id']}
    if not achadas:
        if conf.get('completa'):
            return {'nivel': FORA_LISTA, 'motivo': conf.get('sem_linha_significa', '')}
        return {'nivel': LACUNA, 'motivo': 'CNAE não encontrado e tabela incompleta (%s)' % conf['fonte_id']}
    linha = achadas[0]
    if not linha['condicao']:
        return {'nivel': 'baixo', 'motivo': 'Anexo Único, sem condicionante', 'anexo': linha['anexo']}
    resposta = respostas.get(cnae)
    if resposta is True:
        return {'nivel': 'baixo', 'motivo': 'Anexo Único; condição declarada atendida: ' + linha['condicao'],
                'anexo': linha['anexo'], 'condicao': linha['condicao']}
    if resposta is False:
        return {'nivel': FORA_LISTA, 'motivo': 'condição do Anexo Único não atendida: ' + linha['condicao'],
                'condicao': linha['condicao']}
    return {'nivel': A_CONFIRMAR, 'motivo': 'Anexo Único com condição', 'condicao': linha['condicao'],
            'pergunta': {'para': 'cliente', 'cnae': cnae, 'esfera': 'estadual',
                         'texto': 'Sobre a atividade %s (%s): %s Isso vale para a empresa?' % (
                             cnae, linha['descricao'], linha['condicao'])}}

# ------------------------------------------------------------ Curitiba


def _contem(valores, permitidos):
    permitidos = {_chave(p) for p in permitidos}
    return all(_chave(v) in permitidos for v in valores)


def _anexo_curitiba(linha, conf, ctx):
    """Aplica a condição do anexo (art. 7º, 11, 14 e 17) ao contexto da ficha."""
    anexo = linha['anexo']
    unidades = [u for u in ctx.get('tipos_unidade') or [] if u]
    formas = [f for f in ctx.get('formas_atuacao') or [] if f]
    base = {'anexo': anexo, 'cnae_detalhe': linha['cnae_detalhe'], 'descricao': linha['descricao'],
            'artigo': linha['condicao']}
    if anexo == 'V':
        return dict(base, nivel='medio', motivo='Anexo V (art. 11)')
    if anexo == 'VI':
        return dict(base, nivel='alto', motivo='Anexo VI (art. 14)')
    if anexo == 'VII':
        return dict(base, nivel=MEDIO_OU_ALTO, motivo='Anexo VII: médio ou alto conforme as declarações no licenciamento (art. 17)')
    perguntas = []
    if anexo in ('I', 'II', 'III'):
        formas_ok = conf['formas_anexos_i_ii'] if anexo in ('I', 'II') else conf['formas_anexo_iii']
        if not unidades:
            perguntas.append({'para': 'contadora', 'texto': 'Definir o tipo de unidade e a forma de atuação (o risco em Curitiba depende disso, Decreto 2.350/2025, art. 7º)'})
            atende = None
        else:
            auxiliar = _contem(unidades, conf['unidades_auxiliares_baixo'])
            produtiva = _contem(unidades, ['Unidade Produtiva']) and formas and _contem(formas, formas_ok)
            if _contem(unidades, ['Unidade Produtiva']) and not formas:
                perguntas.append({'para': 'contadora', 'texto': 'Definir a forma de atuação da unidade produtiva (Decreto 2.350/2025, art. 7º)'})
                atende = None
            else:
                atende = bool(auxiliar or produtiva)
        artigo = 'art. 7º, I' if anexo in ('I', 'II') else 'art. 7º, II'
    else:  # Anexo IV
        itens = [
            ('residencial', True, 'O imóvel tem taxação residencial no IPTU e é a residência de quem empreende?'),
            ('reside_no_local', True, 'Quem empreende mora no endereço da empresa?'),
            ('atendimento_publico', False, 'Vai ter atendimento ao público no endereço?'),
            ('estoque', False, 'Vai ter estoque ou armazenamento de material no endereço?'),
            ('carga_descarga', False, 'Vai ter carga e descarga de material no endereço?'),
            ('atividade_no_endereco', False, 'A atividade vai ser exercida no endereço, ou ele é só sede ou escritório administrativo?'),
        ]
        atende = True
        for campo, esperado, texto in itens:
            valor = ctx.get(campo)
            if valor is None:
                perguntas.append({'para': 'cliente', 'texto': texto})
                atende = None if atende is not False else False
            elif bool(valor) != esperado:
                atende = False
        if unidades and not _contem(unidades, conf['unidades_anexo_iv']):
            atende = False
        elif not unidades:
            perguntas.append({'para': 'contadora', 'texto': 'Declarar a unidade como Sede ou Escritório Administrativo, não exercida no local (Decreto 2.350/2025, art. 7º, III)'})
            atende = None if atende is not False else False
        artigo = 'art. 7º, III'
    if atende is False:
        return dict(base, nivel=MEDIO_OU_ALTO, motivo='Anexo %s fora das condições do %s: médio ou alto (art. 9º)' % (anexo, artigo))
    if atende is None:
        return dict(base, nivel=A_CONFIRMAR, motivo='Anexo %s: baixo só nas condições do %s' % (anexo, artigo),
                    perguntas=perguntas)
    incendio = ctx.get('incendio_baixo')
    if incendio is False:
        if anexo == 'II':
            return dict(base, nivel='medio', motivo='Anexo II sem baixo risco de incêndio: médio (art. 11)')
        return dict(base, nivel=MEDIO_OU_ALTO, motivo='Anexo %s sem baixo risco de incêndio (art. 6º, I): médio ou alto (art. 9º)' % anexo)
    resultado = dict(base, nivel='baixo', motivo='Anexo %s nas condições do %s' % (anexo, artigo))
    if incendio is None:
        resultado['condicoes'] = ['risco de incêndio baixo (art. 6º, I), a confirmar no resultado da viabilidade ou no Corpo de Bombeiros (societario:PR-29)']
    return resultado


def _curitiba(linhas, conf, cnae, ctx, detalhes):
    if conf.get('estado') != 'conferido':
        return {'nivel': LACUNA, 'motivo': 'tabela de %s ainda pendente (%s)' % (conf.get('municipio'), conf['fonte_id'])}
    achadas = [l for l in linhas if l['esfera'] == 'municipal' and l['cnae'] == cnae
               and chave_municipio(l['municipio']) == 'curitiba']
    if any(l['estado'] != 'conferido' for l in achadas):
        return {'nivel': LACUNA, 'motivo': 'linha do CNAE ainda pendente (%s)' % conf['fonte_id']}
    if detalhes.get(cnae):
        achadas = [l for l in achadas if l['cnae_detalhe'] == detalhes[cnae]]
        if not achadas:
            return {'nivel': LACUNA, 'motivo': 'desdobramento %s não existe nos anexos (%s)' % (detalhes[cnae], conf['fonte_id'])}
    if not achadas:
        return {'nivel': 'alto', 'confirmar': True, 'motivo': conf.get('sem_linha_significa', '')}
    unidades = [_chave(u) for u in ctx.get('tipos_unidade') or []]
    if any(u in {_chave(x) for x in conf['unidades_alto_risco']} for u in unidades):
        return {'nivel': 'alto', 'motivo': 'unidade auxiliar que torna a atividade alto risco (art. 14, parágrafo único)'}
    if len(achadas) > 1 and len({(l['nivel'], l['anexo']) for l in achadas}) > 1:
        opcoes = '; '.join('%s %s (Anexo %s, %s)' % (l['cnae_detalhe'], l['descricao'], l['anexo'], l['nivel']) for l in achadas)
        return {'nivel': A_CONFIRMAR, 'motivo': 'o CNAE tem desdobramentos em Curitiba com níveis diferentes',
                'perguntas': [{'para': 'contadora', 'texto': 'Escolher o desdobramento de Curitiba do CNAE %s: %s' % (cnae, opcoes)}]}
    return _anexo_curitiba(achadas[0], conf, ctx)

# ------------------------------------------------------------ consolidação


def _consolidar(niveis, esfera):
    if not niveis or LACUNA in niveis:
        return LACUNA
    if esfera == 'estadual':
        if FORA_LISTA in niveis:
            return FORA_LISTA
        return A_CONFIRMAR if A_CONFIRMAR in niveis else 'baixo'
    if 'alto' in niveis:
        return 'alto'
    if A_CONFIRMAR in niveis:
        return A_CONFIRMAR
    return max(niveis, key=lambda n: ORDEM[n])


def classificar(cnaes, municipio, uf='PR', dados=None, hoje=None, contexto=None, permitir_ficticia=False):
    """Classifica uma lista de CNAEs num município do Paraná.

    contexto (opcional): tipos_unidade, formas_atuacao, residencial, reside_no_local,
    atendimento_publico, estoque, carga_descarga, atividade_no_endereco, incendio_baixo,
    respostas_estadual {cnae: True/False} e cnae_curitiba {cnae: '0000-0/00-00'}.
    """
    dados = dados or carregar()
    meta = dados['meta']
    if meta.get('ficticia') and not permitir_ficticia:
        raise ValueError('tabela fictícia de teste: use só nos testes (permitir_ficticia)')
    ctx = contexto or {}
    hoje = hoje or dt.date.today().isoformat()
    codigos = [normalizar_cnae(c) for c in cnaes]
    chave = chave_municipio(municipio)
    resultado = {
        'municipio': municipio, 'uf': uf, 'gerado_em': hoje, 'tabela_ficticia': bool(meta.get('ficticia')),
        'cnaes': [], 'consolidado': {}, 'lacunas': [], 'condicoes': [], 'perguntas': [],
        'confirmar': [], 'efeitos': [], 'avisos': [], 'fontes': [],
    }
    if str(uf).upper() != 'PR' or not codigos:
        resultado['consolidado'] = {'estadual': LACUNA, 'municipal': LACUNA}
        resultado['lacunas'].append('%s: %s' % (LACUNA, 'UF %s fora do piloto (só Paraná)' % uf if codigos else 'nenhum CNAE informado'))
        return resultado
    estadual = meta['esferas']['estadual']
    municipal = meta['esferas'].get('municipal', {}).get(chave)
    sem_tabela = meta.get('municipios_sem_tabela', {}).get(chave)
    respostas = {normalizar_cnae(k): v for k, v in (ctx.get('respostas_estadual') or {}).items()}
    detalhes = {normalizar_cnae(k): v for k, v in (ctx.get('cnae_curitiba') or {}).items()}
    for codigo in codigos:
        item = {'cnae': codigo, 'estadual': _estadual(dados['linhas'], estadual, codigo, respostas)}
        if municipal and chave == 'curitiba':
            item['municipal'] = _curitiba(dados['linhas'], municipal, codigo, ctx, detalhes)
        else:
            motivo = sem_tabela or 'sem tabela municipal de risco para %s na skill; consultar a prefeitura' % municipio
            item['municipal'] = {'nivel': LACUNA, 'motivo': motivo}
        descricoes = [l['descricao'] for l in dados['linhas'] if l['cnae'] == codigo and l['descricao'] and not l['cnae_detalhe'].endswith(('-01', '-02'))]
        item['descricao'] = descricoes[0] if descricoes else ''
        resultado['cnaes'].append(item)
        for esfera in ('estadual', 'municipal'):
            info = item[esfera]
            if info['nivel'] == LACUNA:
                resultado['lacunas'].append('%s: %s %s (%s)' % (LACUNA, codigo, esfera, info.get('motivo', '')))
            for condicao in info.get('condicoes', []):
                resultado['condicoes'].append('%s (%s): %s' % (codigo, esfera, condicao))
            if info.get('confirmar'):
                resultado['confirmar'].append('%s (%s): %s' % (codigo, esfera, info['motivo']))
            for pergunta in ([info['pergunta']] if info.get('pergunta') else []) + info.get('perguntas', []):
                pergunta = dict(pergunta, cnae=codigo, esfera=esfera)
                if pergunta['texto'] not in {p['texto'] for p in resultado['perguntas']}:
                    resultado['perguntas'].append(pergunta)
    resultado['consolidado'] = {
        'estadual': _consolidar([i['estadual']['nivel'] for i in resultado['cnaes']], 'estadual'),
        'municipal': _consolidar([i['municipal']['nivel'] for i in resultado['cnaes']], 'municipal'),
    }
    resultado['regra_consolidacao'] = '; '.join(c.get('regra_consolidacao', '') for c in [estadual] + ([municipal] if municipal else []))
    if municipal and resultado['consolidado']['municipal'] in municipal.get('efeitos_por_nivel', {}):
        nivel = resultado['consolidado']['municipal']
        resultado['efeitos'].append('%s, risco %s: %s (%s)' % (municipal['municipio'], nivel.replace('_', ' '),
                                                               municipal['efeitos_por_nivel'][nivel], municipal['fonte_id']))
    if resultado['consolidado']['estadual'] == FORA_LISTA:
        resultado['efeitos'].append('Paraná: ' + estadual.get('sem_linha_significa', ''))
    elif resultado['consolidado']['estadual'] == 'baixo' and estadual.get('parametros_gerais'):
        resultado['condicoes'].append('estadual: ' + estadual['parametros_gerais'])
    for conf in [estadual] + ([municipal] if municipal else []):
        reverificar = _reverificar_em(conf)
        resultado['fontes'].append({
            'id': conf['fonte_id'], 'ato': conf.get('ato', ''), 'estado': conf.get('estado'),
            'vigencia': conf.get('vigencia_inicio'), 'verificado_em': conf.get('verificado_em'),
            'reverificar_em': reverificar, 'arquivo_base': conf.get('arquivo_base'),
        })
        if reverificar and reverificar <= hoje:
            resultado['avisos'].append('reverificar %s: prazo venceu em %s' % (conf['fonte_id'], reverificar))
    if meta.get('ficticia'):
        resultado['avisos'].insert(0, 'TABELA FICTÍCIA DE TESTE: nenhum nível aqui vale para cliente')
    return resultado


def texto(resultado):
    linhas = ['Risco por CNAE em %s/%s' % (resultado['municipio'], resultado['uf'])]
    linhas += ['AVISO: ' + a for a in resultado['avisos']]
    for item in resultado['cnaes']:
        linhas.append('- %s %s: estadual %s; municipal %s (%s)' % (
            item['cnae'], item['descricao'], item['estadual']['nivel'], item['municipal']['nivel'],
            item['municipal'].get('motivo', '')))
    linhas.append('Consolidado: estadual %(estadual)s; municipal %(municipal)s' % resultado['consolidado'])
    for grupo in ('condicoes', 'confirmar', 'efeitos', 'lacunas'):
        linhas += ['%s: %s' % (grupo, v) for v in resultado[grupo]]
    linhas += ['pergunta (%s): %s' % (p['para'], p['texto']) for p in resultado['perguntas']]
    return '\n'.join(linhas)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    parser.add_argument('cnaes', nargs='*')
    parser.add_argument('--municipio', default='')
    parser.add_argument('--uf', default='PR')
    parser.add_argument('--contexto', help='JSON com tipos_unidade, formas_atuacao, respostas etc.')
    parser.add_argument('--tabela', default=str(TABELA_PADRAO))
    parser.add_argument('--meta', default=str(META_PADRAO))
    parser.add_argument('--hoje')
    parser.add_argument('--texto', action='store_true', help='resumo em texto em vez de JSON')
    parser.add_argument('--checar-dados', action='store_true', help='só confere o esquema dos dados')
    args = parser.parse_args(argv)
    dados = carregar(args.tabela, args.meta)
    if args.checar_dados:
        erros = validar_dados(dados)
        print(json.dumps({'ok': not erros, 'linhas': len(dados['linhas']), 'erros': erros[:50]}, ensure_ascii=False, indent=2))
        return 0 if not erros else 1
    if not args.municipio:
        parser.error('informe --municipio')
    contexto = json.loads(Path(args.contexto).read_text(encoding='utf-8')) if args.contexto else None
    resultado = classificar(args.cnaes, args.municipio, args.uf, dados, args.hoje, contexto)
    print(texto(resultado) if args.texto else json.dumps(resultado, ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main())
