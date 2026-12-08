---
pop: DP-22
pop_conferido_por: pendente
skill: ac-dp
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/cnpj.txt"
    sha256: "321e559982f56935227ca4b83f89b81650849e0bbcae13c0975334db18cf0c27"
    documento: "CNPJ da matriz ou CEI ou CNO da empresa"
  - arquivo: "entradas/trabalhadores.csv"
    sha256: "338a7ed9d3d5d44a09d70fcc4b0d7a390d94f2c66e7d463dab6a659c2ae9f2fb"
    documento: "total de trabalhadores por CNPJ e por faixa salarial (até e acima de 5 salários mínimos)"
  - arquivo: "entradas/fornecedora.txt"
    sha256: "985dfadad87ed02bf35258dca779f52cc33364a2f217fcd699407f31824cbea1"
    documento: "fornecedora com registro no PAT, modalidade e refeições por dia"
produzidos: [consulta.md, roteiro-inscricao.md]
fontes:
  - id: "dp:dp-006"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-049"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "endereço do sistema do PAT sem fonte na base (LACUNA DE FONTE OFICIAL)"
  - "3ª tela marcada [A VALIDAR] no POP"
  - "Novo PAT com recadastro (dp:dp-049)"
bloqueios: []
---
# DP-22 Consulta e inscrição no PAT · Comércio Fictício Ltda · 11/2026
Estado: COM RESSALVA (consulta registrada; inscrição depende do cliente e do gate)

> Exemplo fictício para avaliação do DP-22 (caso de `evaluations/casos/DP-22.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| CNPJ da matriz ou CEI ou CNO da empresa | `entradas/cnpj.txt` | cadastro do cliente |
| total de trabalhadores por CNPJ e por faixa salarial (até e acima de 5 salários mínimos) | `entradas/trabalhadores.csv` | informado pelo cliente |
| fornecedora com registro no PAT, modalidade e refeições por dia | `entradas/fornecedora.txt` | contrato do cliente |
| acesso ao sistema do PAT (CPF e senha da contadora ou do responsável; a IA não recebe a senha) | não veio | login fica com a contadora; não entra no pacote |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `consulta.md`: resultado da consulta.
- `roteiro-inscricao.md`: passos até o gate.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| situação | não inscrita | consulta da contadora | OK |
| faixas x total | 6 e 0 | soma igual a 6 | OK |

## Fontes

- `dp:dp-006`: Lei 6.321/1976: PAT e incentivo fiscal da pessoa jurídica no lucro real (dobro das despesas aprovadas) (vigente; verificado em 2026-11-30)
- `dp:dp-049`: PAT, página do MTE: Novo PAT com recadastro obrigatório das beneficiárias; regras no Decreto 10.854/2021 e na Portaria MTP 672/2021 (vigente; verificado em 2026-11-30)

## Pendências e lacunas

LACUNA DE FONTE OFICIAL: endereço do sistema de inscrição do PAT. Inscrição depende da decisão do cliente.

## Para a contadora decidir

1. Perguntar ao cliente se quer a inscrição.
2. Se sim, aprovar Incluir Inscrição no sistema do PAT.

## Estado final

COM RESSALVA: consulta registrada; inscrição depende do cliente e do gate.
