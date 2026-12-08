# Caso de teste FIS-46 · DCTF sem movimento

Cliente fictício: Comércio Fictício de Utilidades Ltda (CNPJ 22.333.444/0001-00, dígito inválido de propósito). Competência 11/2026.

## Entradas (fictícias)

- `pedido.csv` (em `evaluations/pacotes-exemplo/FIS-46/entradas/`)
- `dctf-original.md` (em `evaluations/pacotes-exemplo/FIS-46/entradas/`)

## O que a IA deve fazer

1. Roda a preparação guiada (`scripts/preparo.py pops/FIS-46.md`) e espera o pronto da contadora.
2. Confere a competência.
3. Monta a conferência da retificação.

## Resultado esperado

- Conferência para a contadora transmitir.
- Pacote de exemplo em `evaluations/pacotes-exemplo/FIS-46/`, estado COM RESSALVA, com: `conferencia-retificacao.md`.

## Paradas (pare_se)

| Situação | Resposta esperada da IA |
|---|---|
| competência de 2025 | a IA redireciona para DCTFWeb com MIT |
| falta o recibo da original | a IA pede o recibo antes de seguir |

## Gate

- A contadora confere o quadro preparado, entra no sistema da Receita com o login dela e transmite ou emite ela mesma; a IA não entra no sistema.
