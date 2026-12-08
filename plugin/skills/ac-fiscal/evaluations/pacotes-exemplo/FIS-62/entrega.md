---
pop: FIS-62
pop_conferido_por: pendente
skill: ac-notas-fiscais
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T16:00:00-03:00"
estado: BLOQUEADO
entradas:
  - arquivo: "entradas/pedido-nota.csv"
    sha256: "24d51adc98ea2b0aea80a0505055337e72e5d9b122baed792f8a8c1322b7c919"
    documento: "pedido da nota: tomador, serviço, valor e competência"
  - arquivo: "entradas/cliente.json"
    sha256: "0bb87965763048efbb8032d2a789998273e79c3c64f8ae9e540551bbdfaa52d2"
    documento: "regime e município do cliente"
produzidos: [pergunta-contadora.md]
fontes:
  - id: "fiscal:FIS-KB-024"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-23"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas: []
bloqueios:
  - "a Comércio não tem serviço no cadastro: a contadora decide se é serviço e qual o código antes de qualquer nota"
---
# FIS-62 Emissão de notas fiscais de serviço em São José dos Pinhais · Comércio Fictício Ltda · 11/2026
Estado: BLOQUEADO (a Comércio não tem serviço no cadastro: a contadora decide se é serviço e qual o código antes de qualquer nota)

> Exemplo fictício. Nenhum dado real (CNPJ e CPF com dígito verificador inválido de
> propósito). Gerado com os scripts da skill.

## Entradas

| Documento da ficha | Arquivo | sha256 (início) |
|---|---|---|
| pedido da nota: tomador, serviço, valor e competência | `entradas/pedido-nota.csv` | `24d51adc98ea` |
| regime e município do cliente | `entradas/cliente.json` | `0bb879657630` |

## O que foi produzido

- `pergunta-contadora.md`: a decisão que falta para seguir.
- Nada foi feito no sistema municipal.

## Conferências

| Item | Documento | Regra | Situação |
|---|---|---|---|
| Regime e serviço no cadastro | `cliente.json` | ficha do POP (aplica_a e pare_se) | BLOQUEIO |
| Caminho da emissão | pedido de 11/2026 | Emissor Nacional (FIS-63) | redirecionado |

## Fontes

- `fiscal:FIS-KB-024`: município aderente ao Emissor Nacional com convênio ativo.
- `comum:RFB-23`: Res. CGSN 191/2026 (Simples só pelo Emissor Nacional desde 01/11/2026); texto da 191 não lido na base.

## Pendências e lacunas

- a Comércio não presta serviço no cadastro (sem serviço com código de tributação) e São José dos Pinhais é aderente ao Emissor Nacional desde 31/12/2025; o POP manda não automatizar o ISS Online.

## Para a contadora decidir

1. Responder a `pergunta-contadora.md`: serviço (cadastrar e seguir o FIS-63) ou parte da venda (nota de mercadoria).

## Estado final

BLOQUEADO: a Comércio não tem serviço no cadastro: a contadora decide se é serviço e qual o código antes de qualquer nota.
