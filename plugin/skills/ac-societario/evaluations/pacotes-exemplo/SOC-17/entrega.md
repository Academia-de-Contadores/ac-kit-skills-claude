---
pop: SOC-17
pop_conferido_por: pendente
skill: ac-societario
cliente: "Comércio Fictício de Utilidades Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/ultima-alteracao.md"
    sha256: "236e889073470ac8e1b94d95e76de794291dd9e8b2ab890409e7e48136a9bfd9"
    documento: "última alteração contratual consolidada"
  - arquivo: "entradas/recibo-dbe.json"
    sha256: "075c6b27ba9839af2c122e40ecda2ea0bb125070eddb31bba3b2a3fc377eb00f"
    documento: "recibo do DBE de baixa com o número do PRN, transmitido pela contadora na Redesim"
produzidos: [quadro-dbe.md, resumo-empresa-facil.md]
fontes:
  - id: "societario:PR-06"
    vigencia: "guia de 2022 com telas até jul/2021"
    verificado_em: "2026-11-30"
  - id: "societario:PR-07"
    vigencia: "sistema até fev/2026"
    verificado_em: "2026-11-30"
  - id: "societario:PR-16"
    vigencia: "Sistema com manual vigente até fev/2026"
    verificado_em: null
  - id: "societario:RFB-10"
    vigencia: "atualizada em 02/04/2025"
    verificado_em: "2026-11-30"
  - id: "societario:FED-10"
    vigencia: "Texto visto traz alterações até Lei 14.195/2021; não confirmei alteração 2022-2026"
    verificado_em: "2026-11-30"
  - id: "softwares:ECAC-06"
    vigencia: "atualizado em 11/06/2026"
    verificado_em: "2026-11-30"
reverificar_em: "2027-05-31"
ressalvas:
  - "receita do Empresa Fácil montada do POP e de um guia de 2021 (societario:PR-06): telas a conferir na primeira execução assistida"
  - "cliente com parcelamento PGFN em andamento: a baixa não depende da regularidade fiscal (Lei 11.598/2007, art. 7º-A), mas a responsabilidade do sócio continua; avisar o cliente antes de protocolar"
  - "POP SOC-17 ainda não conferido pela Day"
  - "fonte sem verificado_em (catálogo parcial ou só busca): societario:PR-16"
bloqueios: []
---
# SOC-17 Baixa de empresa no Paraná · Comércio Fictício de Utilidades Ltda · 11/2026
Estado: COM RESSALVA (4 ressalva(s))

> Pacote de exemplo com cliente fictício: nenhum dado aqui é de cliente real.

## Entradas

- entradas/ultima-alteracao.md (última alteração contratual consolidada; sha256 236e88907347)
- entradas/recibo-dbe.json (recibo do DBE de baixa com o número do PRN, transmitido pela contadora na Redesim; sha256 075c6b27ba98)

## O que foi produzido

- quadro-dbe.md
- resumo-empresa-facil.md

## Conferências

| Conferência | Resultado |
|---|---|
| Recibo do DBE: CNPJ, evento 517 e PRN | iguais ao quadro do DBE |
| Dados Cadastrais x última alteração | iguais |
| Assinantes x lista aprovada | iguais (sócio e contadora) |
| Taxa da Junta | não se aplica: FCN da baixa isenta (societario:PR-06) |

## Fontes

- societario:PR-06 (JUCEPAR: Guia 'Extinção de Empresas: LTDA' (baixa no Empresa Fácil)), vigência: guia de 2022 com telas até jul/2021, verificada em 2026-11-30
- societario:PR-07 (JUCEPAR: Manual de protocolo de processos no Empresa Fácil (assinatura eletrônica)), vigência: sistema até fev/2026, verificada em 2026-11-30
- societario:PR-16 (Empresa Fácil Paraná: portal (SigFácil) para viabilidade, abertura, alteração, baixa, taxas), vigência: Sistema com manual vigente até fev/2026, verificada em PENDENTE
- societario:RFB-10 (Orientações gerais para solicitação de atos perante o CNPJ pela internet (Coletor Nacional 4.8 / DBE)), vigência: atualizada em 02/04/2025, verificada em 2026-11-30
- societario:FED-10 (Lei 11.598/2007 (Redesim)), vigência: Texto visto traz alterações até Lei 14.195/2021; não confirmei alteração 2022-2026, verificada em 2026-11-30
- softwares:ECAC-06 (Termo de Uso e Política de Privacidade Geral da Receita Federal (item 7.2: condutas vedadas, inclui bots/scrapers e cont), vigência: atualizado em 11/06/2026, verificada em 2026-11-30

## Pendências e lacunas

- baixa da inscrição estadual (cliente contribuinte de ICMS) e da inscrição municipal: fora deste POP, com a contadora
- assinatura do distrato pelo sócio (SOC-13) e protocolo

## Para a contadora decidir

1. receita do Empresa Fácil montada do POP e de um guia de 2021 (societario:PR-06): telas a conferir na primeira execução assistida
2. cliente com parcelamento PGFN em andamento: a baixa não depende da regularidade fiscal (Lei 11.598/2007, art. 7º-A), mas a responsabilidade do sócio continua; avisar o cliente antes de protocolar
3. POP SOC-17 ainda não conferido pela Day
4. fonte sem verificado_em (catálogo parcial ou só busca): societario:PR-16
5. Aprovar o envio da FCN da baixa no Empresa Fácil
6. Aprovar o distrato padrão e mandar o link de assinatura ao sócio (SOC-13)
7. Protocolar quando todas as assinaturas estiverem feitas

## Estado final

COM RESSALVA. Ato externo: o DBE foi transmitido pela contadora na Redesim; envio da FCN, assinatura e protocolo no Empresa Fácil só com o ok dela.
