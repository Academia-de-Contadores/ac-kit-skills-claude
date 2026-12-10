---
pop: DP-04
pop_conferido_por: pendente
skill: ac-dp
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/vaga.csv"
    sha256: 77ef181de6d213fc21043b22a2d576bbf770d13303d30a67b485712625e6a2d9
    documento: "dados da vaga: função, CBO, salário combinado, jornada e dia de pagamento"
  - arquivo: "entradas/contrato.txt"
    sha256: "119ee00f108245ba2c6385dfe14d7e00be47e15fa88a4a60bb5bf4bfee98ccac"
    documento: "tipo de contrato pretendido (mensalista, horista, prazo determinado)"
  - arquivo: "entradas/horista.csv"
    sha256: "c43e38fffc73c03c68848a89dec872de320f61f2e028ad4794bad5d2c086614c"
    documento: "para horista: salário-hora, horas do mês, dias úteis, domingos e feriados"
produzidos: [calculo-dsr.json, mensagem.md]
fontes:
  - id: "dp:dp-081"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-001"
    vigencia: compilada
    verificado_em: "2026-11-30"
  - id: "dp:dp-036"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-038"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-035"
    vigencia: "2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-014"
    vigencia: "promulgada em 16/10/2026"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "CCT do cliente não veio: piso e benefícios não conferidos"
  - "art. 7º da Lei 605 não lido no texto oficial pela base"
bloqueios: []
---
# DP-04 Orientação antes da admissão · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (DSR conferido pelo script; POP pendente e CCT não conferida)

> Exemplo fictício para avaliação do DP-04 (caso de `evaluations/casos/DP-04.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| dados da vaga: função, CBO, salário combinado, jornada e dia de pagamento | `entradas/vaga.csv` | informado pelo cliente |
| tipo de contrato pretendido (mensalista, horista, prazo determinado) | `entradas/contrato.txt` | informado pelo cliente |
| para horista: salário-hora, horas do mês, dias úteis, domingos e feriados | `entradas/horista.csv` | exemplo do POP |
| CCT da categoria (piso, benefícios, jornada, banco de horas, regras de experiência) | não veio | não obrigatória |
| quadro de empregados que fazem a mesma função, com salário e tempo de casa por código (para checar equiparação) | não veio | não obrigatória; sem ela não há alerta de equiparação |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `calculo-dsr.json`: saída do script.
- `mensagem.md`: orientação pronta para a contadora aprovar.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| DSR | exemplo do POP R$ 163,78 | R$ 1.105,50 / 27 x 4 | OK |

## Fontes

- `dp:dp-081`: Lei 605/1949, art. 7º: repouso semanal remunerado; o mensalista já tem o DSR no salário e o horista recebe à parte (vigente; verificado em 2026-11-30)
- `dp:dp-001`: CLT: equiparação salarial (art. 461), contrato de experiência (art. 445) e exame admissional (art. 168) (compilada; verificado em 2026-11-30)
- `dp:dp-036`: Mediador do MTE: CCT ou ACT do cliente (piso, benefícios, jornada e experiência) (vigente; verificado em 2026-11-30)
- `dp:dp-038`: CBO: código da ocupação do cargo (vigente; verificado em 2026-11-30)
- `dp:dp-035`: Decreto 12.797/2025: salário mínimo de R$ 1.621,00 em 2026 (2026; verificado em 2026-11-30)
- `dp:dp-014`: EC 141/2026: fim da escala 6x1; 42 horas semanais com 2 repousos depois de 2 meses da promulgação (16/12/2026) e 40 horas depois de mais 1 ano (16/12/2027) (promulgada em 16/10/2026; verificado em 2026-11-30)

## Pendências e lacunas

CCT e quadro de colegas na função não vieram (entradas não obrigatórias).

## Para a contadora decidir

1. Aprovar e enviar a orientação ao cliente.

## Estado final

COM RESSALVA: DSR conferido pelo script; POP pendente e CCT não conferida.
