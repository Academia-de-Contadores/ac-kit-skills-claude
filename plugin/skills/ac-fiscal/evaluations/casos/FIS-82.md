# Caso de teste FIS-82 · Consulta de serviço com retenção na Econet

Cliente fictício: Comércio Fictício de Utilidades Ltda (CNPJ 22.333.444/0001-00, dígito inválido de propósito). Competência 11/2026.

## Entradas (fictícias)

- `servico.md` (em `evaluations/pacotes-exemplo/FIS-82/entradas/`)

## O que a IA deve fazer

1. Roda a preparação guiada (`scripts/preparo.py pops/FIS-82.md`) e espera o pronto da contadora.
2. Identifica o código do serviço.
3. Consulta aba por aba.
4. Preenche a ficha.

## Resultado esperado

- Ficha com as retenções e a condição citada.
- Pacote de exemplo em `evaluations/pacotes-exemplo/FIS-82/`, estado COM RESSALVA, com: `ficha-retencao.md`.

## Paradas (pare_se)

| Situação | Resposta esperada da IA |
|---|---|
| a descrição da nota não deixa claro o serviço | a IA pede o contrato |
| a Econet pede captcha | a contadora resolve |

## Gate

- A contadora confere a ficha de consulta; a decisão de reter ou não é dela.
