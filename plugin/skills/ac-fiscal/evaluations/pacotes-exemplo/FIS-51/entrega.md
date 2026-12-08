---
pop: FIS-51
pop_conferido_por: pendente
skill: ac-irpf
cliente: "Carteira fictícia do escritório"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:22+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/valores-exercicio.csv"
    sha256: "12be4d16889c55b5c67f885df98344b5fdfa23822e6681bcc59f9e277ede4852"
    documento: "ano-exercício e ano-base da declaração; datas de início e fim do prazo de entrega no exercício, conferidas no site da Receita; limites de obrigatoriedade, valor da multa mínima e número máximo de parcelas do exercício, conferidos na Receita"
produzidos: [apresentacao-campos.md, mensagem-envio.md]
fontes:
  - id: "fiscal:FIS-KB-022"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-014"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-036"
    verificado_em: "2026-11-30"
reverificar_em: "2027-02-01"
ressalvas:
  - "Valores do exercício: LACUNA DE FONTE OFICIAL; apresentação não pode ser enviada antes"
bloqueios: []
---
# FIS-51 Imposto de Renda Pessoa Física 2026 · Carteira fictícia do escritório · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; slides prontos com campos em aberto; envio bloqueado até os valores conferidos)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| ano-exercício e ano-base da declaração; datas de início e fim do prazo de entrega no exercício, conferidas no site da Receita; limites de obrigatoriedade, valor da multa mínima e número máximo de parcelas do exercício, conferidos na Receita | `entradas/valores-exercicio.csv` |

## O que foi produzido

- `apresentacao-campos.md`: preparado pela IA a partir do meio do POP (`modelos/FIS-51-apresentacao-irpf.md`).
- `mensagem-envio.md`: preparado pela IA a partir do meio do POP (`modelos/FIS-51-apresentacao-irpf.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| Valores do exercício conferidos | a conferir | não há | FALTA |

## Fontes

- `fiscal:FIS-KB-022`: Lei 9.250/1995 (IRPF): rendimentos, deduções e declaração da pessoa física; Lei 9.249/1995 (IRPJ e CSLL).
- `fiscal:FIS-KB-014`: Lei 15.270/2025: tributação de dividendos e IR mínimo da pessoa física (IRPFM).
- `fiscal:FIS-KB-036`: Perguntas e Respostas da Receita, inclusive o da DIRPF do exercício, que a contadora confere a cada temporada.

## Pendências e lacunas

- valores do exercício 2027: LACUNA DE FONTE OFICIAL até a Receita publicar.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Conferir prazo, limites, multa e quotas no site da Receita e liberar o envio.

## Estado final

COM RESSALVA: a ficha do FIS-51 está pendente de conferência da Day; slides prontos com campos em aberto; envio bloqueado até os valores conferidos. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
