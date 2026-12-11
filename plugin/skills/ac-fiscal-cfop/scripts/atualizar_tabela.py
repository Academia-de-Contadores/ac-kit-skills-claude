#!/usr/bin/env python3
"""Atualiza dados/cfop.csv a partir da tabela oficial do Portal da NF-e.

Aceita o .xlsx publicado pelo Portal (Documentos > Diversos > "Tabela de CFOP")
ou um .csv exportado dele, com o cabeçalho oficial. Só usa biblioteca padrão.

Sem --gravar, só mostra o que mudaria (códigos novos, removidos e alterados).
Com --gravar, reescreve dados/cfop.csv e o bloco "cfop" de dados/versao.json.
Depois disso, a responsável técnica revisa o diff e roda os testes.

  python3 scripts/atualizar_tabela.py ~/Downloads/Tabela_CFOP.xlsx
  python3 scripts/atualizar_tabela.py ~/Downloads/Tabela_CFOP.xlsx --gravar \
      --documento "Informe Técnico 2023.002 v2.11" --publicada 2026-12-15 \
      --url "https://www.nfe.fazenda.gov.br/portal/exibirArquivo.aspx?conteudo=..."
"""
import argparse
import csv
import datetime as dt
import io
import json
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cfop as base  # noqa: E402

NS = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
      'pr': 'http://schemas.openxmlformats.org/package/2006/relationships'}

CABECALHO = {
    'cfop': 'codigo',
    'inicio de vigencia': 'inicio_vigencia',
    'fim de vigencia': 'fim_vigencia',
    'titulo do cfop': 'titulo',
    'titulo': 'titulo',
    'descricao (nota explicativa)': 'descricao',
    'descricao': 'descricao',
}
for _ind in base.INDICADORES:
    CABECALHO[_ind.lower()] = _ind


def _chave_cabecalho(texto):
    t = re.sub(r'\s+', ' ', base.sem_acento(texto).strip())
    return CABECALHO.get(t)


def _coluna(ref):
    letras = re.match(r'[A-Z]+', ref).group(0)
    n = 0
    for ch in letras:
        n = n * 26 + (ord(ch) - 64)
    return n - 1


def ler_xlsx(caminho):
    """Lê a primeira planilha de um .xlsx e devolve lista de listas (texto)."""
    with zipfile.ZipFile(caminho) as z:
        nomes = set(z.namelist())
        compartilhadas = []
        if 'xl/sharedStrings.xml' in nomes:
            raiz = ET.fromstring(z.read('xl/sharedStrings.xml'))
            for si in raiz.findall('m:si', NS):
                compartilhadas.append(''.join(t.text or '' for t in si.iter('{%s}t' % NS['m'])))
        livro = ET.fromstring(z.read('xl/workbook.xml'))
        primeira = livro.find('m:sheets/m:sheet', NS)
        rid = primeira.get('{%s}id' % NS['r'])
        rels = ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))
        alvo = next(r.get('Target') for r in rels.findall('pr:Relationship', NS) if r.get('Id') == rid)
        alvo = alvo.lstrip('/')
        if not alvo.startswith('xl/'):
            alvo = 'xl/' + alvo
        folha = ET.fromstring(z.read(alvo))
    linhas = []
    for row in folha.iter('{%s}row' % NS['m']):
        valores = {}
        for c in row.findall('m:c', NS):
            tipo = c.get('t')
            if tipo == 'inlineStr':
                valor = ''.join(t.text or '' for t in c.iter('{%s}t' % NS['m']))
            else:
                v = c.find('m:v', NS)
                valor = v.text if v is not None and v.text is not None else ''
                if tipo == 's' and valor != '':
                    valor = compartilhadas[int(valor)]
            valores[_coluna(c.get('r'))] = valor
        if valores:
            linhas.append([valores.get(i, '') for i in range(max(valores) + 1)])
    return linhas


def ler_csv_bruto(caminho):
    texto = Path(caminho).read_bytes()
    for codificacao in ('utf-8-sig', 'cp1252'):
        try:
            conteudo = texto.decode(codificacao)
            break
        except UnicodeDecodeError:
            continue
    amostra = conteudo[:2000]
    separador = ';' if amostra.count(';') > amostra.count(',') else ','
    return list(csv.reader(io.StringIO(conteudo), delimiter=separador))


def _data(valor):
    texto = str(valor or '').strip()
    if not texto:
        return ''
    if re.fullmatch(r'\d+(\.0+)?', texto):  # número de série do Excel
        return (dt.date(1899, 12, 30) + dt.timedelta(days=int(float(texto)))).isoformat()
    m = re.fullmatch(r'(\d{2})/(\d{2})/(\d{4})', texto)
    if m:
        return '%s-%s-%s' % (m.group(3), m.group(2), m.group(1))
    m = re.match(r'(\d{4}-\d{2}-\d{2})', texto)
    if m:
        return m.group(1)
    raise ValueError('Data em formato desconhecido: %r' % valor)


