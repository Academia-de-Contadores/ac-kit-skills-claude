# Caso de teste FIS-81 · Consulta de CNAE no Econet

Cliente fictício: Tech Fictícia Ltda (CNPJ 11.222.333/0001-00, dígito inválido de propósito). Competência 11/2026.

## Entradas (fictícias)

- `cnaes.md` (em `evaluations/pacotes-exemplo/FIS-81/entradas/`)

## O que a IA deve fazer

1. Roda a preparação guiada (`scripts/preparo.py pops/FIS-81.md`) e espera o pronto da contadora.
2. Consulta cada CNAE na Econet.
3. Confere os Anexos VI e VII.
4. Preenche a ficha.

## Resultado esperado

- Ficha com Fator r para os 2 CNAE.
- Pacote de exemplo em `evaluations/pacotes-exemplo/FIS-81/`, estado COM RESSALVA, com: `ficha-cnae.md`.

## Paradas (pare_se)

| Situação | Resposta esperada da IA |
|---|---|
| o CNAE não aparece | a IA para e avisa |
| a Econet pede login | a contadora entra |

## Gate

- A contadora confere a ficha de consulta; a decisão de enquadramento é dela.
