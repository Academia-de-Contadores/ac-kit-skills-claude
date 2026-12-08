---
pop: DP-20
pop_conferido_por: pendente
skill: ac-dp
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/empregada.csv"
    sha256: fccd7b4f52539db58d94295304af5321f0846c77e448d70e19f722bc61272902
    documento: "dados pessoais e trabalhistas da empregada (CPF, CTPS, endereço)"
  - arquivo: "entradas/exames.txt"
    sha256: b8a36a616f79c72e6ba058a75fda29211e384441985872e1738c58f4705e2cb7
    documento: "exame de sangue e ultrassom anexos"
  - arquivo: "entradas/pedido-demissao.txt"
    sha256: ead740eed9bfc7aa60ce456229d1be9884d8a18fedbcf0050959e777412822d1
    documento: "data do pedido de demissão"
produzidos: [solicitacao.md]
fontes:
  - id: "dp:dp-043"
    vigencia: "última atualização do livro: Res. 225/2025"
    verificado_em: "2026-11-30"
  - id: "dp:dp-009"
    vigencia: compilada
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "LACUNA DE FONTE OFICIAL: ADCT, art. 10, II, b (Constituição fora da base)"
  - "Súmula 244 do TST não lida no texto pela base"
bloqueios: []
---
# DP-20 Solicitação de reintegração de gestante · Comércio Fictício Ltda · 11/2026
Estado: COM RESSALVA (solicitação preenchida; lacuna de fonte e POP pendente)

> Exemplo fictício para avaliação do DP-20 (caso de `evaluations/casos/DP-20.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| dados pessoais e trabalhistas da empregada (CPF, CTPS, endereço) | `entradas/empregada.csv` | cadastro |
| exame de sangue e ultrassom anexos | `entradas/exames.txt` | sem dado de saúde no pacote |
| data do pedido de demissão | `entradas/pedido-demissao.txt` | cadastro |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `solicitacao.md`: solicitação preenchida para assinatura.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| anexos | exame e ultrassom | datas depois do pedido de demissão | OK |

## Fontes

- `dp:dp-043`: TST, Súmula 244: garantia provisória de emprego da gestante, mesmo quando o empregador não sabia da gravidez (última atualização do livro: Res. 225/2025; verificado em 2026-11-30)
- `dp:dp-009`: Lei 8.213/1991: salário-maternidade, para o encaminhamento depois da reintegração (DP-24) (compilada; verificado em 2026-11-30)

## Pendências e lacunas

LACUNA DE FONTE OFICIAL: o artigo do ADCT citado no modelo não está na base.

## Para a contadora decidir

1. Aprovar a solicitação e combinar a entrega por protocolo.

## Estado final

COM RESSALVA: solicitação preenchida; lacuna de fonte e POP pendente.
