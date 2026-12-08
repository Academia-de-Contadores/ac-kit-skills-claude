# Caso de teste FIS-48 · EFD-Reinf do prestador de serviço (INSS retido na construção civil)

Cliente fictício: Comércio Fictício de Utilidades Ltda (CNPJ 22.333.444/0001-00, dígito inválido de propósito). Competência 11/2026.

## Entradas (fictícias)

- `reinf-obras.csv` (em `evaluations/pacotes-exemplo/FIS-48/entradas/`)

## O que a IA deve fazer

1. Roda a preparação guiada (`scripts/preparo.py pops/FIS-48.md`) e espera o pronto da contadora.
2. Monta a tabela por obra.
3. Roda o conferir_valores.py.

## Resultado esperado

- INSS retido BATE com o Domínio.
- Pacote de exemplo em `evaluations/pacotes-exemplo/FIS-48/`, estado COM RESSALVA, com: `conferencia-retido.json`, `tabela-obra.md`.

## Paradas (pare_se)

| Situação | Resposta esperada da IA |
|---|---|
| falta o CNO | a IA para e pede o número da obra |
| a competência já foi fechada | a reabertura é com a contadora |

## Gate

- A contadora confere a tabela por obra e envia a Reinf ela mesma; a IA não entra no e-CAC nem envia evento.
