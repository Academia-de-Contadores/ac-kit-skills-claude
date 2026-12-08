---
pop: FIS-79
pop_conferido_por: pendente
skill: ac-fiscal
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:23+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/frentes.csv"
    sha256: b91e11e0b280a1b50a8ca75719b5644b884c5f55b1d99bb0e578114902686ded
    documento: "frentes de faturamento com valor atual e projeção do próximo ano, por natureza (serviço, mercadoria, infoproduto, projeto)"
  - arquivo: "entradas/das-12-meses.md"
    sha256: "2a22d297208243955abed1b7890eaa4f97075067094db48fc73890b8d83cdebe"
    documento: "DAS dos últimos 12 meses e anexo ou anexos usados"
  - arquivo: "entradas/simulacao.json"
    sha256: "4a0b56d8bd6918c4daa3c3aa5b58784e0d96c3278f9ad91f6a03053b94a12009"
    documento: "premissas da simulação por frente"
produzidos: [comparativo.json, relatorio-planejamento.md]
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
  - id: "fiscal:FIS-KB-001"
    verificado_em: "2026-11-30"
reverificar_em: "2026-12-31"
ressalvas:
  - "Simples: LACUNA DE FONTE OFICIAL; comparação com DAS informado"
  - "Alíquota do ISS a conferir"
bloqueios: []
---
# FIS-79 Relatório de planejamento tributário · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; relatório pronto como estimativa)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| frentes de faturamento com valor atual e projeção do próximo ano, por natureza (serviço, mercadoria, infoproduto, projeto) | `entradas/frentes.csv` |
| DAS dos últimos 12 meses e anexo ou anexos usados | `entradas/das-12-meses.md` |
| premissas da simulação por frente | `entradas/simulacao.json` |

## O que foi produzido

- `comparativo.json`: saída do `simulador_tributario.py` (skill ac-fiscal).
- `relatorio-planejamento.md`: preparado pela IA a partir do meio do POP (`modelos/FIS-79-relatorio-planejamento.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| Comparativo do trimestre | DAS R$ 21.000,00 (informado) | simulador_tributario.py | ESTIMATIVA |

## Fontes

- `contabil:ctb-016`: Perguntão PJ 2026: presunção do IRPJ de 8% e 32% (cap. 13, p-015 e p-019), IRPJ de 15% com adicional de 10% acima de R$ 20.000,00 por mês (cap. 13, p-023), CSLL de 9% com base de 12% e 32% (cap. 16, p-003 e p-016), PIS e Cofins cumulativos de 0,65% e 3% (cap. 22, p-031).
- `fiscal:FIS-KB-043`: LC 224/2025: acréscimo de 10% na presunção sobre a receita acima de R$ 5 milhões por ano, no IRPJ desde 01/01/2026 e na CSLL desde 01/04/2026.
- `fiscal:FIS-KB-045`: Lei 9.430/1996: apuração trimestral do IRPJ e da CSLL e regras do Lucro Presumido e do Real.
- `fiscal:FIS-KB-046`: Leis 9.718/1998, 10.637/2002 e 10.833/2003: PIS e Cofins cumulativos e não cumulativos.
- `fiscal:FIS-KB-059`: IN RFB 1.700/2017: regulamento do IRPJ e da CSLL (Lucro Real, Presumido, adições e exclusões).
- `fiscal:FIS-KB-060`: IN RFB 2.121/2022: regulamento do PIS e da Cofins.
- `fiscal:FIS-KB-014`: Lei 15.270/2025: tributação de dividendos e IR mínimo da pessoa física (IRPFM).
- `fiscal:FIS-KB-001`: LC 123/2006: regras do Simples Nacional e do MEI que este POP aplica.

## Pendências e lacunas

- Simples não calculado: LACUNA DE FONTE OFICIAL.
- alíquota do ISS a conferir.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Conferir as premissas e assinar o relatório.

## Estado final

COM RESSALVA: a ficha do FIS-79 está pendente de conferência da Day; relatório pronto como estimativa. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
