---
pop: DPE-04
pop_conferido_por: pendente
skill: ac-dp
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/mes.csv"
    sha256: cb5fd3cd51ef0a3ce458d151328e25e6981892eed246155314fcad4cd4d874ad
    documento: "números do mês: horas extras e saldo do banco de horas por funcionário (fechamento do ponto)"
  - arquivo: "entradas/simulador.txt"
    sha256: "98548b499bdc7c73c181885c82df49b58896756c963ecea829bd2a0576c956a7"
    documento: "custo de pessoal e faturamento do mês, ou o percentual, do simulador do kit"
  - arquivo: "entradas/cct.txt"
    sha256: ed238caddf517ee68523cb2ae117b189bfbf73a853774f860e5dbf927b72149e
    documento: "limites de hora extra e de banco de horas da convenção coletiva"
  - arquivo: "entradas/proposta.txt"
    sha256: b7947c2b7a23c3d939f1d65eea47f12bcc3cb7e741fe169315709fc85ce0aa1c
    documento: "data de fim do acompanhamento escrita na proposta"
produzidos: [segunda-etapa.json, relatorio-mensal.md, encerramento.md, mensagem-orcamento.md]
fontes:
  - id: "dp:dp-014"
    vigencia: "promulgada em 16/10/2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-001"
    vigencia: compilada
    verificado_em: "2026-11-30"
  - id: "dp:dp-036"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: "2026-12-16"
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "números do mês só do ponto e do simulador do kit"
bloqueios: []
---
# DPE-04 Acompanhamento e encerramento do Raio-X 6x1 · Comércio Fictício Ltda · 11/2026
Estado: COM RESSALVA (relatório e encerramento prontos; POP pendente)

> Exemplo fictício para avaliação do DPE-04 (caso de `evaluations/casos/DPE-04.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| números do mês: horas extras e saldo do banco de horas por funcionário (fechamento do ponto) | `entradas/mes.csv` | fechamento do ponto |
| custo de pessoal e faturamento do mês, ou o percentual, do simulador do kit | `entradas/simulador.txt` | resumo do PDF |
| limites de hora extra e de banco de horas da convenção coletiva | `entradas/cct.txt` | resumo do extrato |
| data de fim do acompanhamento escrita na proposta | `entradas/proposta.txt` | proposta aceita |
| férias e desligamentos do mês | não veio | não houve férias nem desligamentos no mês |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `segunda-etapa.json`: saída do script.
- `relatorio-mensal.md`, `encerramento.md` e `mensagem-orcamento.md`.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| custo sobre faturamento | 21% | relatório do simulador (entrada) | OK |
| saldo do banco de horas | +4h00 | limite da CCT: 40 horas | OK |
| segunda etapa | 16/12/2027 | script jornada (proximas_regras) | OK |

## Fontes

- `dp:dp-014`: EC 141/2026: 42 horas semanais e 2 repousos a partir de 16/12/2026 e 40 horas a partir de 16/12/2027, sem redução de salário; cláusulas coletivas incompatíveis perdem efeito em 2 meses (art. 3º) (promulgada em 16/10/2026; verificado em 2026-11-30)
- `dp:dp-001`: CLT: jornada de 8 horas por dia (art. 58) e até 2 horas extras por dia, com adicional de no mínimo 50% (art. 59) (compilada; verificado em 2026-11-30)
- `dp:dp-036`: Mediador do MTE: CCT ou ACT registrada do cliente, com vigência e cláusulas de jornada, compensação e banco de horas (vigente; verificado em 2026-11-30)

## Pendências e lacunas

Nenhuma além do envio pela contadora.

## Para a contadora decidir

1. Revisar e enviar o relatório e o registro de encerramento; criar a tarefa de 16/12/2027.

## Estado final

COM RESSALVA: relatório e encerramento prontos; POP pendente.
