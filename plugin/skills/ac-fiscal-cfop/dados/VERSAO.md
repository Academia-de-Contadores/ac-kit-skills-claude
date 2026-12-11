# Versão dos dados

Capturado em 30/11/2026. Nenhum dado veio de blog, ERP ou material de terceiros.

## Tabela de CFOP (`cfop.csv`)

- Fonte: planilha "Tabela de CFOP - Publicada em 04/09/2026", Portal da NF-e,
  Documentos > Diversos. Corresponde ao Informe Técnico 2023.002 versão 2.10.
- Arquivo: https://www.nfe.fazenda.gov.br/portal/exibirArquivo.aspx?conteudo=74KmX8poGpM=
- Descrição das colunas (PDF do Informe Técnico 2023.002 v2.10):
  https://www.nfe.fazenda.gov.br/portal/exibirArquivo.aspx?conteudo=GyPA/cEjrMk=
- 619 códigos, todos vigentes (nenhum com fim de vigência). Por primeiro
  dígito: 1 = 131, 2 = 125, 3 = 32, 5 = 154, 6 = 149, 7 = 28.
- indNFe = 0 em 34 códigos (serviço de comunicação e transporte).
- indExcIBSCBS = 1 em 72 códigos (permitidos na NF-e de contribuinte
  exclusivo do IBS/CBS). Fonte secundária de agosto/2026 citava 84 códigos na
  v2.00; a tabela oficial v2.10 traz 72.
- sha256 de `cfop.csv`: `e0327aecd4977f7717bbce709456b6a6e67e88c2b67c21abb919fbb9cbdcc3a5`
- Captura: leitura da planilha oficial e conversão determinística por
  `scripts/atualizar_tabela.py` (sem extração por IA). O CFOP veio no formato
  "1,101" e foi normalizado para "1.101".
- O texto do Anexo II do Convênio SINIEF s/nº de 15/12/1970 prevalece sobre a
  tabela. Consulta oficial no CONFAZ.

## CST, CSOSN, origem e regras de validação

- Fonte: Manual de Orientação do Contribuinte 7.0, Anexo I (Leiaute e Regras
  de Validação da NF-e e da NFC-e), versão 7.03, outubro de 2020.
- Arquivo: https://www.nfe.fazenda.gov.br/portal/exibirArquivo.aspx?conteudo=J%20I%20v4eN00E=
- Usado em `cst-icms.csv` (campo N12), `csosn.csv` (campo N12a),
  `origem.csv` (campo N11) e `regras-sefaz.json` (regras I08 e N12).
- O texto extraído tinha erros de OCR (sinal de diferente perdido, letras
  trocadas). As mensagens foram corrigidas sem mudar o sentido; o número da
  regra e o da rejeição são os do manual.
- Notas Técnicas publicadas depois de outubro de 2020 não estão incorporadas
  (exemplos: CST de combustível monofásico, código de regime do MEI,
  finalidades 5 e 6 da reforma). A skill escala esses casos.

## Matriz de operações comuns (`matriz-operacoes.csv`)

- Elaborada pela Academia de Contadores a partir dos títulos e notas
  explicativas oficiais. Status: RASCUNHO, a validar com a responsável
  técnica. Aprovação registrada em `versao.json` (bloco `matriz`).

## Aprovação

| Item | Aprovado por | Data |
|---|---|---|
| Tabela de CFOP v2.10 | (pendente) | |
| Matriz de operações comuns | (pendente) | |
