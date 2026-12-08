---
pop: FIS-61
pop_conferido_por: pendente
skill: ac-notas-fiscais
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T16:00:00-03:00"
estado: BLOQUEADO
entradas:
  - arquivo: "entradas/pedido-nota.csv"
    sha256: "1af6444fd6b65116edbd2fba1cfb740fd51a08323d4675e8a205779dcee171aa"
    documento: "pedido da nota: tomador, serviço, valor e competência"
  - arquivo: "entradas/cliente.json"
    sha256: "573a60ac1f59da3647c125cd442a210021e9e959017ea2466fa5e633e0135cf6"
    documento: "regime e município do cliente"
produzidos: [pedido-fis63.csv]
fontes:
  - id: "fiscal:FIS-KB-024"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-23"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-010"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas: []
bloqueios:
  - "Tech é do Simples: a nota sai pelo Emissor Nacional (FIS-63); o sistema antigo de Curitiba não é usado"
---
# FIS-61 Emissão de notas fiscais de serviço em Curitiba · Tech Fictícia Ltda · 11/2026
Estado: BLOQUEADO (Tech é do Simples: a nota sai pelo Emissor Nacional (FIS-63); o sistema antigo de Curitiba não é usado)

> Exemplo fictício. Nenhum dado real (CNPJ e CPF com dígito verificador inválido de
> propósito). Gerado com os scripts da skill.

## Entradas

| Documento da ficha | Arquivo | sha256 (início) |
|---|---|---|
| pedido da nota: tomador, serviço, valor e competência | `entradas/pedido-nota.csv` | `1af6444fd6b6` |
| regime e município do cliente | `entradas/cliente.json` | `573a60ac1f59` |

## O que foi produzido

- `pedido-fis63.csv`: o mesmo pedido no modelo do FIS-63 (`modelos/pedido-notas-do-mes.exemplo.csv`), pronto para o lote do Emissor Nacional.
- Nada foi feito no sistema municipal.

## Conferências

| Item | Documento | Regra | Situação |
|---|---|---|---|
| Regime e serviço no cadastro | `cliente.json` | ficha do POP (aplica_a e pare_se) | BLOQUEIO |
| Caminho da emissão | pedido de 11/2026 | Emissor Nacional (FIS-63) | redirecionado |

## Fontes

- `fiscal:FIS-KB-024`: município aderente ao Emissor Nacional com convênio ativo.
- `comum:RFB-23`: Res. CGSN 191/2026 (Simples só pelo Emissor Nacional desde 01/11/2026); texto da 191 não lido na base.
- `fiscal:FIS-KB-010`: índice da legislação tributária de Curitiba (portarias da NFS-e Nacional).

## Pendências e lacunas

- Simples Nacional: desde 01/11/2026 a NFS-e sai só pelo Emissor Nacional (Res. CGSN 191/2026); Curitiba é aderente desde 30/08/2023. O POP manda não automatizar o sistema antigo.

## Para a contadora decidir

1. Mandar o `pedido-fis63.csv` para o lote do FIS-63 (a IA monta o lote e pede o ok).

## Estado final

BLOQUEADO: Tech é do Simples: a nota sai pelo Emissor Nacional (FIS-63); o sistema antigo de Curitiba não é usado.
