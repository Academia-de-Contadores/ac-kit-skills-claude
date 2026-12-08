---
pop: FIS-77
pop_conferido_por: pendente
skill: ac-fiscal
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:23+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/pergunta.md"
    sha256: ca3d1854a14f7f2aae34ce5e20f02727ff20c6a0e91d311bc3e46b8b7815cd60
    documento: "pergunta ou caso concreto do cliente do Simples (opção, limite, vedação, exclusão, anexo, alíquota efetiva, DAS, Fator R, ST, ISS, distribuição de lucros, parcelamento); CNPJ, CNAE e anexo atual; ano-base da consulta"
  - arquivo: "entradas/fator-r.json"
    sha256: a25feeb5cde5debd02059627f6f664770b3c44f51876349679a11cdea948765c
    documento: "RBT12 e folha de 12 meses do relatório do Simples"
produzidos: [fator-r-resultado.json, resposta-consultiva.md]
fontes:
  - id: "fiscal:FIS-KB-001"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-002"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-004"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-015"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-023"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "Alíquota efetiva: LACUNA DE FONTE OFICIAL"
bloqueios: []
---
# FIS-77 Simples Nacional · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; resposta pronta; envio depende do ok)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| pergunta ou caso concreto do cliente do Simples (opção, limite, vedação, exclusão, anexo, alíquota efetiva, DAS, Fator R, ST, ISS, distribuição de lucros, parcelamento); CNPJ, CNAE e anexo atual; ano-base da consulta | `entradas/pergunta.md` |
| RBT12 e folha de 12 meses do relatório do Simples | `entradas/fator-r.json` |

## O que foi produzido

- `fator-r-resultado.json`: saída do `fator_r.py` (skill ac-fiscal).
- `resposta-consultiva.md`: preparado pela IA a partir do meio do POP (`modelos/resposta-consultiva-guia.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| Fator r | não há | 29.00 (fator_r.py) | OK |

## Fontes

- `fiscal:FIS-KB-001`: LC 123/2006: regras do Simples Nacional e do MEI que este POP aplica.
- `fiscal:FIS-KB-002`: Resolução CGSN 140/2018: regulamento do Simples Nacional (apuração, declaração, parcelamento).
- `fiscal:FIS-KB-004`: Perguntão do Simples Nacional e do MEI: interpretação oficial das regras do regime.
- `fiscal:FIS-KB-015`: CNAE oficial do IBGE (seções, classes e subclasses) para conferir o código e a descrição.
- `fiscal:FIS-KB-023`: Resolução CGSN 140/2018, Anexos VI e VII: CNAE impeditivos e ambíguos no Simples.

## Pendências e lacunas

- alíquota efetiva: LACUNA DE FONTE OFICIAL.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Aprovar a resposta.

## Estado final

COM RESSALVA: a ficha do FIS-77 está pendente de conferência da Day; resposta pronta; envio depende do ok. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
