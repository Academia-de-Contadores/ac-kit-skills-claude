---
pop: DPE-03
pop_conferido_por: pendente
skill: ac-dp
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/aceite.txt"
    sha256: "428789a8a0acfdab07e0b124610ef873c8aa26bd035dd656a46a91ac1d0f4ca1"
    documento: "aceite escrito da proposta e comprovante da primeira parcela"
  - arquivo: "entradas/jornada.csv"
    sha256: cb50b14cfbbace15b1a334b14d72bc7fd9db90cd9d080d041e26434d4182e236
    documento: "dados de jornada da equipe (entrada, saída e intervalo por dia)"
  - arquivo: "entradas/cct.txt"
    sha256: be42c449afffb8728baabd081b9eaff5ca18159eb90258c70f8274660b060d29
    documento: "convenção coletiva (extrato do Mediador)"
  - arquivo: "entradas/equipe.csv"
    sha256: b44e997ad55b0333b0d84503532a78c7e0c64329bcdef6b537b8b32d983a7d2c
    documento: "equipe com função, tipo de contrato e casos especiais"
  - arquivo: "entradas/simulador.txt"
    sha256: bb00590c490dcd5d18d4607faf988a393782dd5760db2148d17e58e91b8949d1
    documento: "relatório do simulador do kit"
produzidos: [jornada-hoje.json, escala-nova-grupo1.json, escala-nova-grupo2.json, aprendiz.json, recomendacao.md, comunicado-equipe.md]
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
  - id: "dp:dp-040"
    vigencia: "compilada em 21/07/2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-044"
    vigencia: "NT 08/2026 de 24/11/2026"
    verificado_em: "2026-11-30"
reverificar_em: "2026-12-16"
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "aditivo de alteração de horário revisado pelo advogado do cliente"
  - "custos dos caminhos só do simulador do kit"
bloqueios: []
---
# DPE-03 Entrega da revisão de escala · Comércio Fictício Ltda · 11/2026
Estado: COM RESSALVA (escala nova conferida pelo script; POP pendente e aditivo a assinar)

> Exemplo fictício para avaliação do DPE-03 (caso de `evaluations/casos/DPE-03.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| aceite escrito da proposta e comprovante da primeira parcela | `entradas/aceite.txt` | e-mail do cliente |
| dados de jornada da equipe (entrada, saída e intervalo por dia) | `entradas/jornada.csv` | modelo preenchido |
| convenção coletiva (extrato do Mediador) | `entradas/cct.txt` | resumo do extrato |
| equipe com função, tipo de contrato e casos especiais | `entradas/equipe.csv` | modelo preenchido |
| relatório do simulador do kit | `entradas/simulador.txt` | resumo do PDF |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `jornada-hoje.json`, `escala-nova-grupo*.json`, `aprendiz.json`: saídas do script.
- `recomendacao.md` e `comunicado-equipe.md`.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| escala de hoje | 6x1, 39h00 por semana, 1 repouso(s) | script | não atende 16/12/2026 |
| escala nova grupo 1 | 5x2, 39h00 por semana, 2 repouso(s) | script | atende 2026 e 2027 |
| escala nova grupo 2 | 5x2, 39h00 por semana, 2 repouso(s) | script | atende 2026 e 2027 |
| salário | sem redução | 39 horas antes e depois | OK |
| aprendiz | 5x2, 20h00 por semana, 2 repouso(s) | script; sem hora extra | OK |
| aditivo | a assinar antes do início | advogado do cliente | A CONFERIR |

## Fontes

- `dp:dp-014`: EC 141/2026: 42 horas semanais e 2 repousos a partir de 16/12/2026 e 40 horas a partir de 16/12/2027, sem redução de salário; cláusulas coletivas incompatíveis perdem efeito em 2 meses (art. 3º) (promulgada em 16/10/2026; verificado em 2026-11-30)
- `dp:dp-001`: CLT: jornada de 8 horas por dia (art. 58) e até 2 horas extras por dia, com adicional de no mínimo 50% (art. 59) (compilada; verificado em 2026-11-30)
- `dp:dp-081`: Lei 605/1949: repouso semanal remunerado de 24 horas (art. 1º), a regra de 1 repouso que vale até 15/12/2026 (compilada; verificado em 2026-11-30)
- `dp:dp-036`: Mediador do MTE: CCT ou ACT registrada do cliente, com vigência e cláusulas de jornada, compensação e banco de horas (vigente; verificado em 2026-11-30)
- `dp:dp-040`: Portaria MTP 671/2021 compilada: registro e controle de ponto (REP) (compilada em 21/07/2026; verificado em 2026-11-30)
- `dp:dp-044`: eSocial, NT S-1.3 nº 08/2026: novos tipos de jornada (tpJornada 13 a 19) para a EC 141/2026, em produção a partir de 01/12/2026 (NT 08/2026 de 24/11/2026; verificado em 2026-11-30)

## Pendências e lacunas

Aditivos assinados antes de 16/12/2026.

## Para a contadora decidir

1. Revisar a recomendação, fazer a reunião de entrega e colher o aceite escrito.

## Estado final

COM RESSALVA: escala nova conferida pelo script; POP pendente e aditivo a assinar.
