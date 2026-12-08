---
pop: SOC-18
pop_conferido_por: pendente
skill: ac-societario
cliente: "Maria Fictícia Serviços de Beleza"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/dados-autorizacao.json"
    sha256: "073def2591755cd106d820d0ac9a780915a8f277eaa8af6edd98dcef44d31977"
    documento: "titular que vai conceder a autorização (sócio administrador ou representante legal) e o nível da conta gov.br dele; serviços e prazo da autorização, definidos pela contadora"
produzidos: [checklist-preenchido.md, mensagem-cliente.md]
fontes:
  - id: "comum:RFB-28"
    vigencia: "IN RFB 2.320/2026, DOU 09/04/2026"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-29"
    vigencia: "serviço gov.br modificado em 12/11/2026"
    verificado_em: "2026-11-30"
  - id: "softwares:ECAC-06"
    vigencia: "atualizado em 11/06/2026"
    verificado_em: "2026-11-30"
reverificar_em: "2027-05-31"
ressalvas:
  - "nomes das telas e dos serviços no Portal de Serviços não estão no POP: conferir na primeira execução e ajustar a mensagem"
  - "passo a passo da Day ainda descreve a procuração antiga do e-CAC: revisar com a IN RFB 2.320/2026"
  - "POP SOC-18 ainda não conferido pela Day"
bloqueios: []
---
# SOC-18 Autorização de acesso do escritório na Receita Federal · Maria Fictícia Serviços de Beleza · 11/2026
Estado: COM RESSALVA (3 ressalva(s))

> Pacote de exemplo com cliente fictício: nenhum dado aqui é de cliente real.

## Entradas

- entradas/dados-autorizacao.json (titular que vai conceder a autorização (sócio administrador ou representante legal) e o nível da conta gov.br dele; serviços e prazo da autorização, definidos pela contadora; sha256 073def259175)

## O que foi produzido

- checklist-preenchido.md
- mensagem-cliente.md

## Conferências

| Conferência | Resultado |
|---|---|
| Prazo até 5 anos (art. 7º, § 1º, IV) | sim: 30/11/2031 |
| Serviços definidos pela contadora | sim, 3 grupos |
| Situação do CNPJ (art. 14) | ativa |
| Titular com gov.br prata ou ouro | prata |

## Fontes

- comum:RFB-28 (IN RFB nº 2.320/2026: acesso a serviços digitais da RFB (autorização de acesso/procuração digital)), vigência: IN RFB 2.320/2026, DOU 09/04/2026, verificada em 2026-11-30
- comum:RFB-29 (Guia do Usuário: Autorizações de Acesso (antiga Procuração Digital) e serviço 'Cadastrar autorização de acesso'), vigência: serviço gov.br modificado em 12/11/2026, verificada em 2026-11-30
- softwares:ECAC-06 (Termo de Uso e Política de Privacidade Geral da Receita Federal (item 7.2: condutas vedadas, inclui bots/scrapers e cont), vigência: atualizado em 11/06/2026, verificada em 2026-11-30

## Pendências e lacunas

- concessão pela Maria e validação pela contadora em até 30 dias (art. 7º, § 2º)

## Para a contadora decidir

1. nomes das telas e dos serviços no Portal de Serviços não estão no POP: conferir na primeira execução e ajustar a mensagem
2. passo a passo da Day ainda descreve a procuração antiga do e-CAC: revisar com a IN RFB 2.320/2026
3. POP SOC-18 ainda não conferido pela Day
4. Aprovar e enviar a mensagem à Maria (a IA não envia)
5. Validar a autorização no Portal de Serviços com o gov.br da contadora, sem IA (IN RFB 2.320/2026, art. 13)

## Estado final

COM RESSALVA. Ato externo: o envio da mensagem, a concessão (cliente) e a validação (contadora) ficam fora da IA; a IA não abre o Portal de Serviços nem o e-CAC.
