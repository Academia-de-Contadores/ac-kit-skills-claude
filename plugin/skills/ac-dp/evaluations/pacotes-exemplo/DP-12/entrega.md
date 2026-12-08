---
pop: DP-12
pop_conferido_por: pendente
skill: ac-dp
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/emprestimos-2026-11.csv"
    sha256: "77e3892889df322964bb11cfa7157421cd49dcecf465cab159eac7410561ed95"
    documento: "arquivo CSV dos empréstimos da competência baixado no Portal do Empregador (Crédito do Trabalhador)"
  - arquivo: "entradas/recibo-folha-2026-11.csv"
    sha256: "8d970517f3a35eb83de18cd6b3249004b9e0a1b96c8ede27acdd84a2f9ee3b75"
    documento: "recibo da folha do mês com o desconto do consignado importado no Domínio"
produzidos: [conferencia-consignado.csv]
fontes:
  - id: "dp:dp-027"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-024"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "softwares:DOM-03"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "margem consignável de 35% citada no POP: LACUNA DE FONTE OFICIAL na base; a IA não calculou a margem"
bloqueios: []
---
# DP-12 Empréstimo consignado · Comércio Fictício Ltda · 11/2026
Estado: COM RESSALVA (desconto do recibo igual ao CSV; POP pendente e margem sem fonte)

> Exemplo fictício para avaliação do DP-12 (caso de `evaluations/casos/DP-12.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| arquivo CSV dos empréstimos da competência baixado no Portal do Empregador (Crédito do Trabalhador) | `entradas/emprestimos-2026-11.csv` | 1 empréstimo em aberto |
| recibo da folha do mês com o desconto do consignado importado no Domínio | `entradas/recibo-folha-2026-11.csv` | trecho do recibo em PDF |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `conferencia-consignado.csv`: CSV do portal x recibo, por funcionário.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| Funcionária Fictícia Cinco | R$ 180,00 (parcela 3/24) | CSV do portal igual ao recibo | OK |

## Fontes

- `dp:dp-027`: FGTS Digital, Manual de Orientação v1.70: consignado do Crédito do Trabalhador recolhido pela guia do FGTS Digital a partir da competência 02/2026 (vigente; verificado em 2026-11-30)
- `dp:dp-024`: MOS do eSocial S-1.3: informação do empréstimo consignado na remuneração do trabalhador (S-1200) (vigente; verificado em 2026-11-30)
- `softwares:DOM-03`: Central de Soluções Domínio, Folha: importação e lançamento de rubricas na folha (vigente; verificado em 2026-11-30)

## Pendências e lacunas

LACUNA DE FONTE OFICIAL: margem consignável (35% no POP). Remuneração do mês não veio (entrada não obrigatória).

## Para a contadora decidir

1. Confirmar que a importação no Domínio está certa e seguir para o DP-11.
2. Indicar à base a norma da margem do Crédito do Trabalhador para fechar a lacuna.

## Estado final

COM RESSALVA: desconto do recibo igual ao CSV; POP pendente e margem sem fonte.
