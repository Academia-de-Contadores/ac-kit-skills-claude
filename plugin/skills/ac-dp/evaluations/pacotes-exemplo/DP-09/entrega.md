---
pop: DP-09
pop_conferido_por: pendente
skill: ac-dp
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: BLOQUEADO
entradas:
  - arquivo: "entradas/ficha-dp03.csv"
    sha256: c86a46c0138eef3617ab812f4dc4d45a262d34c7c31e69b796a0b1d22778ab2c
    documento: "ficha de cadastro DP-03 com os documentos admissionais (DP-01 e DP-02)"
  - arquivo: "entradas/contrato.csv"
    sha256: c96f91508fe1a502f5843bbad53c96a7430b692a3fa4eb804a57af726947ca7a
    documento: "dados do contrato: admissão, cargo, salário, sindicato, jornada, experiência e vale-transporte"
  - arquivo: "entradas/aso.txt"
    sha256: "3e0486261b437ace26e878faa1581938ca2c74ee21ecea696807e34989a027a8"
    documento: "ASO admissional apto"
produzidos: [ficha-digitacao.csv]
fontes:
  - id: "dp:dp-065"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-016"
    vigencia: "S-1.3, NT 08/2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-018"
    vigencia: "S-1.3, NT 08/2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-024"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-014"
    vigencia: "promulgada em 16/10/2026"
    verificado_em: "2026-11-30"
  - id: "softwares:DOM-18"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "LACUNA DE FONTE: o Domínio não tem leiaute público de importação de empregado; a contadora digita pela ficha"
  - "dependentes não informados"
bloqueios:
  - "sem leiaute de importação no Domínio (LACUNA DE FONTE): o arquivo não é gerado; a ficha de digitação está pronta e a contadora digita tela a tela"
---
# DP-09 Admissão no Domínio · Comércio Fictício Ltda · 11/2026
Estado: BLOQUEADO (sem leiaute de importação no Domínio; a ficha de digitação está pronta e a contadora digita)

> Exemplo fictício para avaliação do DP-09 (caso de `evaluations/casos/DP-09.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| ficha de cadastro DP-03 com os documentos admissionais (DP-01 e DP-02) | `entradas/ficha-dp03.csv` | ficha DP-03 |
| dados do contrato: admissão, cargo, salário, sindicato, jornada, experiência e vale-transporte | `entradas/contrato.csv` | informado pelo cliente |
| ASO admissional apto | `entradas/aso.txt` | resumo do PDF |
| dependentes com CPF e data de nascimento | não veio | não obrigatória; o funcionário não informou dependentes |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `ficha-digitacao.csv`: campos do leiaute com valor e origem.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| ASO x admissão | 13/11 e 16/11/2026 | até 2 dias | OK |
| jornada | seg a sex | sem 6x1 | OK |

## Fontes

- `dp:dp-065`: Domínio Folha, cadastrar empregado (S-2200): Arquivo, Empregados, contrato de experiência, ASO e envio do S-2200 (vigente; verificado em 2026-11-30)
- `dp:dp-016`: leiautes do eSocial S-1.3: evento S-2200 (admissão) (S-1.3, NT 08/2026; verificado em 2026-11-30)
- `dp:dp-018`: eSocial, Tabela 01: categoria do trabalhador (S-1.3, NT 08/2026; verificado em 2026-11-30)
- `dp:dp-024`: MOS do eSocial S-1.3: prazo de envio do S-2200 (vigente; verificado em 2026-11-30)
- `dp:dp-014`: EC 141/2026: sem escala 6x1 a partir de 16/12/2026 (42 horas com 2 repousos) (promulgada em 16/10/2026; verificado em 2026-11-30)
- `softwares:DOM-18`: Domínio: lançar rubricas via API; é a única importação de folha documentada (cadastro e eventos não têm leiaute público) (vigente; verificado em 2026-11-30)

## Pendências e lacunas

LACUNA DE FONTE: sem leiaute de importação de empregado no Domínio.

## Para a contadora decidir

1. Digitar a admissão no Domínio, qualificar e liberar o S-2200.

## Estado final

BLOQUEADO: sem leiaute de importação no Domínio; a ficha de digitação está pronta e a contadora digita.
