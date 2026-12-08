---
pop: SOC-13
pop_conferido_por: pendente
skill: ac-societario
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/assinantes.json"
    sha256: "364c9b247f7ebaf36198da6d92a2a0ae1044cc9d481f659a827810c71da58afe"
    documento: "lista de assinantes aprovada pela contadora: quem assina e o quê (contrato, CRC do contador, outros documentos); forma de assinatura de cada sócio: certificado A1 ou A3, gov.br prata ou ouro, ou certificado na nuvem"
produzidos: [mensagens-socios.md, quadro-assinaturas.md]
fontes:
  - id: "societario:PR-07"
    vigencia: "sistema até fev/2026"
    verificado_em: "2026-11-30"
  - id: "societario:PR-03"
    vigencia: "RP 01/2023, alterada pelas RP 1/2024 e 2/2025"
    verificado_em: "2026-11-30"
  - id: "societario:PR-16"
    vigencia: "Sistema com manual vigente até fev/2026"
    verificado_em: null
reverificar_em: "2027-05-31"
ressalvas:
  - "exemplo com status de portal fictício: a receita do Empresa Fácil ainda não foi validada numa execução assistida com a contadora"
  - "POP SOC-13 ainda não conferido pela Day"
  - "fonte sem verificado_em (catálogo parcial ou só busca): societario:PR-16"
bloqueios: []
---
# SOC-13 Assinatura de processo na Junta Comercial · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (3 ressalva(s))

> Pacote de exemplo com cliente fictício: nenhum dado aqui é de cliente real.

## Entradas

- entradas/assinantes.json (lista de assinantes aprovada pela contadora: quem assina e o quê (contrato, CRC do contador, outros documentos); forma de assinatura de cada sócio: certificado A1 ou A3, gov.br prata ou ouro, ou certificado na nuvem; sha256 364c9b247f7e)

## O que foi produzido

- mensagens-socios.md
- quadro-assinaturas.md

## Conferências

| Conferência | Resultado |
|---|---|
| Documento a assinar é a versão aprovada | sim (contrato social de 30/11/2026) |
| Quadro de Assinantes igual à lista aprovada | sim, 3 de 3 |
| CRC do contador em Outros documentos | sim |
| Forma de assinar de cada sócio definida | sim (gov.br ouro; certificado A3) |
| Assinaturas concluídas | 1 de 3 |

## Fontes

- societario:PR-07 (JUCEPAR: Manual de protocolo de processos no Empresa Fácil (assinatura eletrônica)), vigência: sistema até fev/2026, verificada em 2026-11-30
- societario:PR-03 (JUCEPAR: Resolução Plenária nº 01/2023 (consolida o registro empresarial no PR) com alterações RP 01/2024 e 02/2025), vigência: RP 01/2023, alterada pelas RP 1/2024 e 2/2025, verificada em 2026-11-30
- societario:PR-16 (Empresa Fácil Paraná: portal (SigFácil) para viabilidade, abertura, alteração, baixa, taxas), vigência: Sistema com manual vigente até fev/2026, verificada em PENDENTE

## Pendências e lacunas

- assinatura do Bruno e da contadora; conferir de novo depois do envio

## Para a contadora decidir

1. exemplo com status de portal fictício: a receita do Empresa Fácil ainda não foi validada numa execução assistida com a contadora
2. POP SOC-13 ainda não conferido pela Day
3. fonte sem verificado_em (catálogo parcial ou só busca): societario:PR-16
4. Aprovar e enviar as duas mensagens pelo canal do escritório (a IA não envia)
5. Protocolar no SOC-12 quando as 3 assinaturas estiverem feitas e a taxa compensada

## Estado final

COM RESSALVA. Ato externo: o envio das mensagens e o protocolo são da contadora; quem assina é cada sócio com o gov.br ou o certificado dele.
