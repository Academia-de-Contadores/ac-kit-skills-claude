---
pop: DP-16
pop_conferido_por: pendente
skill: ac-dp
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: BLOQUEADO
entradas:
  - arquivo: "entradas/pedido.txt"
    sha256: "293429e62c250d2f957a84618146538b2a34bc731d64f202721276f3f8bb8e9e"
    documento: "competência pedida para a SEFIP/GFIP"
  - arquivo: "entradas/motivo.txt"
    sha256: bcb00964a633c81baa6773dc5fda4c48a71284805f5f7b431c4fbf175e99fa57
    documento: "motivo da geração (competência anterior a 03/2024, retificação ou pedido do cliente)"
produzidos: [parada.md]
fontes:
  - id: "dp:dp-063"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "softwares:DOM-90"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-028"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-027"
    vigencia: "v1.70 de 12/06/2026"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
bloqueios:
  - "competência 11/2026 posterior a 02/2024: SEFIP/GFIP mensal não se aplica; usar a guia mensal do FGTS Digital"
---
# DP-16 Geração da SEFIP e da GFIP · Tech Fictícia Ltda · 11/2026
Estado: BLOQUEADO (competência atual não tem SEFIP; redirecionado ao FGTS Digital)

> Exemplo fictício para avaliação do DP-16 (caso de `evaluations/casos/DP-16.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| competência pedida para a SEFIP/GFIP | `entradas/pedido.txt` | pedido do analista |
| motivo da geração (competência anterior a 03/2024, retificação ou pedido do cliente) | `entradas/motivo.txt` | não é retificação de competência antiga |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `parada.md`: motivo da parada e o caminho certo.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| competência | 11/2026 | limite da SEFIP mensal: 02/2024 | BLOQUEADO |

## Fontes

- `dp:dp-063`: Domínio Folha, Como gerar arquivo GFIP: a SEFIP/GFIP mensal vale só até a competência 02/2024; de 03/2024 em diante a guia mensal sai pelo FGTS Digital (vigente; verificado em 2026-11-30)
- `softwares:DOM-90`: Domínio: emitir a guia mensal no FGTS Digital (o caminho atual) (vigente; verificado em 2026-11-30)
- `dp:dp-028`: FGTS Digital, Perguntas Frequentes: guia mensal até o dia 20 do mês seguinte (vigente; verificado em 2026-11-30)
- `dp:dp-027`: FGTS Digital, Manual de Orientação v1.70 (v1.70 de 12/06/2026; verificado em 2026-11-30)

## Pendências e lacunas

O POP DP-16 descreve um processo legado; a Day precisa decidir se ele vira POP de retificação antiga.

## Para a contadora decidir

1. Confirmar o redirecionamento para a guia mensal do FGTS Digital.
2. Revisar o POP DP-16 com a Day: marcar como legado (só competência até 02/2024).

## Estado final

BLOQUEADO: competência atual não tem SEFIP; redirecionado ao FGTS Digital.
