---
pop: DP-42
pop_conferido_por: pendente
skill: ac-dp
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/rescisao.txt"
    sha256: "18382ffcc13e7c07c0877fc95df4ff1491e437f31774107ac15a06bc9a6a8d80"
    documento: "tipo de rescisão e data em que o saque fica disponível"
produzidos: [guia.md]
fontes:
  - id: "dp:dp-007"
    vigencia: compilada
    verificado_em: "2026-11-30"
  - id: "dp:dp-028"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "art. 20 da Lei 8.036 não lido no texto oficial pela base"
bloqueios: []
---
# DP-42 Saque do FGTS pelo aplicativo · Comércio Fictício Ltda · 11/2026
Estado: COM RESSALVA (guia pronto; POP pendente)

> Exemplo fictício para avaliação do DP-42 (caso de `evaluations/casos/DP-42.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| tipo de rescisão e data em que o saque fica disponível | `entradas/rescisao.txt` | DP-37 e DP-40 |
| se o funcionário tem conta na Caixa e e-mail a que tenha acesso | não veio | não obrigatória |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `guia.md`: passo a passo para o funcionário.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| direito ao saque | sem justa causa | Lei 8.036, art. 20 | OK |

## Fontes

- `dp:dp-007`: Lei 8.036/1990: saque do FGTS nas hipóteses de movimentação da conta (art. 20) (compilada; verificado em 2026-11-30)
- `dp:dp-028`: FGTS Digital, Perguntas Frequentes: recolhimento pelo FGTS Digital desde a competência 03/2024; guia rescisória até 10 dias do desligamento (vigente; verificado em 2026-11-30)

## Pendências e lacunas

Nenhuma além da aprovação.

## Para a contadora decidir

1. Aprovar o guia e mandar à empresa.

## Estado final

COM RESSALVA: guia pronto; POP pendente.
