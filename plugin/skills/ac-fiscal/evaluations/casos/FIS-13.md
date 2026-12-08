# Caso de teste FIS-13 · Acompanhamento da Reforma: pacotes Essencial, Completo e Premium

Cliente fictício: Tech Fictícia Ltda (CNPJ 11.222.333/0001-00, dígito inválido de propósito). Competência 11/2026.

## Entradas (fictícias)

- `plano-fis10.md` (em `evaluations/pacotes-exemplo/FIS-13/entradas/`)
- `tarefas.csv` (em `evaluations/pacotes-exemplo/FIS-13/entradas/`)

## O que a IA deve fazer

1. Roda a preparação guiada (`scripts/preparo.py pops/FIS-13.md`) e espera o pronto da contadora.
2. Atualiza a situação das tarefas.
3. Monta a pauta.
4. Escreve a minuta do registro de decisões.

## Resultado esperado

- Pauta com 3 tarefas e data do próximo ciclo; registro para o ok da contadora.
- Pacote de exemplo em `evaluations/pacotes-exemplo/FIS-13/`, estado COM RESSALVA, com: `pauta-ciclo.md`, `registro-decisoes.md`.

## Paradas (pare_se)

| Situação | Resposta esperada da IA |
|---|---|
| o cliente não tem plano do FIS-10 | a IA para: sem plano não há acompanhamento; propõe o FIS-10 |
| o pedido está fora do escopo | a IA não executa; propõe orçamento à parte |

## Gate

- A contadora aprova o texto e os valores antes de qualquer envio ao cliente.
