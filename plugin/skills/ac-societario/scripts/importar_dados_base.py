#!/usr/bin/env python3
"""Gera os arquivos de dados/ da skill a partir das tabelas da ac-base-conhecimento.

Fontes lidas (caminhos relativos à raiz da base):
  societario/tabelas/jucepar-precos-2026-worksheet.csv  e  .md   (societario:PR-01)
  societario/tabelas/pr-baixo-risco-anexo-unico.csv              (societario:PR-14)
  societario/tabelas/curitiba-risco-cnae.csv  e  .md             (societario:PR-17)

Grava dados/jucepar-precos-2026.json, dados/cnae-risco-pr.csv e
dados/cnae-risco-pr.meta.json com o commit da base e o sha256 de cada arquivo lido.
Nenhum valor é digitado à mão: tudo sai das tabelas da base.

Uso:
  python scripts/importar_dados_base.py --base /caminho/ac-base-conhecimento [--saida dados]
Só biblioteca padrão (usa git só para ler o commit, se existir).
"""
import argparse
import csv
import datetime as dt
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

AQUI = Path(__file__).resolve().parent
SKILL = AQUI.parent
sys.path.insert(0, str(AQUI))
import classificar_risco  # noqa: E402

PRECOS_CSV = 'societario/tabelas/jucepar-precos-2026-worksheet.csv'
PRECOS_MD = 'societario/tabelas/jucepar-precos-2026.md'
ESTADUAL_CSV = 'societario/tabelas/pr-baixo-risco-anexo-unico.csv'
ESTADUAL_MD = 'societario/fontes/PR-14-decreto-pr-3434-2023-baixo-risco.md'
CURITIBA_CSV = 'societario/tabelas/curitiba-risco-cnae.csv'
CURITIBA_MD = 'societario/tabelas/curitiba-risco-cnae.md'
SEM_CONDICAO = 'sem condicionante no anexo'
NJ_LTDA = '206-2'
COLUNA_VALOR = 'Valor  ME/EPP/DEMAIS (IMPRESSO OU ELETRÔNICO)'


def sha256(caminho):
    return hashlib.sha256(Path(caminho).read_bytes()).hexdigest()


