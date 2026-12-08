---
pop: DP-23
pop_conferido_por: pendente
skill: ac-dp
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: BLOQUEADO
entradas:
  - arquivo: "entradas/colaborador.txt"
    sha256: a4205d9af659c1340672762fb102866b50498496c1cd33ae6365ce8d0324a6f3
    documento: "colaborador com períodos aquisitivos conferidos (admissão e faltas no período)"
  - arquivo: "entradas/pedido-ferias.csv"
    sha256: ac97a2429e2b2259937afaaa974a7d4f98c7b94c4697416c4a333839fa68794b
    documento: "início e quantidade de dias de férias a gozar, e se vende abono"
  - arquivo: "entradas/recibo-ferias.csv"
    sha256: "23d13e9854046edc0d3da9cb0b2fea6f2520338944bf618916c2894d5ce61628"
    documento: "recibo de férias calculado no Domínio"
produzidos: [calculo-ferias.json]
fontes:
  - id: "dp:dp-001"
    vigencia: compilada
    verificado_em: "2026-11-30"
  - id: "dp:dp-043"
    vigencia: "última atualização do livro: Res. 225/2025"
    verificado_em: "2026-11-30"
  - id: "dp:dp-062"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-021"
    vigencia: "S-1.3, NT 08/2026"
    verificado_em: "2026-11-30"
  - id: "softwares:DOM-18"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "INSS e IRRF do recibo não refeitos aqui: usar o calculo_folha.py com a incidência das rubricas"
  - "terço de férias pela Súmula 328 (a Constituição não está na base)"
  - "LACUNA DE FONTE: o Domínio não tem leiaute de importação de férias"
bloqueios:
  - "sem leiaute de importação no Domínio (LACUNA DE FONTE): o arquivo não é gerado; a ficha de digitação está pronta e a contadora digita tela a tela"
---
# DP-23 Férias no Domínio · Comércio Fictício Ltda · 11/2026
Estado: BLOQUEADO (valores pelo script; sem leiaute de importação no Domínio, a contadora digita pela ficha)

> Exemplo fictício para avaliação do DP-23 (caso de `evaluations/casos/DP-23.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| colaborador com períodos aquisitivos conferidos (admissão e faltas no período) | `entradas/colaborador.txt` | cadastro |
| início e quantidade de dias de férias a gozar, e se vende abono | `entradas/pedido-ferias.csv` | pedido do cliente |
| recibo de férias calculado no Domínio | `entradas/recibo-ferias.csv` | valores do recibo em PDF |
| médias de horas extras, comissões e adicionais do período | não veio | não obrigatória; sem médias no período |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `calculo-ferias.json`: saída de `calculo_eventos.py ferias` com memória, datas e fontes.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| férias | R$ 2.150,00 | R$ 2.150,00 / 30 x 30 | OK |
| terço | R$ 716,67 | férias / 3 | OK |
| aviso | 2026-12-05 | 30 dias antes do início | OK |
| pagamento | 2027-01-02 | 2 dias antes do início | OK |

## Fontes

- `dp:dp-001`: CLT: férias (arts. 129 a 145): dias pelas faltas (art. 130), aviso com 30 dias (art. 135), abono de 1/3 (art. 143) e pagamento até 2 dias antes (art. 145) (compilada; verificado em 2026-11-30)
- `dp:dp-043`: TST, Súmula 328: terço constitucional sobre as férias (a Constituição não está na base) (última atualização do livro: Res. 225/2025; verificado em 2026-11-30)
- `dp:dp-062`: Domínio Folha, calcular férias (S-2230): Processos, Férias, Individual, com abono e envio ao eSocial (vigente; verificado em 2026-11-30)
- `dp:dp-021`: eSocial, Tabela 18: motivo de afastamento por férias (S-2230) (S-1.3, NT 08/2026; verificado em 2026-11-30)
- `softwares:DOM-18`: Domínio: lançar rubricas via API; é a única importação de folha documentada (cadastro e eventos não têm leiaute público) (vigente; verificado em 2026-11-30)

## Pendências e lacunas

Médias do período não informadas (entrada não obrigatória): o cálculo usou zero.

## Para a contadora decidir

1. Lançar e calcular as férias no Domínio, emitir o aviso (DP-21) até a data do aviso e pagar até a data limite.

## Estado final

BLOQUEADO: valores pelo script; sem leiaute de importação no Domínio, a contadora digita pela ficha.
