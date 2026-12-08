---
pop: SOC-27
pop_conferido_por: pendente
skill: ac-societario
cliente: "Maria Fictícia Serviços de Beleza"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/receitas-2026.csv"
    sha256: "c0b822141e2b0765c1a71ce76316141b59d3d9c079d9df2b80a030a3a4a6c858"
    documento: "relatório de notas emitidas e extratos do ano para somar a receita mês a mês"
  - arquivo: "entradas/dados-mei.md"
    sha256: "ca242f02976d094b0d872f50add812d799a0f06b250ae7c02942a0c650649265"
    documento: "CCMEI e cartão CNPJ; DAS pagos e declaração anual do MEI; atividades futuras e endereço; pendências do MEI"
produzidos: [quadro-receita.md, checklist-executado.md]
fontes:
  - id: "societario:RFB-26"
    vigencia: "Atualizado em 29/04/2025; ~24 páginas"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-23"
    vigencia: "190: 04/08/2026, DOU 10/08/2026; efeitos em regra 01/01/2027; 191/2026: mesmo dia (conteúdo não lido)"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-24"
    vigencia: "21/10/2026"
    verificado_em: "2026-11-30"
  - id: "societario:RFB-27"
    vigencia: "Página modificada em 21/07/2026"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-22"
    vigencia: "26/09/2025, DOU 13/10/2025"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-21"
    vigencia: "multivigente: cada redação datada, histórico até a Res. CGSN 198 de 16/11/2026"
    verificado_em: "2026-11-30"
  - id: "societario:FED-14"
    vigencia: "Consolidada até IN DREI/MEMP 01/2025 (05/01/2025); incorpora 55/2021, 112/2022, 11/2022, 88/2022, 01/2024"
    verificado_em: null
reverificar_em: "2027-01-31"
ressalvas:
  - "o efeito do desenquadramento (a partir de 01/01/2027, pela faixa de até 20%) é o que a fonte descreve; a contadora confere e decide antes de comunicar"
  - "limite de 2026 do Perguntão MEI, que não reflete a LC 238/2026; a LC 238 só muda o teto a partir de 2027"
  - "POP SOC-27 ainda não conferido pela Day"
  - "fonte sem verificado_em (catálogo parcial ou só busca): societario:FED-14"
bloqueios: []
---
# SOC-27 Desenquadramento do MEI · Maria Fictícia Serviços de Beleza · 11/2026
Estado: COM RESSALVA (4 ressalva(s))

> Pacote de exemplo com cliente fictício: nenhum dado aqui é de cliente real.

## Entradas

- entradas/receitas-2026.csv (relatório de notas emitidas e extratos do ano para somar a receita mês a mês; sha256 c0b822141e2b)
- entradas/dados-mei.md (CCMEI e cartão CNPJ; DAS pagos e declaração anual do MEI; atividades futuras e endereço; pendências do MEI; sha256 ca242f02976d)

## O que foi produzido

- quadro-receita.md
- checklist-executado.md

## Conferências

| Conferência | Resultado |
|---|---|
| Acumulado e excesso vindos do script | sim, limite_mei.py |
| Meses sem receita | nenhum |
| Mês em que passou do limite | 2026-10 |
| Faixa | excesso de até 20% (4,94%) |
| Sistema da Receita operado pela IA | não |

## Fontes

- societario:RFB-26 (Perguntas e Respostas: MEI e Simei (Perguntão MEI)), vigência: Atualizado em 29/04/2025; ~24 páginas, verificada em 2026-11-30
- comum:RFB-23 (Resoluções CGSN nº 190 e 191/2026 (Reforma Tributária no Simples/MEI)), vigência: 190: 04/08/2026, DOU 10/08/2026; efeitos em regra 01/01/2027; 191/2026: mesmo dia (conteúdo não lido), verificada em 2026-11-30
- comum:RFB-24 (Lei Complementar nº 238/2026: novo teto e empregados do MEI + remissão de dívidas), vigência: 21/10/2026, verificada em 2026-11-30
- societario:RFB-27 (Serviço gov.br 'Comunicar desenquadramento do Simei' e sistema 'Deixar de ser MEI'), vigência: Página modificada em 21/07/2026, verificada em 2026-11-30
- comum:RFB-22 (Resolução CGSN nº 183/2025 (MEI/Simples: opção junto ao CNPJ, vedações, DASN-Simei)), vigência: 26/09/2025, DOU 13/10/2025, verificada em 2026-11-30
- comum:RFB-21 (Resolução CGSN nº 140/2018 (Simples Nacional): Anexos VI, VII e XI), vigência: multivigente: cada redação datada, histórico até a Res. CGSN 198 de 16/11/2026, verificada em 2026-11-30
- societario:FED-14 (IN DREI 81/2020 versão consolidada (jan/2025): normas gerais do Registro Público de Empresas), vigência: Consolidada até IN DREI/MEMP 01/2025 (05/01/2025); incorpora 55/2021, 112/2022, 11/2022, 88/2022, 01/2024, verificada em PENDENTE

## Pendências e lacunas

- nenhuma

## Para a contadora decidir

1. o efeito do desenquadramento (a partir de 01/01/2027, pela faixa de até 20%) é o que a fonte descreve; a contadora confere e decide antes de comunicar
2. limite de 2026 do Perguntão MEI, que não reflete a LC 238/2026; a LC 238 só muda o teto a partir de 2027
3. POP SOC-27 ainda não conferido pela Day
4. fonte sem verificado_em (catálogo parcial ou só busca): societario:FED-14
5. Confirmar o efeito do desenquadramento e comunicar no Simei (contadora ou titular)
6. Aprovar a minuta do SOC-29 e o protocolo na Junta

## Estado final

COM RESSALVA. Ato externo: comunicação no Simei, protocolo e taxas só com o ok da contadora.
