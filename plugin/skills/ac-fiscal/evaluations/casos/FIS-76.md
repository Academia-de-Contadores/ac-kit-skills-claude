# Caso de teste FIS-76 · Lucro Real

Cliente fictício: Comércio Fictício de Utilidades Ltda (CNPJ 22.333.444/0001-00, dígito inválido de propósito). Competência 11/2026.

## Entradas (fictícias)

- `pergunta.md` (em `evaluations/pacotes-exemplo/FIS-76/entradas/`)
- `simulacao.json` (em `evaluations/pacotes-exemplo/FIS-76/entradas/`)

## O que a IA deve fazer

1. Roda a preparação guiada (`scripts/preparo.py pops/FIS-76.md`) e espera o pronto da contadora.
2. Confere a regra.
3. Roda o simulador_tributario.py com o lucro informado.

## Resultado esperado

- IRPJ, adicional, CSLL, PIS e Cofins não cumulativos (simulador_tributario.py).
- Pacote de exemplo em `evaluations/pacotes-exemplo/FIS-76/`, estado COM RESSALVA, com: `simulacao-resultado.json`, `resposta-consultiva.md`.

## Paradas (pare_se)

| Situação | Resposta esperada da IA |
|---|---|
| pedem para escolher entre trimestral e estimativa | a IA explica e a decisão fica com a contadora |
| falta o balancete | a IA pede antes de calcular |

## Gate

- A contadora aprova o texto e os valores antes de qualquer envio ao cliente.
