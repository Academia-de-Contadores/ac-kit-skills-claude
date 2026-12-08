---
pop: DP-05
pop_conferido_por: pendente
skill: ac-dp
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/jornada.csv"
    sha256: "16602a37d3a10b6a2bd9f77362ba2c3da574106df8d4076ee318411a0d15e306"
    documento: "jornada atual por função (dias, entrada, saída e intervalo)"
  - arquivo: "entradas/cct.txt"
    sha256: "10bbd6ab75a0911f0f99b9f609e32a9606f73a84cc83d64ca21b598a6322c5aa"
    documento: "CCT do cliente com as cláusulas de jornada, compensação, banco de horas e intervalo"
  - arquivo: "entradas/empregados.txt"
    sha256: a3f32609e0abdeba6b795213e13c0ab4598a0fea57e2dc4450d306369bb61ef2
    documento: "número de empregados do cliente (controle de ponto obrigatório acima de 20)"
produzidos: [jornada-hoje.json, jornada-16-12-2026.json, parecer.md, minuta-banco-de-horas.md]
fontes:
  - id: "dp:dp-001"
    vigencia: compilada
    verificado_em: "2026-11-30"
  - id: "dp:dp-014"
    vigencia: "promulgada em 16/10/2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-040"
    vigencia: "compilada em 21/07/2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-036"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-044"
    vigencia: "NT 08/2026 de 24/11/2026"
    verificado_em: "2026-11-30"
  - id: "societario:FED-09"
    vigencia: compilada
    verificado_em: "2026-11-30"
  - id: "dp:dp-002"
    vigencia: "texto original"
    verificado_em: "2026-11-30"
reverificar_em: "2026-12-16"
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "arts. 71 e 74 da CLT não lidos no texto oficial pela base"
  - "reverificar em 16/12/2026 (EC 141/2026)"
bloqueios: []
---
# DP-05 Jornada e banco de horas · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (parecer e minuta prontos; POP pendente)

> Exemplo fictício para avaliação do DP-05 (caso de `evaluations/casos/DP-05.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| jornada atual por função (dias, entrada, saída e intervalo) | `entradas/jornada.csv` | informada pelo cliente |
| CCT do cliente com as cláusulas de jornada, compensação, banco de horas e intervalo | `entradas/cct.txt` | extrato do Mediador (fictício) |
| número de empregados do cliente (controle de ponto obrigatório acima de 20) | `entradas/empregados.txt` | cadastro |
| acordos de compensação ou banco de horas já assinados | não veio | não há acordo assinado ainda |
| espelhos de ponto do mês, quando a dúvida for de hora extra ou intervalo | não veio | não obrigatória: a dúvida não é de hora extra do mês |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `jornada-hoje.json` e `jornada-16-12-2026.json`: saída do script.
- `parecer.md`: mensagem ao cliente.
- `minuta-banco-de-horas.md`: acordo individual.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| semana | 40h00 | script, limite 44h00 hoje | OK |
| 16/12/2026 | 40h00 e 2 folgas | limite 42h00 e 2 folgas | OK |
| banco de horas | acordo individual | até 6 meses (art. 59, § 5º) | OK |
| intervalo | 1 hora | art. 71 (não lido pela base) | A CONFERIR |

## Fontes

- `dp:dp-001`: CLT: jornada de 8 horas e 44 semanais (art. 58), até 2 horas extras, compensação e banco de horas (art. 59, §§ 2º, 5º e 6º), tempo parcial (art. 58-A), 12x36 (art. 59-A), dispensa de controle (art. 62), interjornada (art. 66), intervalo (art. 71) e registro do horário (art. 74) (compilada; verificado em 2026-11-30)
- `dp:dp-014`: EC 141/2026: 42 horas semanais e 2 repousos a partir de 16/12/2026 e 40 horas a partir de 16/12/2027, sem redução de salário; cláusulas coletivas incompatíveis perdem efeito em 2 meses (art. 3º) (promulgada em 16/10/2026; verificado em 2026-11-30)
- `dp:dp-040`: Portaria MTP 671/2021 compilada: registro e controle de ponto (REP) (compilada em 21/07/2026; verificado em 2026-11-30)
- `dp:dp-036`: Mediador do MTE: CCT ou ACT registrada do cliente, com vigência e cláusulas de jornada, compensação e banco de horas (vigente; verificado em 2026-11-30)
- `dp:dp-044`: eSocial, NT S-1.3 nº 08/2026: novos tipos de jornada (tpJornada 13 a 19) para a EC 141/2026, em produção a partir de 01/12/2026 (NT 08/2026 de 24/11/2026; verificado em 2026-11-30)
- `societario:FED-09`: Lei 13.874/2019 (Liberdade Econômica): controle de ponto obrigatório para quem tem mais de 20 trabalhadores (CLT, art. 74, § 2º, na redação dela) (compilada; verificado em 2026-11-30)
- `dp:dp-002`: Lei 14.442/2022 (conversão da MP 1.108/2022 citada no POP): teletrabalho por produção ou tarefa fora do controle de jornada (texto original; verificado em 2026-11-30)

## Pendências e lacunas

Assinatura do acordo pelo empregado e pelo empregador antes de usar o banco de horas.

## Para a contadora decidir

1. Aprovar o parecer e a minuta e mandar ao cliente.
2. Confirmar que a CCT não regula o banco de horas.

## Estado final

COM RESSALVA: parecer e minuta prontos; POP pendente.
