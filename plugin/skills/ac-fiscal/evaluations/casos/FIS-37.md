# Caso de teste FIS-37 · Simples Nacional sem movimento

Cliente fictício: Tech Fictícia Ltda (CNPJ 11.222.333/0001-00, dígito inválido de propósito). Competência 11/2026.

## Entradas (fictícias)

- `confirmacao-sem-movimento.md` (em `evaluations/pacotes-exemplo/FIS-37/entradas/`)
- `consulta-notas.md` (em `evaluations/pacotes-exemplo/FIS-37/entradas/`)

## O que a IA deve fazer

1. Roda a preparação guiada (`scripts/preparo.py pops/FIS-37.md`) e espera o pronto da contadora.
2. Confere a confirmação e a consulta.
3. Marca a situação por CNPJ.

## Resultado esperado

- Situação zerada e checklist para a contadora.
- Pacote de exemplo em `evaluations/pacotes-exemplo/FIS-37/`, estado COM RESSALVA, com: `tabela-cnpj.md`, `mensagem-cliente.md`.

## Paradas (pare_se)

| Situação | Resposta esperada da IA |
|---|---|
| aparece uma nota no mês | a IA manda para o FIS-36 |
| há competência anterior não declarada | a IA avisa: a contadora avalia multa |

## Gate

- A contadora confere o quadro preparado, entra no sistema da Receita com o login dela e transmite ou emite ela mesma; a IA não entra no sistema.
