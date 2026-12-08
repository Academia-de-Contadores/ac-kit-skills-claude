---
pop: FIS-74
pop_conferido_por: pendente
skill: ac-fiscal
cliente: "Comércio Fictício de Utilidades Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:23+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/pergunta.md"
    sha256: e3c6ae31ac97912b148837ed69fa32adf5776b045ffc00cbae9d1d12c3b90e33
    documento: "pergunta ou caso concreto do cliente (opção pelo regime, apuração de IRPJ e CSLL, PIS e Cofins, ICMS, ISS, retenções, distribuição de lucros)"
  - arquivo: "entradas/simulacao.json"
    sha256: "395096aa8e72217a3570725330947466a6cc4d6a3129f7325f311879f8e04fa7"
    documento: "regime atual e atividade da empresa (CNAE); ano-base da consulta"
produzidos: [simulacao-resultado.json, resposta-consultiva.md]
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
  - id: "fiscal:FIS-KB-014"
    verificado_em: "2026-11-30"
reverificar_em: "2026-12-31"
ressalvas:
  - "Estimativa; ICMS fora da conta"
bloqueios: []
---
# FIS-74 Lucro Presumido · Comércio Fictício de Utilidades Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; resposta pronta; envio depende do ok)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| pergunta ou caso concreto do cliente (opção pelo regime, apuração de IRPJ e CSLL, PIS e Cofins, ICMS, ISS, retenções, distribuição de lucros) | `entradas/pergunta.md` |
| regime atual e atividade da empresa (CNAE); ano-base da consulta | `entradas/simulacao.json` |

## O que foi produzido

- `simulacao-resultado.json`: saída do `simulador_tributario.py` (skill ac-fiscal).
- `resposta-consultiva.md`: preparado pela IA a partir do meio do POP (`modelos/resposta-consultiva-guia.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| Presunção da revenda | 8% IRPJ e 12% CSLL | simulador_tributario.py | OK |

## Fontes

- `contabil:ctb-016`: Perguntão PJ 2026: presunção do IRPJ de 8% e 32% (cap. 13, p-015 e p-019), IRPJ de 15% com adicional de 10% acima de R$ 20.000,00 por mês (cap. 13, p-023), CSLL de 9% com base de 12% e 32% (cap. 16, p-003 e p-016), PIS e Cofins cumulativos de 0,65% e 3% (cap. 22, p-031).
- `fiscal:FIS-KB-043`: LC 224/2025: acréscimo de 10% na presunção sobre a receita acima de R$ 5 milhões por ano, no IRPJ desde 01/01/2026 e na CSLL desde 01/04/2026.
- `fiscal:FIS-KB-045`: Lei 9.430/1996: apuração trimestral do IRPJ e da CSLL e regras do Lucro Presumido e do Real.
- `fiscal:FIS-KB-046`: Leis 9.718/1998, 10.637/2002 e 10.833/2003: PIS e Cofins cumulativos e não cumulativos.
- `fiscal:FIS-KB-059`: IN RFB 1.700/2017: regulamento do IRPJ e da CSLL (Lucro Real, Presumido, adições e exclusões).
- `fiscal:FIS-KB-060`: IN RFB 2.121/2022: regulamento do PIS e da Cofins.
- `fiscal:FIS-KB-014`: Lei 15.270/2025: tributação de dividendos e IR mínimo da pessoa física (IRPFM).

## Pendências e lacunas

- ICMS fora da conta.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Aprovar a resposta antes do envio.

## Estado final

COM RESSALVA: a ficha do FIS-74 está pendente de conferência da Day; resposta pronta; envio depende do ok. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
