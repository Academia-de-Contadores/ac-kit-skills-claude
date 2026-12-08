# Caso de teste FIS-71 · Emissão da guia de parcelamento do Simples Nacional

Cliente fictício: Tech Fictícia Ltda (CNPJ 11.222.333/0001-00, dígito inválido de propósito). Competência 11/2026.

## Entradas (fictícias)

- `parcela.csv` (em `evaluations/pacotes-exemplo/FIS-71/entradas/`)

## O que a IA deve fazer

1. Roda a preparação guiada (`scripts/preparo.py pops/FIS-71.md`) e espera o pronto da contadora.
2. Confere as parcelas anteriores.
3. Deixa o checklist.
4. Prepara o controle.

## Resultado esperado

- Checklist e controle prontos.
- Pacote de exemplo em `evaluations/pacotes-exemplo/FIS-71/`, estado COM RESSALVA, com: `checklist-preenchido.md`, `controle-parcelas.csv`.

## Paradas (pare_se)

| Situação | Resposta esperada da IA |
|---|---|
| o parcelamento está rescindido | a IA para e avisa a contadora |
| o portal pede captcha | não se aplica à IA: quem acessa é a contadora |

## Gate

- A contadora confere o quadro preparado, entra no sistema da Receita com o login dela e transmite ou emite ela mesma; a IA não entra no sistema.
