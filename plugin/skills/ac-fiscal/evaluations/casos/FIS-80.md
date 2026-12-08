# Caso de teste FIS-80 · Simulador tributário

Cliente fictício: Comércio Fictício de Utilidades Ltda (CNPJ 22.333.444/0001-00, dígito inválido de propósito). Competência 11/2026.

## Entradas (fictícias)

- `simulacao.json` (em `evaluations/pacotes-exemplo/FIS-80/entradas/`)

## O que a IA deve fazer

1. Roda a preparação guiada (`scripts/preparo.py pops/FIS-80.md`) e espera o pronto da contadora.
2. Monta a entrada.
3. Roda o simulador_tributario.py.

## Resultado esperado

- Tributos do trimestre e total marcados como ESTIMATIVA.
- Pacote de exemplo em `evaluations/pacotes-exemplo/FIS-80/`, estado COM RESSALVA, com: `simulacao-resultado.json`, `premissas.md`.

## Paradas (pare_se)

| Situação | Resposta esperada da IA |
|---|---|
| o ano é 2027 | o script recusa: falta a tabela com CBS e IBS |
| falta DRE no Lucro Real | a IA pede antes de simular |

## Gate

- A contadora aprova o texto e os valores antes de qualquer envio ao cliente.
