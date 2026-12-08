---
pop: FIS-11
pop_conferido_por: pendente
skill: ac-reforma-tributaria-rag
cliente: "Carteira fictícia do escritório"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:22+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/carteira.csv"
    sha256: "976ca45b735abd653443c697e0a2ff518340f48bbc50123406febac65e1220e6"
    documento: "lista de clientes do Simples (ME/EPP) e de MEI em Clientes Mensais; regime, tipo de venda (B2B ou B2C), clientes grandes, faturamento aproximado, concentração de clientes"
produzidos: [mapa-carteira.csv, mensagens-por-perfil.md]
fontes:
  - id: "fiscal:FIS-KB-018"
    verificado_em: "2026-11-30"
reverificar_em: "2026-12-16"
ressalvas:
  - "Mensagens dependem do ok da CEO"
bloqueios: []
---
# FIS-11 Comunicar a Reforma à carteira e mapear os clientes do Simples e do MEI · Carteira fictícia do escritório · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; mapa e mensagens prontos; envio depende do ok da CEO)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| lista de clientes do Simples (ME/EPP) e de MEI em Clientes Mensais; regime, tipo de venda (B2B ou B2C), clientes grandes, faturamento aproximado, concentração de clientes | `entradas/carteira.csv` |

## O que foi produzido

- `mapa-carteira.csv`: preparado pela IA a partir do meio do POP (`modelos/FIS-11-mapa-carteira.md`).
- `mensagens-por-perfil.md`: preparado pela IA a partir do meio do POP (`modelos/FIS-11-mapa-carteira.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| Prioridade da Tech pelos critérios do POP | B2B, cliente grande, concentração | alta | OK |
| Prioridade da Maria | B2C, pulverizada | baixa | OK |

## Fontes

- `fiscal:FIS-KB-018`: RAG da reforma tributária da AC (v2.3): fichas, contrato de busca e simulação da CBS de 2027 usados pela skill ac-reforma-tributaria-rag.

## Pendências e lacunas

- texto ainda não aprovado pela CEO.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Aprovar as mensagens por perfil.
3. Encaminhar a Tech ao COM-30 (convite ao diagnóstico).

## Estado final

COM RESSALVA: a ficha do FIS-11 está pendente de conferência da Day; mapa e mensagens prontos; envio depende do ok da CEO. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
