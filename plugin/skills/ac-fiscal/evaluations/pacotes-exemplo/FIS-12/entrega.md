---
pop: FIS-12
pop_conferido_por: pendente
skill: ac-reforma-tributaria-rag
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:22+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/duvida-2026-11-28.md"
    sha256: "5a6731197047964991bb9810c002cb8129e60de3a0869e4633dfb9dd26ed3f28"
    documento: "dúvida do cliente como chegou (canal, data e texto); dados mínimos do caso"
produzidos: [minuta-resposta.md, registro-duvida.md]
fontes:
  - id: "fiscal:FIS-KB-018"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-038"
    verificado_em: "2026-11-30"
reverificar_em: "2026-12-16"
ressalvas:
  - "Premissa de 2027 pendente de resolução do Senado"
bloqueios: []
---
# FIS-12 Atendimento consultivo da Reforma com IA: triagem e minuta revisada · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; minuta pronta com as 5 caixas; envio depende do ok)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| dúvida do cliente como chegou (canal, data e texto); dados mínimos do caso | `entradas/duvida-2026-11-28.md` |

## O que foi produzido

- `minuta-resposta.md`: preparado pela IA a partir do meio do POP (`modelos/FIS-12-minuta-reforma.md`).
- `registro-duvida.md`: preparado pela IA a partir do meio do POP (`modelos/FIS-12-minuta-reforma.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| Triagem: pede decisão de regime? | pergunta sobre perder cliente | escalar para FIS-10 | OK |

## Fontes

- `fiscal:FIS-KB-018`: RAG da reforma tributária da AC (v2.3): fichas, contrato de busca e simulação da CBS de 2027 usados pela skill ac-reforma-tributaria-rag.
- `fiscal:FIS-KB-038`: Soluções de Consulta Cosit e Pareceres Normativos para dúvida de retenção ou de enquadramento.

## Pendências e lacunas

- resposta depende do diagnóstico do FIS-10.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Aprovar a minuta antes do envio.

## Estado final

COM RESSALVA: a ficha do FIS-12 está pendente de conferência da Day; minuta pronta com as 5 caixas; envio depende do ok. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
