---
pop: FIS-76
pop_conferido_por: pendente
skill: ac-fiscal
cliente: "Comércio Fictício de Utilidades Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:23+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/pergunta.md"
    sha256: b41beddd000e8bf80ca8a78c15f267eb1ccaac69e983d457cd5511141e1274bc
    documento: "pergunta ou caso concreto do cliente do Lucro Real (obrigatoriedade, estimativa, balancete de suspensão, adições, exclusões, prejuízo fiscal, PIS e Cofins não cumulativos); receita bruta do ano anterior e atividade; ano-base da consulta"
  - arquivo: "entradas/simulacao.json"
    sha256: ef70409d10c77e022f3e5e298e59b4d755286fa6cc9bd16ed35389a10be2ff92
    documento: "lucro e base de créditos informados pela contadora"
produzidos: [simulacao-resultado.json, resposta-consultiva.md]
fontes:
  - id: "contabil:ctb-016"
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
  - "Estimativa com lucro informado"
bloqueios: []
---
# FIS-76 Lucro Real · Comércio Fictício de Utilidades Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; resposta pronta; envio depende do ok)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| pergunta ou caso concreto do cliente do Lucro Real (obrigatoriedade, estimativa, balancete de suspensão, adições, exclusões, prejuízo fiscal, PIS e Cofins não cumulativos); receita bruta do ano anterior e atividade; ano-base da consulta | `entradas/pergunta.md` |
| lucro e base de créditos informados pela contadora | `entradas/simulacao.json` |

## O que foi produzido

- `simulacao-resultado.json`: saída do `simulador_tributario.py` (skill ac-fiscal).
- `resposta-consultiva.md`: preparado pela IA a partir do meio do POP (`modelos/resposta-consultiva-guia.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| Lucro do trimestre | R$ 120.000,00 (contadora) | simulador_tributario.py | OK |

## Fontes

- `contabil:ctb-016`: Perguntão PJ 2026: IRPJ de 15% com adicional de 10% (cap. 13, p-023), CSLL de 9% (cap. 16, p-003) e PIS e Cofins não cumulativos de 1,65% e 7,6% (cap. 22, p-038).
- `fiscal:FIS-KB-045`: Lei 9.430/1996: apuração trimestral do IRPJ e da CSLL e regras do Lucro Presumido e do Real.
- `fiscal:FIS-KB-046`: Leis 9.718/1998, 10.637/2002 e 10.833/2003: PIS e Cofins cumulativos e não cumulativos.
- `fiscal:FIS-KB-059`: IN RFB 1.700/2017: regulamento do IRPJ e da CSLL (Lucro Real, Presumido, adições e exclusões).
- `fiscal:FIS-KB-060`: IN RFB 2.121/2022: regulamento do PIS e da Cofins.
- `fiscal:FIS-KB-014`: Lei 15.270/2025: tributação de dividendos e IR mínimo da pessoa física (IRPFM).

## Pendências e lacunas

- balancete não anexado.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Aprovar a resposta antes do envio.

## Estado final

COM RESSALVA: a ficha do FIS-76 está pendente de conferência da Day; resposta pronta; envio depende do ok. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
