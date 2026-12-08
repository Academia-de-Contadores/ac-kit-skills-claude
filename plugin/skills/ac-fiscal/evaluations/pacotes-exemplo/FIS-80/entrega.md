---
pop: FIS-80
pop_conferido_por: pendente
skill: ac-fiscal
cliente: "Comércio Fictício de Utilidades Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:23+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/simulacao.json"
    sha256: "716ca6b84b311772dfda4506c15a5e9d9eef8eb262b9d5b05c1e59bf5e9ed17d"
    documento: "faturamento bruto do período a simular, por atividade (serviços ou comércio); regime a simular (Lucro Presumido ou Lucro Real); número de meses do período, para o limite do adicional"
produzidos: [simulacao-resultado.json, premissas.md]
fontes:
  - id: "contabil:ctb-016"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-043"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-045"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-046"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-059"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-060"
    verificado_em: "2026-11-30"
reverificar_em: "2026-12-31"
ressalvas:
  - "Alíquota do ISS a conferir"
bloqueios: []
---
# FIS-80 Simulador tributário · Comércio Fictício de Utilidades Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; simulação pronta como estimativa)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| faturamento bruto do período a simular, por atividade (serviços ou comércio); regime a simular (Lucro Presumido ou Lucro Real); número de meses do período, para o limite do adicional | `entradas/simulacao.json` |

## O que foi produzido

- `simulacao-resultado.json`: saída do `simulador_tributario.py` (skill ac-fiscal).
- `premissas.md`: preparado pela IA a partir do meio do POP (`scripts/simulador_tributario.py`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| Total do trimestre | não há | simulador_tributario.py | ESTIMATIVA |

## Fontes

- `contabil:ctb-016`: Perguntão PJ 2026: presunção do IRPJ de 8% e 32% (cap. 13, p-015 e p-019), IRPJ de 15% com adicional de 10% acima de R$ 20.000,00 por mês (cap. 13, p-023), CSLL de 9% com base de 12% e 32% (cap. 16, p-003 e p-016), PIS e Cofins cumulativos de 0,65% e 3% (cap. 22, p-031).
- `fiscal:FIS-KB-043`: LC 224/2025: acréscimo de 10% na presunção sobre a receita acima de R$ 5 milhões por ano, no IRPJ desde 01/01/2026 e na CSLL desde 01/04/2026.
- `fiscal:FIS-KB-045`: Lei 9.430/1996: apuração trimestral do IRPJ e da CSLL e regras do Lucro Presumido e do Real.
- `fiscal:FIS-KB-046`: Leis 9.718/1998, 10.637/2002 e 10.833/2003: PIS e Cofins cumulativos e não cumulativos.
- `fiscal:FIS-KB-059`: IN RFB 1.700/2017: regulamento do IRPJ e da CSLL (Lucro Real, Presumido, adições e exclusões).
- `fiscal:FIS-KB-060`: IN RFB 2.121/2022: regulamento do PIS e da Cofins.

## Pendências e lacunas

- alíquota do ISS a conferir.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Conferir as premissas antes de qualquer proposta.

## Estado final

COM RESSALVA: a ficha do FIS-80 está pendente de conferência da Day; simulação pronta como estimativa. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
