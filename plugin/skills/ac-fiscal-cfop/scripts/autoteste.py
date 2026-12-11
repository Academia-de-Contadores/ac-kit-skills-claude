#!/usr/bin/env python3
"""Confere a integridade das tabelas e roda os casos de testes/casos.json.

  python3 scripts/autoteste.py          # resumo
  python3 scripts/autoteste.py --detalhe

Sai com código 0 quando tudo passa e 1 quando algo falha.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cfop  # noqa: E402

RAIZ = cfop.RAIZ


def checar_dados():
    falhas = []
    versao = cfop.carregar_versao()
    tabela = cfop.carregar_cfop()
    if len(tabela) != versao['cfop']['total_codigos']:
        falhas.append('cfop.csv tem %d códigos; versao.json diz %d' % (len(tabela), versao['cfop']['total_codigos']))
    if cfop.sha256_arquivo(cfop.DADOS / 'cfop.csv') != versao['cfop']['sha256_cfop_csv']:
        falhas.append('cfop.csv mudou sem atualizar o sha256 em versao.json')
    for cod, linha in tabela.items():
        if not re.fullmatch(r'[123567]\.\d{3}', cod) or linha['codigo_sem_ponto'] != cod.replace('.', ''):
            falhas.append('código mal formado: %s' % cod)
        if not linha['titulo'].strip():
            falhas.append('CFOP %s sem título' % cod)
        for ind in cfop.INDICADORES:
            if linha[ind] not in ('0', '1', '2'):
                falhas.append('CFOP %s com %s=%r' % (cod, ind, linha[ind]))
    regras = cfop.carregar_regras()
    fonte = (cfop.RAIZ / 'scripts' / 'cfop.py').read_text(encoding='utf-8')
    usadas = set(re.findall(r"'((?:I08|N12a?)-\d+|IT2023002-[A-Z]+|AC-[A-Z0-9-]+)'", fonte))
    for regra in sorted(usadas - set(regras)):
        falhas.append('regra usada no script e ausente em regras-sefaz.json: %s' % regra)
    md = (RAIZ / 'references' / 'regras-sefaz.md').read_text(encoding='utf-8')
    for regra in regras:
        if '| %s |' % regra not in md:
            falhas.append('regra %s ausente em references/regras-sefaz.md' % regra)
    for nome in ('cst-icms.csv', 'csosn.csv', 'origem.csv'):
        if not cfop.carregar_codigos(nome):
            falhas.append('%s vazio' % nome)
    for linha in cfop.carregar_matriz():
        texto = ' '.join(linha[c] for c in ('cfop_interna', 'cfop_interestadual', 'cfop_exterior', 'conferir_antes'))
        for cod in re.findall(r'\b\d\.\d{3}\b', texto):
            if cod not in tabela:
                falhas.append('matriz linha %s cita CFOP inexistente %s' % (linha['id'], cod))
        for col, sentido in (('cfop_interna', None), ('cfop_interestadual', None), ('cfop_exterior', None)):
            for cod in re.findall(r'\b\d\.\d{3}\b', linha[col]):
                s, d = cfop.PRIMEIRO_DIGITO[cod[0]]
                esperado = {'cfop_interna': 'interna', 'cfop_interestadual': 'interestadual', 'cfop_exterior': 'exterior'}[col]
                if d != esperado or s != linha['sentido']:
                    falhas.append('matriz linha %s: %s na coluna %s não combina com sentido %s' % (linha['id'], cod, col, linha['sentido']))
        if not linha['status']:
            falhas.append('matriz linha %s sem status' % linha['id'])
    for exemplo in sorted((RAIZ / 'cardapio').glob('*.csv')):
        for item in cfop.conferir_cardapio(exemplo):
            if item['estado'] == 'COM ERRO':
                falhas.append('%s linha %s com erro' % (exemplo.name, item['linha']))
    return falhas


def rodar_casos(detalhe=False):
    casos = json.loads((RAIZ / 'testes' / 'casos.json').read_text(encoding='utf-8'))['casos']
    falhas = []
    for caso in casos:
        r = cfop.conferir(**caso['entrada'])
        acionadas = {a['regra'] for a in r['achados']}
        faltando = [x for x in caso['regras'] if x not in acionadas]
        ok = r['resultado'] == caso['resultado'] and not faltando
        if detalhe:
            print('%s %s -> %s %s' % ('OK  ' if ok else 'FALHA', caso['nome'], r['resultado'], sorted(acionadas)))
        if not ok:
            falhas.append('%s: esperado %s %s, veio %s %s' % (
                caso['nome'], caso['resultado'], caso['regras'], r['resultado'], sorted(acionadas)))
    return len(casos), falhas


def main(argv=None):
    p = argparse.ArgumentParser(description='Autoteste da skill ac-fiscal-cfop.')
    p.add_argument('--detalhe', action='store_true')
    a = p.parse_args(argv)
    falhas = checar_dados()
    total, falhas_casos = rodar_casos(a.detalhe)
    falhas += falhas_casos
    print('Tabela: %s' % cfop.resumo_versao())
    print('Casos de conferência: %d, falhas: %d' % (total, len(falhas_casos)))
    if falhas:
        print('FALHOU')
        for f in falhas:
            print('- ' + f)
        return 1
    print('PASSOU')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
