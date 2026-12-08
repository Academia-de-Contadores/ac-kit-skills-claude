---
pop: DP-34
pop_conferido_por: pendente
skill: ac-dp
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/planilha-fiscal.csv"
    sha256: "632958253b773e4139fba0c75309ad108dc36c96d636ccfd2a8e0e6b9aa3b07d"
    documento: "valores do pró-labore passados pelo Fiscal na planilha"
  - arquivo: "entradas/fator-r-12m.csv"
    sha256: d6d3b88f8613da7791566c364c05d93ab09f188c5ef9c50325c92ec27c76f9dd
    documento: "folha de salários e receita bruta dos 12 meses anteriores (Fator R)"
  - arquivo: "entradas/recibo-pro-labore-2026-11.csv"
    sha256: "564e4aaabf7949f66dac298cdb241bb5f10ba8d2916bf2492099a026c4174cb9"
    documento: "recibo de pró-labore calculado no Domínio"
produzidos: [calculo-fator-r.json, calculo-pro-labore.json]
fontes:
  - id: "dp:dp-008"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-033"
    vigencia: "2026-01-01 a 2026-12-31"
    verificado_em: "2026-11-30"
  - id: "dp:dp-034"
    vigencia: "2026-01-01 a 2026-12-31"
    verificado_em: "2026-11-30"
  - id: "comum:dp-013"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-035"
    vigencia: "2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-066"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "comum:FED-13"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-031"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "comum:RFB-28"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "a folha dos 12 meses do Fator R inclui encargos; o Fiscal confere a soma no PGDAS-D"
  - "artigos da LC 123 e da Lei 8.212 não lidos no texto oficial pela base"
bloqueios: []
---
# DP-34 Pró-labore com Fator R · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (Fator R acima de 28% e recibo igual ao script; POP pendente)

> Exemplo fictício para avaliação do DP-34 (caso de `evaluations/casos/DP-34.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| valores do pró-labore passados pelo Fiscal na planilha | `entradas/planilha-fiscal.csv` | planilha do Fiscal |
| folha de salários e receita bruta dos 12 meses anteriores (Fator R) | `entradas/fator-r-12m.csv` | valores fictícios |
| recibo de pró-labore calculado no Domínio | `entradas/recibo-pro-labore-2026-11.csv` | valores do recibo em PDF |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `calculo-fator-r.json` e `calculo-pro-labore.json`: saídas do script, com memória e fontes.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| Fator R | - | 0.29 contra 0.28 | Anexo III |
| INSS | R$ 554,40 | R$ 554,40 | OK |
| IRRF | R$ 14,32 | R$ 14,32 | OK |
| mínimo | R$ 5.040,00 | acima de R$ 1.621,00 | OK |

## Fontes

- `dp:dp-008`: Lei 8.212/1991: contribuinte individual, 11% retidos do pró-labore (art. 21 e art. 30, § 4º) e 20% da empresa (art. 22, III) (vigente; verificado em 2026-11-30)
- `dp:dp-033`: INSS 2026: teto do salário de contribuição (2026-01-01 a 2026-12-31; verificado em 2026-11-30)
- `dp:dp-034`: tabela mensal do IRRF 2026 (2026-01-01 a 2026-12-31; verificado em 2026-11-30)
- `comum:dp-013`: Lei 15.270/2025: redução mensal do IR até R$ 5.000,00 (vigente; verificado em 2026-11-30)
- `dp:dp-035`: Decreto 12.797/2025: salário mínimo de R$ 1.621,00 em 2026 (o pró-labore não fica abaixo dele, regra do POP DP-34) (2026; verificado em 2026-11-30)
- `dp:dp-066`: Domínio Folha, cadastrar contribuinte: sócio com pró-labore na categoria eSocial 723 (vigente; verificado em 2026-11-30)
- `comum:FED-13`: LC 123/2006, art. 18, §§ 5º-J e 5º-M: Fator R de 28% e Anexo III ou V (vigente; verificado em 2026-11-30)
- `dp:dp-031`: DCTFWeb, Guia Rápido: antes, os eventos de fechamento do eSocial; entrega até o dia 15 e DARF até o dia 20 (vigente; verificado em 2026-11-30)
- `comum:RFB-28`: IN RFB 2.320/2026: acesso ao e-CAC e procurações; nenhuma automação no e-CAC, a contadora faz o ato (vigente; verificado em 2026-11-30)

## Pendências e lacunas

Atos no Domínio, no eSocial e no e-CAC ainda não feitos.

## Para a contadora decidir

1. Alterar o pró-labore no Domínio, calcular, enviar eventos e emitir a guia no e-CAC.

## Estado final

COM RESSALVA: Fator R acima de 28% e recibo igual ao script; POP pendente.
