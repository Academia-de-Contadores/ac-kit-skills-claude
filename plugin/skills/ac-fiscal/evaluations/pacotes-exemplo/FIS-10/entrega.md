---
pop: FIS-10
pop_conferido_por: pendente
skill: ac-reforma-tributaria-rag
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:22+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/dossie.csv"
    sha256: "8204cf71d7b83315cf1ba9cbd630a59b35a507960576e279dedbd157fa92fb7b"
    documento: "dossiê do cliente (regime, anexo, RBT12, folha e fator R, CNAE, filiais, fornecedores, vendas B2B e B2C, margem, prazos, caixa, sistema e emissor)"
  - arquivo: "entradas/documentos-recebidos.md"
    sha256: "2aa43545756c43b42f39f7992f69e51612c359a3a133a5def19b25ac72195af3"
    documento: "documentos enviados pelo cliente (mensagem do FIS-12)"
produzidos: [diagnostico-preenchido.md]
fontes:
  - id: "fiscal:FIS-KB-018"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-003"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-001"
    verificado_em: "2026-11-30"
reverificar_em: "2026-12-16"
ressalvas:
  - "Cenários B, C e D não calculados"
  - "Premissa de 2027 pendente de resolução do Senado (até 15/12/2026)"
bloqueios: []
---
# FIS-10 Diagnóstico de adequação ao Simples 2027 por cliente: dossiê, 4 cenários, reunião, ata e plano D7/D30/D90 · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; dossiê e lacunas prontos; cenários aguardam dados)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| dossiê do cliente (regime, anexo, RBT12, folha e fator R, CNAE, filiais, fornecedores, vendas B2B e B2C, margem, prazos, caixa, sistema e emissor) | `entradas/dossie.csv` |
| documentos enviados pelo cliente (mensagem do FIS-12) | `entradas/documentos-recebidos.md` |

## O que foi produzido

- `diagnostico-preenchido.md`: preparado pela IA a partir do meio do POP (`modelos/FIS-10-diagnostico-simples-2027.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| RBT12 do dossiê x relatório do Simples | R$ 812.000,00 | não recalculado | A CONFERIR |

## Fontes

- `fiscal:FIS-KB-018`: RAG da reforma tributária da AC (v2.3): fichas, contrato de busca e simulação da CBS de 2027 usados pela skill ac-reforma-tributaria-rag.
- `fiscal:FIS-KB-003`: manuais oficiais do PGDAS-D, do PGMEI e dos parcelamentos do Simples, que descrevem as telas que a contadora usa.
- `fiscal:FIS-KB-001`: LC 123/2006: regras do Simples Nacional e do MEI que este POP aplica.

## Pendências e lacunas

- cenários B, C e D NÃO CALCULADOS por falta de dados.
- CBS de 2027 pode mudar até 15/12/2026.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Aprovar o pedido de dados ao cliente (fornecedores, margem e DRE).
3. Marcar a reunião de 60 minutos só depois dos cenários calculados.

## Estado final

COM RESSALVA: a ficha do FIS-10 está pendente de conferência da Day; dossiê e lacunas prontos; cenários aguardam dados. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
