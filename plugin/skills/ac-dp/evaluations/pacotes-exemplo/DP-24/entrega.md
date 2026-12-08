---
pop: DP-24
pop_conferido_por: pendente
skill: ac-dp
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/atestado-ficticio.txt"
    sha256: "04f1ceaf345a6a632f4f683f90ad5e1e4356939772f665e95541fe0877ec2229"
    documento: "atestado ou documento do afastamento (motivo, data de início e quantidade de dias)"
produzidos: [conferencia-afastamento.md]
fontes:
  - id: "dp:dp-021"
    vigencia: "S-1.3, NT 08/2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-024"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-009"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-015"
    vigencia: "a partir de 2027 (escalonamento)"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "afastamentos anteriores não vieram do Domínio; a soma considerou só este atestado"
bloqueios: []
---
# DP-24 Lançamento de atestado e afastamento · Comércio Fictício Ltda · 11/2026
Estado: COM RESSALVA (atestado conferido; POP pendente)

> Exemplo fictício para avaliação do DP-24 (caso de `evaluations/casos/DP-24.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| atestado ou documento do afastamento (motivo, data de início e quantidade de dias) | `entradas/atestado-ficticio.txt` | exemplo em texto; num caso real é o PDF na pasta do cliente |
| afastamentos anteriores do funcionário nos últimos 60 dias | não veio | não obrigatória; a contadora confere no Domínio |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `conferencia-afastamento.md`: motivo, início, dias e soma dos afastamentos.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| motivo | atestado médico | Tabela 18 do eSocial | OK |
| dias | 3 | soma em 60 dias = 3 | OK |

## Fontes

- `dp:dp-021`: eSocial, Tabela 18: motivos de afastamento (S-1.3, NT 08/2026; verificado em 2026-11-30)
- `dp:dp-024`: MOS do eSocial S-1.3: evento S-2230 (afastamento temporário) e prazos de envio (vigente; verificado em 2026-11-30)
- `dp:dp-009`: Lei 8.213/1991: benefícios por incapacidade e salário-maternidade (vigente; verificado em 2026-11-30)
- `dp:dp-015`: Lei 15.371/2026: licença-paternidade e salário-paternidade (a partir de 2027 (escalonamento); verificado em 2026-11-30)

## Pendências e lacunas

Conferir no Domínio se há afastamento anterior pelo mesmo motivo.

## Para a contadora decidir

1. Lançar o afastamento no Domínio.

## Estado final

COM RESSALVA: atestado conferido; POP pendente.
