---
pop: DP-39
pop_conferido_por: pendente
skill: ac-dp
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: BLOQUEADO
entradas:
  - arquivo: "entradas/competencia.txt"
    sha256: "3d944a1a2ca7064079ec518a27c0f396bf55793bcdf163b1f1f7d13f186b1ee5"
    documento: "competência do desligamento (só até 02/2024 passa pela GRRF)"
  - arquivo: "entradas/extrato.txt"
    sha256: "5eeead1e737b13f61cb7932f7c3192d945a6d9a7ab060e9522ae3979df2fc0d9"
    documento: "extrato do FGTS para fins rescisórios (pedido com um dia de antecedência)"
  - arquivo: "entradas/pis.txt"
    sha256: "5c7d54af726e78f5c1fed790b2180847191bf7151470a7e6d1c3c123ae62e80e"
    documento: "número do PIS do colaborador"
produzidos: [parada.md]
fontes:
  - id: "dp:dp-168"
    vigencia: "legado; competências até 02/2024"
    verificado_em: "2026-11-30"
  - id: "dp:dp-028"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-007"
    vigencia: compilada
    verificado_em: "2026-11-30"
  - id: "dp:dp-022"
    vigencia: "S-1.3, NT 08/2026"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
bloqueios:
  - "desligamento em 11/2026: GRRF não se aplica; usar o DP-40 (FGTS Digital)"
---
# DP-39 Guia da multa do FGTS (GRRF) · Comércio Fictício Ltda · 11/2026
Estado: BLOQUEADO (competência atual não usa GRRF; redirecionado ao DP-40)

> Exemplo fictício para avaliação do DP-39 (caso de `evaluations/casos/DP-39.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| competência do desligamento (só até 02/2024 passa pela GRRF) | `entradas/competencia.txt` | DP-37 |
| extrato do FGTS para fins rescisórios (pedido com um dia de antecedência) | `entradas/extrato.txt` | parada |
| número do PIS do colaborador | `entradas/pis.txt` | cadastro |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `parada.md`: motivo da parada e o caminho certo.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| competência | 11/2026 | limite da GRRF: 02/2024 | BLOQUEADO |

## Fontes

- `dp:dp-168`: Manual da GRRF e Conectividade Social: processo legado, só para competências até 02/2024 (legado; competências até 02/2024; verificado em 2026-11-30)
- `dp:dp-028`: FGTS Digital, Perguntas Frequentes: recolhimento pelo FGTS Digital desde a competência 03/2024; guia rescisória até 10 dias do desligamento (vigente; verificado em 2026-11-30)
- `dp:dp-007`: Lei 8.036/1990, art. 18: multa de 40% do FGTS na dispensa sem justa causa (20% no acordo) (compilada; verificado em 2026-11-30)
- `dp:dp-022`: eSocial, Tabela 19: motivos de desligamento (S-1.3, NT 08/2026; verificado em 2026-11-30)

## Pendências e lacunas

O POP DP-39 descreve um processo legado.

## Para a contadora decidir

1. Seguir pelo DP-40.
2. Revisar o DP-39 com a Day: marcar como legado (desligamento até 02/2024).

## Estado final

BLOQUEADO: competência atual não usa GRRF; redirecionado ao DP-40.