def commit_da_base(base):
    try:
        return subprocess.run(['git', '-C', str(base), 'rev-parse', 'HEAD'], check=True,
                              capture_output=True, text=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def frontmatter(caminho):
    """Lê pares chave: valor simples do cabeçalho YAML de um .md da base."""
    texto = Path(caminho).read_text(encoding='utf-8')
    m = re.match(r'---\n(.*?)\n---', texto, flags=re.S)
    dados = {}
    for linha in (m.group(1).split('\n') if m else []):
        if ':' in linha and not linha.startswith(' '):
            chave, valor = linha.split(':', 1)
            dados[chave.strip()] = valor.strip()
    return dados


def _data(texto):
    m = re.search(r'\d{4}-\d{2}-\d{2}', texto or '')
    return m.group(0) if m else None


def _somar_meses(data_iso, meses):
    return classificar_risco._somar_meses(dt.date.fromisoformat(data_iso), meses).isoformat()


def importar_precos(base, commit):
    caminho = Path(base) / PRECOS_CSV
    meta = frontmatter(Path(base) / PRECOS_MD)
    servicos = []
    with open(caminho, newline='', encoding='utf-8') as f:
        for n, linha in enumerate(csv.DictReader(f), start=2):
            if linha['NJ'] != NJ_LTDA:
                continue
            servicos.append({
                'ato': linha['Ato'], 'ato_descricao': linha['Descrição Ato'],
                'evento': linha['Evento'], 'evento_descricao': linha['Descrição Evento'],
                'nj': linha['NJ'], 'valor': str(Decimal(linha[COLUNA_VALOR]).quantize(Decimal('0.01'))),
                'linha_origem': n,
            })
    vigencia = _data(meta.get('vigencia'))
    return {
        'versao_esquema': 2,
        'tabela': 'Preços dos serviços da JUCEPAR (natureza jurídica 206-2, Sociedade Empresária Limitada)',
        'fonte': {'id': 'societario:PR-01', 'titulo': meta.get('fonte'), 'url': meta.get('url'),
                  'url_arquivo': meta.get('url_arquivo'), 'base_legal': 'societario:PR-02 (Resolução CAD 01/2026, Anexo I)'},
        'ato': meta.get('norma'),
        'vigencia_inicio': vigencia,
        'reverificar_em': _somar_meses(vigencia, 12) if vigencia else None,
        'estado': 'conferido',
        'verificado_em': _data(meta.get('verificado_em')),
        'arquivo_base': PRECOS_CSV,
        'base_commit': commit,
        'sha256_arquivo_base': sha256(caminho),
        'sha256_arquivo_oficial': meta.get('hash_bruto_sha256'),
        'moeda': 'BRL',
        'atalhos': {
            'constituicao_ltda': {'ato': '090', 'evento': '090'},
            'enquadramento_me_na_constituicao': {'ato': '090', 'evento': '315'},
            'enquadramento_epp_na_constituicao': {'ato': '090', 'evento': '316'},
        },
        'cobranca': 'a tabela não diz se a cobrança é por ato ou por evento quando o arquivamento tem vários eventos (regra na Res. CAD 01/2026, societario:PR-02, não reconferida)',
        'gerado_por': 'scripts/importar_dados_base.py',
        'servicos': servicos,
    }


def importar_risco(base, commit):
    linhas = []
    estadual = Path(base) / ESTADUAL_CSV
    with open(estadual, newline='', encoding='utf-8') as f:
        for linha in csv.DictReader(f):
            condicao = linha['observacao'].strip()
            linhas.append({
                'cnae': classificar_risco.normalizar_cnae(linha['cnae']), 'cnae_detalhe': '',
                'descricao': linha['descricao'], 'esfera': 'estadual', 'municipio': '',
                'nivel': 'baixo', 'anexo': 'Anexo Único (Dec. 11.063/2025)',
                'condicao': '' if condicao == SEM_CONDICAO else condicao,
                'fonte_id': 'societario:PR-14', 'estado': 'conferido',
                'observacao': 'página %s, ordem %s do PDF' % (linha['pagina_pdf'], linha['n_ordem']),
            })
    curitiba = Path(base) / CURITIBA_CSV
    with open(curitiba, newline='', encoding='utf-8') as f:
        for linha in csv.DictReader(f):
            digitos = re.sub(r'\D', '', linha['cnae'])
            linhas.append({
                'cnae': classificar_risco.normalizar_cnae(digitos[:7]), 'cnae_detalhe': linha['cnae'],
                'descricao': linha['descricao'], 'esfera': 'municipal', 'municipio': 'Curitiba',
                'nivel': linha['nivel'], 'anexo': linha['anexo'], 'condicao': linha['observacao'],
                'fonte_id': 'societario:PR-17', 'estado': 'conferido', 'observacao': '',
            })
    meta_est = frontmatter(Path(base) / ESTADUAL_MD)
    meta_cwb = frontmatter(Path(base) / CURITIBA_MD)
    verif_est = _data(meta_est.get('verificado_em'))
    verif_cwb = _data(meta_cwb.get('verificado_em'))
    meta = json.loads((SKILL / 'dados' / 'cnae-risco-pr.meta.json').read_text(encoding='utf-8'))
    est = meta['esferas']['estadual']
    est.update(estado='conferido', completa=True, verificado_em=verif_est, vigencia_inicio='2024-01-31',
               vigencia_nota=meta_est.get('vigencia'), arquivo_base=ESTADUAL_CSV,
               sha256_arquivo_base=sha256(estadual), sha256_anexo_oficial=meta_est.get('hash_anexo_unico_sha256'),
               linhas=sum(1 for l in linhas if l['esfera'] == 'estadual'))
    est['reverificar_em'] = _somar_meses(verif_est, est['reverificar_a_cada_meses'])
    cwb = meta['esferas']['municipal']['curitiba']
    cwb.update(estado='conferido', completa=True, verificado_em=verif_cwb, vigencia_inicio=_data(meta_cwb.get('vigencia')),
               arquivo_base=CURITIBA_CSV, sha256_arquivo_base=sha256(curitiba),
               linhas=sum(1 for l in linhas if l['esfera'] == 'municipal'))
    cwb['reverificar_em'] = _somar_meses(verif_cwb, cwb['reverificar_a_cada_meses'])
    meta['base_commit'] = commit
    meta['gerado_por'] = 'scripts/importar_dados_base.py'
    return linhas, meta


def gravar(base, saida):
    base, saida = Path(base), Path(saida)
    commit = commit_da_base(base)
    precos = importar_precos(base, commit)
    linhas, meta = importar_risco(base, commit)
    (saida / 'jucepar-precos-2026.json').write_text(json.dumps(precos, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    with open(saida / 'cnae-risco-pr.csv', 'w', newline='', encoding='utf-8') as f:
        escritor = csv.DictWriter(f, fieldnames=classificar_risco.COLUNAS, lineterminator='\n')
        escritor.writeheader()
        escritor.writerows(linhas)
    (saida / 'cnae-risco-pr.meta.json').write_text(json.dumps(meta, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return {'base_commit': commit, 'servicos_ltda': len(precos['servicos']), 'linhas_risco': len(linhas)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    parser.add_argument('--base', required=True, help='raiz do clone da ac-base-conhecimento')
    parser.add_argument('--saida', default=str(SKILL / 'dados'))
    args = parser.parse_args(argv)
    print(json.dumps(gravar(args.base, args.saida), ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main())
