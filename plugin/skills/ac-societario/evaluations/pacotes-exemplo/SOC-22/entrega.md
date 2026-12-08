---
pop: SOC-22
pop_conferido_por: pendente
skill: ac-societario
cliente: "Maria Fictícia Serviços de Beleza"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/dados-mei.json"
    sha256: "7ade3313586d35f9451e05f518d64db068c55d5ce824750c49dd64e9a242d71e"
    documento: "CCMEI e cartão CNPJ; atividades registradas no MEI; faturamento do ano até agora"
produzidos: [checklist-executado.md, mensagem-boas-vindas.md]
fontes:
  - id: "comum:RFB-21"
    vigencia: "multivigente: cada redação datada, histórico até a Res. CGSN 198 de 16/11/2026"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-23"
    vigencia: "190: 04/08/2026, DOU 10/08/2026; efeitos em regra 01/01/2027; 191/2026: mesmo dia (conteúdo não lido)"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-24"
    vigencia: "21/10/2026"
    verificado_em: "2026-11-30"
reverificar_em: "2027-01-31"
ressalvas:
  - "número máximo de empregados do MEI mudou com a LC 238/2026 (comum:RFB-24): conferir a vigência quando a cliente contratar"
  - "POP SOC-22 ainda não conferido pela Day"
bloqueios: []
---
# SOC-22 Onboarding de cliente MEI · Maria Fictícia Serviços de Beleza · 11/2026
Estado: COM RESSALVA (2 ressalva(s))

> Pacote de exemplo com cliente fictício: nenhum dado aqui é de cliente real.

## Entradas

- entradas/dados-mei.json (CCMEI e cartão CNPJ; atividades registradas no MEI; faturamento do ano até agora; sha256 7ade3313586d)

## O que foi produzido

- checklist-executado.md
- mensagem-boas-vindas.md

## Conferências

| Conferência | Resultado |
|---|---|
| Ocupação do CCMEI na tabela do Anexo XI | cabeleireiro(a): consta |
| Senha gov.br pedida ou guardada | não |
| DAS em atraso | não |
| Faturamento perto do limite | fica no SOC-27 |

## Fontes

- comum:RFB-21 (Resolução CGSN nº 140/2018 (Simples Nacional): Anexos VI, VII e XI), vigência: multivigente: cada redação datada, histórico até a Res. CGSN 198 de 16/11/2026, verificada em 2026-11-30
- comum:RFB-23 (Resoluções CGSN nº 190 e 191/2026 (Reforma Tributária no Simples/MEI)), vigência: 190: 04/08/2026, DOU 10/08/2026; efeitos em regra 01/01/2027; 191/2026: mesmo dia (conteúdo não lido), verificada em 2026-11-30
- comum:RFB-24 (Lei Complementar nº 238/2026: novo teto e empregados do MEI + remissão de dívidas), vigência: 21/10/2026, verificada em 2026-11-30

## Pendências e lacunas

- nenhuma

## Para a contadora decidir

1. número máximo de empregados do MEI mudou com a LC 238/2026 (comum:RFB-24): conferir a vigência quando a cliente contratar
2. POP SOC-22 ainda não conferido pela Day
3. Aprovar o checklist, criar o grupo e enviar a mensagem de boas-vindas (a IA não envia)
4. Cadastrar no Notion e no Asaas

## Estado final

COM RESSALVA. Ato externo: grupo, mensagem, cadastros e cobrança só com o ok da contadora.
