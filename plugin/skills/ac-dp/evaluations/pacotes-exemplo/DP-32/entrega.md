---
pop: DP-32
pop_conferido_por: pendente
skill: ac-dp
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/pedido.txt"
    sha256: "80efa48f6f5fc6f6b0cd196dccd52eb3828b79d3fe992ac4a7aca8fb5b8e6e9e"
    documento: "valor do pró-labore"
  - arquivo: "entradas/tipo.txt"
    sha256: "79f8fb047162e620815c732abd34d2d75504490da89ded8f1a3a80d8a1873c71"
    documento: "tipo de pró-labore: fixo ou com Fator R (e faturamento do mês)"
produzidos: [calculo-pro-labore.json, mensagem.md]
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
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "texto da Day com valores antigos; a mensagem usa os de 2026 do script"
bloqueios: []
---
# DP-32 Mensagem de pró-labore · Comércio Fictício Ltda · 11/2026
Estado: COM RESSALVA (mensagem com números de 2026 do script; POP pendente)

> Exemplo fictício para avaliação do DP-32 (caso de `evaluations/casos/DP-32.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| valor do pró-labore | `entradas/pedido.txt` | pedido da contadora |
| tipo de pró-labore: fixo ou com Fator R (e faturamento do mês) | `entradas/tipo.txt` | cliente do Presumido |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `calculo-pro-labore.json`: saída do script.
- `mensagem.md`: mensagem preenchida, pronta para a contadora aprovar.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| INSS | - | 11% x R$ 3.000,00 = R$ 330,00 | OK |
| IRRF | - | R$ 0,00 (redução da Lei 15.270) | OK |
| vencimento | dia 20 | 2026-12-20 | OK |

## Fontes

- `dp:dp-008`: Lei 8.212/1991: contribuinte individual, 11% retidos do pró-labore (art. 21 e art. 30, § 4º) e 20% da empresa (art. 22, III) (vigente; verificado em 2026-11-30)
- `dp:dp-033`: INSS 2026: teto do salário de contribuição (2026-01-01 a 2026-12-31; verificado em 2026-11-30)
- `dp:dp-034`: tabela mensal do IRRF 2026 (2026-01-01 a 2026-12-31; verificado em 2026-11-30)
- `comum:dp-013`: Lei 15.270/2025: redução mensal do IR até R$ 5.000,00 (vigente; verificado em 2026-11-30)
- `dp:dp-035`: Decreto 12.797/2025: salário mínimo de R$ 1.621,00 em 2026 (o pró-labore não fica abaixo dele, regra do POP DP-34) (2026; verificado em 2026-11-30)
- `dp:dp-066`: Domínio Folha, cadastrar contribuinte: sócio com pró-labore na categoria eSocial 723 (vigente; verificado em 2026-11-30)
- `comum:FED-13`: LC 123/2006, art. 18, §§ 5º-J e 5º-M: Fator R de 28% (vigente; verificado em 2026-11-30)

## Pendências e lacunas

Cliente do Presumido: a empresa também paga 20% de CPP sobre o pró-labore (o script mostra com --anexo FORA); a mensagem da Day não fala disso.

## Para a contadora decidir

1. Aprovar e enviar a mensagem ao cliente.

## Estado final

COM RESSALVA: mensagem com números de 2026 do script; POP pendente.
