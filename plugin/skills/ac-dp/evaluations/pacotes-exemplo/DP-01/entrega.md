---
pop: DP-01
pop_conferido_por: pendente
skill: ac-dp
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/documentos-dp02.txt"
    sha256: bb4670e030f2f4b30063f3687305ff6e10698f9a5852d3c9617cbb2a2feaa2e1
    documento: "documentos do funcionário pelo checklist DP-02"
  - arquivo: "entradas/ficha-dp03.csv"
    sha256: ad8eefa79b463ab22584fb12c8dcfdf11f6ba47fddaaacb28a5e499525a35cfa
    documento: "ficha de cadastro DP-03 preenchida"
  - arquivo: "entradas/dados-admissao.csv"
    sha256: c6514c979defb11bc9cddd52fb393d263a84039a18355647a3d0d6288d85ebf1
    documento: "dados do contrato: data de admissão, função, salário, horário, vale-transporte (linhas e valor) e prazo da experiência"
  - arquivo: "entradas/aso.txt"
    sha256: a2b0e5184c3c856aac0b972f4c50afca3bf1469a77fb80d6ef71055450862486
    documento: "ASO admissional apto"
produzidos: [checklist-admissao.md]
fontes:
  - id: "dp:dp-001"
    vigencia: compilada
    verificado_em: "2026-11-30"
  - id: "dp:dp-016"
    vigencia: "S-1.3, NT 08/2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-018"
    vigencia: "S-1.3, NT 08/2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-038"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-036"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-035"
    vigencia: "2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-089"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-014"
    vigencia: "promulgada em 16/10/2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-088"
    vigencia: "alterada pelas IN MTP 2 e 3 de dez/2022"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "CCT do cliente não veio: piso da categoria não conferido"
  - "artigos da CLT não lidos no texto oficial pela base"
bloqueios: []
---
# DP-01 Admissão de funcionário · Comércio Fictício Ltda · 11/2026
Estado: COM RESSALVA (admissão conferida; piso da CCT pendente e POP não conferido pela Day)

> Exemplo fictício para avaliação do DP-01 (caso de `evaluations/casos/DP-01.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| documentos do funcionário pelo checklist DP-02 | `entradas/documentos-dp02.txt` | documentos fictícios |
| ficha de cadastro DP-03 preenchida | `entradas/ficha-dp03.csv` | ficha DP-03 |
| dados do contrato: data de admissão, função, salário, horário, vale-transporte (linhas e valor) e prazo da experiência | `entradas/dados-admissao.csv` | informado pelo cliente |
| ASO admissional apto | `entradas/aso.txt` | resumo do PDF; sem dado de saúde além do resultado |
| CCT ou acordo do sindicato da categoria | não veio | não obrigatória; sem ela o piso não é conferido |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `checklist-admissao.md`: cada item do POP como feito ou faltando.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| salário x mínimo | R$ 2.300,00 | acima de R$ 1.621,00 (dp:dp-035) | OK |
| ASO x admissão | 13/11 e 16/11/2026 | até 2 dias | OK |
| experiência | 45+45 | até 90 dias | OK |

## Fontes

- `dp:dp-001`: CLT: registro do empregado (art. 41), contrato de experiência de até 90 dias com uma prorrogação (arts. 445 e 451) e exame médico admissional (art. 168) (compilada; verificado em 2026-11-30)
- `dp:dp-016`: leiautes do eSocial S-1.3: evento S-2200 (admissão) (S-1.3, NT 08/2026; verificado em 2026-11-30)
- `dp:dp-018`: eSocial, Tabela 01: categoria do trabalhador (101 empregado geral) (S-1.3, NT 08/2026; verificado em 2026-11-30)
- `dp:dp-038`: CBO: código da ocupação do cargo (vigente; verificado em 2026-11-30)
- `dp:dp-036`: Mediador do MTE: CCT ou ACT do cliente (piso, benefícios, jornada e experiência) (vigente; verificado em 2026-11-30)
- `dp:dp-035`: Decreto 12.797/2025: salário mínimo de R$ 1.621,00 em 2026 (2026; verificado em 2026-11-30)
- `dp:dp-089`: Normas Regulamentadoras vigentes: NR-7 (exame médico admissional e ASO) (vigente; verificado em 2026-11-30)
- `dp:dp-014`: EC 141/2026: fim da escala 6x1; 42 horas semanais com 2 repousos depois de 2 meses da promulgação (16/12/2026) e 40 horas depois de mais 1 ano (16/12/2027) (promulgada em 16/10/2026; verificado em 2026-11-30)
- `dp:dp-088`: IN MTP 2/2021: procedimentos da fiscalização do registro de empregados (alterada pelas IN MTP 2 e 3 de dez/2022; verificado em 2026-11-30)

## Pendências e lacunas

CCT do sindicato não veio (entrada não obrigatória).

## Para a contadora decidir

1. Conferir o piso da CCT e liberar o lançamento no Domínio (DP-09).

## Estado final

COM RESSALVA: admissão conferida; piso da CCT pendente e POP não conferido pela Day.
