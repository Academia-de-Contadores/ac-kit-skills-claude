---
pop: DPE-01
pop_conferido_por: pendente
skill: ac-dp
cliente: "Escritório Fictício de Contabilidade"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/carteira.csv"
    sha256: a93d6b08621dca9e9c6514da2d28e0a379f313a82c62aec91dd9a9dab5c95542
    documento: "carteira de clientes com empregado registrado: empregados, CCT e escala mais comum"
  - arquivo: "entradas/cct-comercio.txt"
    sha256: "3b703d07c62e4edb288d1c151bf6abe2b001da406c482ac2208d51c93d2e47e8"
    documento: "CCT de cada cliente (extrato do Mediador)"
produzidos: [jornada-comercio.json, jornada-tech.json, classificacao-carteira.csv, mensagens.md]
fontes:
  - id: "dp:dp-014"
    vigencia: "promulgada em 16/10/2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-001"
    vigencia: compilada
    verificado_em: "2026-11-30"
  - id: "dp:dp-081"
    vigencia: compilada
    verificado_em: "2026-11-30"
  - id: "dp:dp-036"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: "2026-12-16"
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "grupos A, B e C: regra proposta pela IA a partir do script; a Day confirma"
  - "CCT da Tech não informada"
bloqueios: []
---
# DPE-01 Classificação da carteira (Raio-X 6x1) · Escritório Fictício de Contabilidade · 11/2026
Estado: COM RESSALVA (planilha e mensagens prontas; grupos como proposta e POP pendente)

> Exemplo fictício para avaliação do DPE-01 (caso de `evaluations/casos/DPE-01.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| carteira de clientes com empregado registrado: empregados, CCT e escala mais comum | `entradas/carteira.csv` | modelo preenchido |
| CCT de cada cliente (extrato do Mediador) | `entradas/cct-comercio.txt` | resumo do extrato |
| dados da folha do cliente (número de empregados) quando a folha é do escritório | não veio | não obrigatória; empregados informados na carteira |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `jornada-*.json`: saída do script para cada escala.
- `classificacao-carteira.csv`: planilha com grupo e prioridade.
- `mensagens.md`: mensagem de cada cliente.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| Comércio | 6x1, 39h00 por semana, 1 repouso(s) | script: não atende os 2 repousos de 16/12/2026 | grupo A (proposta) |
| Tech | 5x2, 40h00 por semana, 2 repouso(s) | script: atende 16/12/2026 e 16/12/2027 | grupo C (proposta) |
| CCT da Tech | não informada | Mediador (contadora) | A CONFERIR |

## Fontes

- `dp:dp-014`: EC 141/2026: 42 horas semanais e 2 repousos a partir de 16/12/2026 e 40 horas a partir de 16/12/2027, sem redução de salário; cláusulas coletivas incompatíveis perdem efeito em 2 meses (art. 3º) (promulgada em 16/10/2026; verificado em 2026-11-30)
- `dp:dp-001`: CLT: jornada de 8 horas por dia (art. 58) e até 2 horas extras por dia, com adicional de no mínimo 50% (art. 59) (compilada; verificado em 2026-11-30)
- `dp:dp-081`: Lei 605/1949: repouso semanal remunerado de 24 horas (art. 1º), a regra de 1 repouso que vale até 15/12/2026 (compilada; verificado em 2026-11-30)
- `dp:dp-036`: Mediador do MTE: CCT ou ACT registrada do cliente, com vigência e cláusulas de jornada, compensação e banco de horas (vigente; verificado em 2026-11-30)

## Pendências e lacunas

CCT da Tech. Envio das mensagens pela contadora.

## Para a contadora decidir

1. Revisar e enviar as mensagens, uma a uma.
2. Pedir a CCT à Tech.

## Estado final

COM RESSALVA: planilha e mensagens prontas; grupos como proposta e POP pendente.
