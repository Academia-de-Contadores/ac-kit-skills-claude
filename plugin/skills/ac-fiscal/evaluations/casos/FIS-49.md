# Caso de teste FIS-49 · Entrega da DIRBI

Cliente fictício: Comércio Fictício de Utilidades Ltda (CNPJ 22.333.444/0001-00, dígito inválido de propósito). Competência 11/2026.

## Entradas (fictícias)

- `fruicao.csv` (em `evaluations/pacotes-exemplo/FIS-49/entradas/`)

## O que a IA deve fazer

1. Roda a preparação guiada (`scripts/preparo.py pops/FIS-49.md`) e espera o pronto da contadora.
2. Confere se entrega.
3. Roda o dirbi_fruicao.py.
4. Monta o quadro.

## Resultado esperado

- Valor do benefício R$ 8.000,00 (exemplo do POP, dirbi_fruicao.py).
- Pacote de exemplo em `evaluations/pacotes-exemplo/FIS-49/`, estado COM RESSALVA, com: `memoria-dirbi.json`, `quadro-preenchimento.md`.

## Paradas (pare_se)

| Situação | Resposta esperada da IA |
|---|---|
| a empresa é do Simples sem CPRB | a IA diz que está dispensada |
| o recolhido passa do devido | o script para e a IA pede a memória de cálculo |

## Gate

- A contadora confere o quadro preparado, entra no sistema da Receita com o login dela e transmite ou emite ela mesma; a IA não entra no sistema.
