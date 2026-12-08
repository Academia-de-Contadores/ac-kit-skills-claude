---
pop: SOC-20
pop_conferido_por: pendente
skill: ac-societario
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/dados-onboarding.json"
    sha256: "38b686b38cde6b9ee52b0fb09affb8df37bb1614282664e36ef80bd4cc664f81"
    documento: "regime e forma de recolhimento definidos pela contadora; valor e data do pró-labore combinados; dia de vencimento das guias na competência (conferir)"
produzidos: [apresentacao-preenchida.md, mensagem-boas-vindas.md]
fontes:
  - id: "fiscal:FIS-KB-002"
    vigencia: "multivigente, histórico até a Res. CGSN 198 de 16/11/2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-031"
    vigencia: "guia rápido sem data; conferir contra a IN RFB 2.237/2024"
    verificado_em: "2026-11-30"
reverificar_em: "2027-05-31"
ressalvas:
  - "fonte do vencimento do DARF da DCTFWeb (dp:dp-031) é um guia sem data: conferir o dia 20 contra a IN RFB 2.237/2024 antes de mandar"
  - "POP SOC-20 ainda não conferido pela Day"
bloqueios: []
---
# SOC-20 Apresentação de onboarding do cliente · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (2 ressalva(s))

> Pacote de exemplo com cliente fictício: nenhum dado aqui é de cliente real.

## Entradas

- entradas/dados-onboarding.json (regime e forma de recolhimento definidos pela contadora; valor e data do pró-labore combinados; dia de vencimento das guias na competência (conferir); sha256 38b686b38cde)

## O que foi produzido

- apresentacao-preenchida.md
- mensagem-boas-vindas.md

## Conferências

| Conferência | Resultado |
|---|---|
| Regime definido pela contadora | Simples Nacional |
| Vencimento do DAS | dia 20 (fiscal:FIS-KB-002) |
| Vencimento do DARF da DCTFWeb | dia 20 (dp:dp-031) |
| Pró-labore acima de um salário mínimo | sim |
| Nome do escritório do cadastro, não do exemplo | sim |

## Fontes

- fiscal:FIS-KB-002 (Resolução CGSN 140/2018 multivigente (API do Normas, idAto 92278)), vigência: multivigente, histórico até a Res. CGSN 198 de 16/11/2026, verificada em 2026-11-30
- dp:dp-031 (DCTFWeb - Guia Rápido), vigência: guia rápido sem data; conferir contra a IN RFB 2.237/2024, verificada em 2026-11-30

## Pendências e lacunas

- nenhuma

## Para a contadora decidir

1. fonte do vencimento do DARF da DCTFWeb (dp:dp-031) é um guia sem data: conferir o dia 20 contra a IN RFB 2.237/2024 antes de mandar
2. POP SOC-20 ainda não conferido pela Day
3. Aprovar a apresentação e enviar a mensagem de boas-vindas (a IA não envia)

## Estado final

COM RESSALVA. Ato externo: o envio da apresentação ao cliente só com o ok da contadora.
