---
pop: SOC-11
pop_conferido_por: pendente
skill: ac-societario
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/ficha-abertura.json"
    sha256: "89371c5ee41693f2758f366bc33f515fde562f3966c886b68ba69b47e3a2bd6d"
    documento: "ficha da abertura em JSON (modelo em modelos/ficha-abertura.exemplo.json); natureza jurídica e porte definidos pela contadora; CNAEs escolhidos pela contadora, com o principal marcado"
produzidos: [termo-abertura.md, mensagem-aceite.md]
fontes:
  - id: "societario:FED-15"
    vigencia: "compilado até a IN DREI 01/2024; vigente em 30/11/2026"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-17"
    vigencia: "versão 2.3, em vigor desde 01/01/2019"
    verificado_em: "2026-11-30"
  - id: "comum:FED-13"
    vigencia: "alterada pela LC 214/2025"
    verificado_em: null
reverificar_em: null
ressalvas:
  - "POP SOC-11 ainda não conferido pela Day"
  - "fonte sem verificado_em (catálogo parcial ou só busca): comum:FED-13"
bloqueios: []
---
# SOC-11 Termo de aprovação de abertura de empresa · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (2 ressalva(s))

> Pacote de exemplo com cliente fictício: nenhum dado aqui é de cliente real.

## Entradas

- entradas/ficha-abertura.json (ficha da abertura em JSON (modelo em modelos/ficha-abertura.exemplo.json); natureza jurídica e porte definidos pela contadora; CNAEs escolhidos pela contadora, com o principal marcado; sha256 89371c5ee416)

## O que foi produzido

- termo-abertura.md
- mensagem-aceite.md

## Conferências

| Conferência | Resultado |
|---|---|
| CNAEs, natureza jurídica e porte definidos pela contadora | sim (cnaes_definidos_pela_contadora: true) |
| Soma das quotas | 10.000 quotas de R$ 1,00 = R$ 10.000,00 (6.000 + 4.000) |
| Sócios com CPF, documento, endereço e estado civil | 2 de 2 |
| Indicação fiscal | informada |
| Opções de nome | 3 |

## Fontes

- societario:FED-15 (Manual de Registro de Sociedade Limitada (Anexo IV da IN 81)), vigência: compilado até a IN DREI 01/2024; vigente em 30/11/2026, verificada em 2026-11-30
- comum:RFB-17 (CNAE-Subclasses 2.3 (IBGE/CONCLA): tabelas XLS/ODS e correspondência 2.2), vigência: versão 2.3, em vigor desde 01/01/2019, verificada em 2026-11-30
- comum:FED-13 (Lei Complementar 123/2006 (Estatuto ME/EPP/MEI) compilada), vigência: alterada pela LC 214/2025, verificada em PENDENTE

## Pendências e lacunas

- nenhuma

## Para a contadora decidir

1. POP SOC-11 ainda não conferido pela Day
2. fonte sem verificado_em (catálogo parcial ou só busca): comum:FED-13
3. Aprovar o termo e enviar a mensagem à Ana (a IA não envia)
4. Com o aceite, seguir para a viabilidade no SOC-12

## Estado final

COM RESSALVA. Ato externo: o envio do termo ao cliente só com o ok da contadora.
