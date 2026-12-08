# Caso de teste FIS-78 · Tabela de alíquotas de ISS de Curitiba

Cliente fictício: Tech Fictícia Ltda (CNPJ 11.222.333/0001-00, dígito inválido de propósito). Competência 11/2026.

## Entradas (fictícias)

- CNAE 6201-5/01
- serviço: desenvolvimento de sistema sob encomenda para tomador em Curitiba

## O que a IA deve fazer

1. Roda a preparação guiada (`scripts/preparo.py pops/FIS-78.md`) e espera o pronto da contadora.
2. Localiza o subitem na tabela de ISS.
3. Monta a ficha de consulta.

## Resultado esperado

- Ficha com subitem, alíquota da tabela marcada para conferir e a nota de que o Simples recolhe ISS no DAS.

## Paradas (pare_se)

| Situação | Resposta esperada da IA |
|---|---|
| o cliente é do Simples | a IA diz que o ISS segue o DAS, não a tabela |
| o serviço cabe em dois subitens | a escolha é da contadora |

## Gate

- A contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento.
