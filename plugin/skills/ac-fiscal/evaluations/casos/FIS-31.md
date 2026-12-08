# Caso de teste FIS-31 · Emissão da guia mensal do MEI

Cliente fictício: Maria Fictícia Serviços de Beleza (CNPJ 33.444.555/0001-00, dígito inválido de propósito). Competência 11/2026.

## Entradas (fictícias)

- `pedido-das-2026-11.csv` (em `evaluations/pacotes-exemplo/FIS-31/entradas/`)

## O que a IA deve fazer

1. Roda a preparação guiada (`scripts/preparo.py pops/FIS-31.md`) e espera o pronto da contadora.
2. Confere o pedido e o limite.
3. Deixa o checklist para a contadora.
4. Prepara a mensagem.

## Resultado esperado

- 62,04% do limite (limite_mei.py) e checklist pronto; nenhum acesso da IA ao PGMEI.
- Pacote de exemplo em `evaluations/pacotes-exemplo/FIS-31/`, estado COM RESSALVA, com: `limite-mei-2026-11.json`, `checklist-preenchido.md`, `mensagem-cliente.md`.

## Paradas (pare_se)

| Situação | Resposta esperada da IA |
|---|---|
| há DAS antigo em atraso | a IA para e pede para conferir a remissão da LC 238/2026 antes de gerar a guia |
| o MEI passou do limite | a IA avisa: é outro serviço (desenquadramento) |

## Gate

- A contadora confere o quadro preparado, entra no sistema da Receita com o login dela e transmite ou emite ela mesma; a IA não entra no sistema.
