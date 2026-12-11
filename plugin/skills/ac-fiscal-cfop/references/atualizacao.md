# Como manter as tabelas atualizadas

## Onde olhar

- Portal da NF-e, menu Documentos > Diversos: planilha "Tabela de CFOP" (é o
  arquivo que alimenta `dados/cfop.csv`).
- Portal da NF-e, Documentos > Informes Técnicos: Informe Técnico 2023.002
  (descreve as colunas da tabela de CFOP).
- Portal da NF-e, Documentos > Notas Técnicas: regras de validação novas ou
  alteradas depois do MOC 7.03.
- CONFAZ: Ajustes SINIEF que criam ou mudam CFOP. O texto do Anexo II do
  Convênio SINIEF s/nº de 15/12/1970 prevalece sobre a tabela.

## Quando

Uma vez por semana, ou quando o Portal publicar versão nova da tabela de
CFOP, ou quando a SEFAZ devolver uma rejeição que não está em
`dados/regras-sefaz.json`.

## Passo a passo

1. Baixar a planilha nova no computador do escritório (a rede da nuvem do
   Claude pode não alcançar sites .gov.br).
2. Ver o que muda, sem gravar:
   `python3 scripts/atualizar_tabela.py <arquivo.xlsx>`
3. A responsável técnica lê o diff (códigos novos, removidos, títulos e
   indicadores alterados) e confere se algum afeta a matriz ou os cardápios.
4. Gravar:
   `python3 scripts/atualizar_tabela.py <arquivo.xlsx> --gravar --documento "<nome e versão>" --publicada AAAA-MM-DD --url "<endereço no Portal>"`
5. Preencher `aprovada_por` e `aprovada_em` em `dados/versao.json`,
   atualizar `dados/VERSAO.md` e `CHANGELOG.md`.
6. Rodar `python3 scripts/autoteste.py` e os testes do repositório.
7. Conferir os cardápios dos clientes:
   `python3 scripts/cfop.py cardapio <arquivo>` para cada um.
8. Abrir PR no ac-skills. Nada vai para o pacote das alunas nem para produção
   sem o ok da AC.

## Regras de validação (CST, CSOSN, rejeições)

Quando uma Nota Técnica mudar uma regra: atualizar a entrada em
`dados/regras-sefaz.json` (com a NT na fonte), ajustar `scripts/cfop.py` se a
lógica mudar, acrescentar um caso em `testes/casos.json` e atualizar a linha
da regra em `references/regras-sefaz.md` (o autoteste acusa se faltar).