def normalizar_linhas(linhas):
    """Encontra o cabeçalho oficial e devolve registros no formato de dados/cfop.csv."""
    inicio = None
    for i, linha in enumerate(linhas[:30]):
        if any(_chave_cabecalho(c) == 'codigo' for c in linha) and any(_chave_cabecalho(c) == 'titulo' for c in linha):
            inicio = i
            break
    if inicio is None:
        raise ValueError('Não achei o cabeçalho oficial (coluna CFOP e Título do CFOP).')
    mapa = {}
    for j, c in enumerate(linhas[inicio]):
        chave = _chave_cabecalho(c)
        if chave and chave not in mapa:
            mapa[chave] = j
    faltando = [c for c in base.COLUNAS_CFOP if c != 'codigo_sem_ponto' and c not in mapa]
    if faltando:
        raise ValueError('Colunas ausentes na tabela: ' + ', '.join(faltando))
    registros, vistos = [], set()
    for linha in linhas[inicio + 1:]:
        bruto = linha[mapa['codigo']] if mapa['codigo'] < len(linha) else ''
        if not str(bruto).strip():
            continue
        codigo = base.normalizar_codigo(bruto)
        if codigo[0] not in base.PRIMEIRO_DIGITO:
            raise ValueError('CFOP com primeiro dígito inválido: %s' % codigo)
        if codigo in vistos:
            raise ValueError('CFOP repetido na tabela: %s' % codigo)
        vistos.add(codigo)

        def campo(nome):
            j = mapa[nome]
            return str(linha[j]).strip() if j < len(linha) else ''

        reg = {'codigo': codigo, 'codigo_sem_ponto': codigo.replace('.', ''),
               'inicio_vigencia': _data(campo('inicio_vigencia')),
               'fim_vigencia': _data(campo('fim_vigencia'))}
        for ind in base.INDICADORES:
            valor = campo(ind) or '0'
            valor = valor.split('.')[0]
            if valor not in ('0', '1', '2'):
                raise ValueError('%s com valor inesperado %r no CFOP %s' % (ind, valor, codigo))
            reg[ind] = valor
        reg['titulo'] = re.sub(r'\s+', ' ', campo('titulo'))
        reg['descricao'] = re.sub(r'\s+', ' ', campo('descricao'))
        if not reg['titulo']:
            raise ValueError('CFOP %s sem título' % codigo)
        registros.append(reg)
    registros.sort(key=lambda r: r['codigo_sem_ponto'])
    return registros


def ler_tabela_oficial(caminho):
    caminho = Path(caminho)
    if caminho.suffix.lower() == '.xlsx':
        return normalizar_linhas(ler_xlsx(caminho))
    if caminho.suffix.lower() == '.csv':
        return normalizar_linhas(ler_csv_bruto(caminho))
    raise ValueError('Use o .xlsx do Portal da NF-e ou um .csv exportado dele.')


def comparar(atual, nova):
    a = {r['codigo']: r for r in atual}
    n = {r['codigo']: r for r in nova}
    novos = sorted(set(n) - set(a))
    removidos = sorted(set(a) - set(n))
    alterados = []
    for cod in sorted(set(a) & set(n)):
        campos = [c for c in base.COLUNAS_CFOP if a[cod].get(c, '') != n[cod].get(c, '')]
        if campos:
            alterados.append({'codigo': cod, 'campos': {c: [a[cod].get(c, ''), n[cod].get(c, '')] for c in campos}})
    return {'novos': novos, 'removidos': removidos, 'alterados': alterados}


def gravar(registros, destino):
    with open(destino, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=base.COLUNAS_CFOP, lineterminator='\n')
        w.writeheader()
        w.writerows(registros)


def main(argv=None):
    p = argparse.ArgumentParser(description='Atualiza dados/cfop.csv a partir da tabela oficial.')
    p.add_argument('arquivo')
    p.add_argument('--gravar', action='store_true')
    p.add_argument('--documento', help='ex.: Informe Técnico 2023.002 v2.11')
    p.add_argument('--publicada', help='data de publicação AAAA-MM-DD')
    p.add_argument('--url', help='endereço do arquivo no Portal da NF-e')
    p.add_argument('--dados', default=str(base.DADOS), help=argparse.SUPPRESS)
    a = p.parse_args(argv)
    dados = Path(a.dados)
    try:
        nova = ler_tabela_oficial(a.arquivo)
    except (ValueError, KeyError, OSError, zipfile.BadZipFile, ET.ParseError) as erro:
        print('Erro: %s' % erro, file=sys.stderr)
        return 2
    atual = base.ler_csv(dados / 'cfop.csv') if (dados / 'cfop.csv').exists() else []
    diff = comparar(atual, nova)
    print('Tabela lida: %d códigos (atual: %d).' % (len(nova), len(atual)))
    print('Novos: %s' % (', '.join(diff['novos']) or 'nenhum'))
    print('Removidos: %s' % (', '.join(diff['removidos']) or 'nenhum'))
    print('Alterados: %d' % len(diff['alterados']))
    for item in diff['alterados'][:50]:
        for campo, (antes, depois) in item['campos'].items():
            print('  %s %s: %r -> %r' % (item['codigo'], campo, antes[:80], depois[:80]))
    if not a.gravar:
        print('Nada gravado (rode com --gravar depois de revisar).')
        return 0
    if not (a.documento and a.publicada and a.url):
        print('Erro: para gravar, informe --documento, --publicada e --url.', file=sys.stderr)
        return 2
    dt.date.fromisoformat(a.publicada)
    gravar(nova, dados / 'cfop.csv')
    versao_path = dados / 'versao.json'
    versao = json.loads(versao_path.read_text(encoding='utf-8')) if versao_path.exists() else {}
    versao['cfop'] = {
        'documento': a.documento, 'publicada_em': a.publicada, 'url': a.url,
        'capturada_em': dt.date.today().isoformat(), 'total_codigos': len(nova),
        'sha256_cfop_csv': base.sha256_arquivo(dados / 'cfop.csv'),
        'aprovada_por': '', 'aprovada_em': '',
    }
    versao_path.write_text(json.dumps(versao, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('Gravado. Agora: revisar o diff, preencher aprovada_por/aprovada_em em dados/versao.json, '
          'atualizar dados/VERSAO.md e CHANGELOG.md, rodar python3 scripts/autoteste.py.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
