---
pop: DP-38
pop_conferido_por: pendente
skill: ac-dp
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/tipo.txt"
    sha256: "3f4330f098a44fb99afccdd0fb3ab612da99dc66fd22881d40126bb5a41ad3d0"
    documento: "tipo de rescisão (sem justa causa dá direito ao saque e ao seguro)"
  - arquivo: "entradas/documentos.txt"
    sha256: "840237e2f2a41ab309bce0e75b6e9a55ad9ebff5d5456e24a1f2fd5e1f7e556e"
    documento: "documentos da rescisão entregues ao funcionário (recibo e quitação, requerimento do seguro-desemprego, chave de saque)"
produzidos: [mensagem.md]
fontes:
  - id: "dp:dp-022"
    vigencia: "S-1.3, NT 08/2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-048"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-028"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-083"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "material da Day de 2023 atualizado pelas FAQs do FGTS Digital e do seguro-desemprego"
  - "saque-aniversário não informado"
bloqueios: []
---
# DP-38 Orientação ao funcionário após a rescisão · Comércio Fictício Ltda · 11/2026
Estado: COM RESSALVA (orientação pronta; POP pendente)

> Exemplo fictício para avaliação do DP-38 (caso de `evaluations/casos/DP-38.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| tipo de rescisão (sem justa causa dá direito ao saque e ao seguro) | `entradas/tipo.txt` | DP-37 |
| documentos da rescisão entregues ao funcionário (recibo e quitação, requerimento do seguro-desemprego, chave de saque) | `entradas/documentos.txt` | pasta da rescisão |
| se o funcionário está no saque-aniversário | não veio | não obrigatória |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `mensagem.md`: orientação ao funcionário.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| direito ao saque e ao seguro | sem justa causa | Tabela 19 | OK |

## Fontes

- `dp:dp-022`: eSocial, Tabela 19: motivos de desligamento (S-1.3, NT 08/2026; verificado em 2026-11-30)
- `dp:dp-048`: Seguro-desemprego, Perguntas Frequentes: o trabalhador pede do 7º ao 120º dia depois da dispensa (vigente; verificado em 2026-11-30)
- `dp:dp-028`: FGTS Digital, Perguntas Frequentes: recolhimento pelo FGTS Digital desde a competência 03/2024; guia rescisória até 10 dias do desligamento (vigente; verificado em 2026-11-30)
- `dp:dp-083`: Lei 7.998/1990: seguro-desemprego (vigente; verificado em 2026-11-30)

## Pendências e lacunas

Saque-aniversário não informado (entrada não obrigatória).

## Para a contadora decidir

1. Aprovar a mensagem e mandar à empresa para entregar à funcionária.

## Estado final

COM RESSALVA: orientação pronta; POP pendente.
