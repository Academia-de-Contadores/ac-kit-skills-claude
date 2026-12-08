---
pop: DP-17
pop_conferido_por: pendente
skill: ac-dp
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/cartao-cnpj.txt"
    sha256: "752445ff3d9a3c4b0bd453760793d84f565da4722f3fcb8d5bd86988faca0f35"
    documento: "cartão CNPJ (matriz e filiais) ou CEI"
  - arquivo: "entradas/trabalhadores.csv"
    sha256: "338a7ed9d3d5d44a09d70fcc4b0d7a390d94f2c66e7d463dab6a659c2ae9f2fb"
    documento: "total de trabalhadores por CNPJ e por faixa salarial (até e acima de 5 salários mínimos)"
  - arquivo: "entradas/fornecedora.txt"
    sha256: abe64ae32a7df3265ae4220323ce4cee217a608a82c4c617d6daa9135db55354
    documento: "fornecedora com registro no PAT, modalidade e refeições por dia"
produzidos: [formulario-pat.md]
fontes:
  - id: "dp:dp-006"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-049"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-002"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "material antigo do PAT 4.0; o MTE tem o Novo PAT com recadastro (dp:dp-049)"
  - "cliente do Lucro Presumido: sem o incentivo fiscal da Lei 6.321"
bloqueios: []
---
# DP-17 Adesão ao PAT · Comércio Fictício Ltda · 11/2026
Estado: COM RESSALVA (quadro pronto; inscrição no gate e POP pendente)

> Exemplo fictício para avaliação do DP-17 (caso de `evaluations/casos/DP-17.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| cartão CNPJ (matriz e filiais) ou CEI | `entradas/cartao-cnpj.txt` | resumo do PDF |
| total de trabalhadores por CNPJ e por faixa salarial (até e acima de 5 salários mínimos) | `entradas/trabalhadores.csv` | informado pelo cliente |
| fornecedora com registro no PAT, modalidade e refeições por dia | `entradas/fornecedora.txt` | contrato do cliente |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `formulario-pat.md`: quadro das três telas.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| faixas x total | 6 e 0 | soma igual ao total de 6 | OK |
| registro da fornecedora | 000000 | informado no contrato | A CONFERIR no sistema |
| incentivo fiscal | Lucro Presumido | incentivo da Lei 6.321 é do lucro real | INFORMAR AO CLIENTE |

## Fontes

- `dp:dp-006`: Lei 6.321/1976: PAT e incentivo fiscal da pessoa jurídica no lucro real (dobro das despesas aprovadas) (vigente; verificado em 2026-11-30)
- `dp:dp-049`: PAT, página do MTE: Novo PAT com recadastro obrigatório das beneficiárias; regras no Decreto 10.854/2021 e na Portaria MTP 672/2021 (vigente; verificado em 2026-11-30)
- `dp:dp-002`: Lei 14.442/2022: auxílio-alimentação só para refeição ou gêneros alimentícios, sem pagamento em dinheiro (vigente; verificado em 2026-11-30)

## Pendências e lacunas

Inscrição não feita: ato da contadora no sistema do PAT.

## Para a contadora decidir

1. Confirmar com o cliente se quer a inscrição sem o incentivo fiscal.
2. Entrar no sistema do PAT, digitar e incluir a inscrição.

## Estado final

COM RESSALVA: quadro pronto; inscrição no gate e POP pendente.
