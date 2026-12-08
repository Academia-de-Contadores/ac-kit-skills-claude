---
pop: DP-40
pop_conferido_por: pendente
skill: ac-dp
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/rescisao.csv"
    sha256: "4f2531129ea20409a41f2cab357cfc6c0953bf9bc7d0000ece13f79f6da8135a"
    documento: "rescisão calculada no Domínio com o saldo para fins rescisórios no campo Saldo em banco"
  - arquivo: "entradas/s2299.txt"
    sha256: "6bca37ad1e2900258fc0dde91054cbbd21e8eaef225dcd8995f40cde761f13f0"
    documento: "desligamento enviado ao eSocial (S-2299) e validado"
  - arquivo: "entradas/saldo-fgts.txt"
    sha256: b6295c70e89a70592f4be5a34856d82b46942cdf0fcb4732879c978aef1ae11d
    documento: "saldo do FGTS para fins rescisórios"
produzidos: [calculo-rescisao.json, roteiro.md]
fontes:
  - id: "dp:dp-007"
    vigencia: compilada
    verificado_em: "2026-11-30"
  - id: "dp:dp-022"
    vigencia: "S-1.3, NT 08/2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-028"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-027"
    vigencia: "v1.70 de 12/06/2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-047"
    vigencia: "NO 13/2026 de 19/11/2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-166"
    vigencia: "v1.2 de 03/10/2025"
    verificado_em: "2026-11-30"
  - id: "softwares:DOM-91"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "softwares:DOM-92"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "status do passo 3 marcado [A VALIDAR] no POP"
  - "guia ainda não emitida: ato da contadora no portal"
bloqueios: []
---
# DP-40 Guia rescisória no FGTS Digital · Comércio Fictício Ltda · 11/2026
Estado: COM RESSALVA (multa e vencimento conferidos; guia a emitir no gate)

> Exemplo fictício para avaliação do DP-40 (caso de `evaluations/casos/DP-40.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| rescisão calculada no Domínio com o saldo para fins rescisórios no campo Saldo em banco | `entradas/rescisao.csv` | rescisão do Domínio |
| desligamento enviado ao eSocial (S-2299) e validado | `entradas/s2299.txt` | painel do Domínio |
| saldo do FGTS para fins rescisórios | `entradas/saldo-fgts.txt` | consulta fictícia |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `calculo-rescisao.json`: multa e vencimento.
- `roteiro.md`: passos da receita até os gates.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| multa do FGTS | R$ 2.392,00 | 40% x R$ 5.980,00 | OK |
| vencimento | 2026-11-20 | 10 dias do desligamento | OK |

## Fontes

- `dp:dp-007`: Lei 8.036/1990, art. 18: multa de 40% do FGTS na dispensa sem justa causa (20% no acordo) (compilada; verificado em 2026-11-30)
- `dp:dp-022`: eSocial, Tabela 19: motivos de desligamento (S-1.3, NT 08/2026; verificado em 2026-11-30)
- `dp:dp-028`: FGTS Digital, Perguntas Frequentes: recolhimento pelo FGTS Digital desde a competência 03/2024; guia rescisória até 10 dias do desligamento (vigente; verificado em 2026-11-30)
- `dp:dp-027`: FGTS Digital, Manual de Orientação v1.70: remunerações para fins rescisórios e emissão da guia rescisória (v1.70 de 12/06/2026; verificado em 2026-11-30)
- `dp:dp-047`: FGTS Digital, Nota Orientativa 13/2026: FGTS do 13º e da competência do desligamento (NO 13/2026 de 19/11/2026; verificado em 2026-11-30)
- `dp:dp-166`: FGTS Digital, leiaute das remunerações rescisórias v1.2 (v1.2 de 03/10/2025; verificado em 2026-11-30)
- `softwares:DOM-91`: Domínio: guia de rescisão com saldo incompleto no FGTS Digital (vigente; verificado em 2026-11-30)
- `softwares:DOM-92`: Domínio: guia de rescisão com saldo completo no FGTS Digital (vigente; verificado em 2026-11-30)

## Pendências e lacunas

Guia não emitida: depende do ok da contadora no gate.

## Para a contadora decidir

1. Aprovar a emissão da guia rescisória no FGTS Digital.

## Estado final

COM RESSALVA: multa e vencimento conferidos; guia a emitir no gate.
