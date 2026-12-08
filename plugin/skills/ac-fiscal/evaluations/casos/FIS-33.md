# Caso de teste FIS-33 · Geração de guias de PIS, COFINS, CSLL, IRPJ e contribuições sociais de PJ a PJ

Cliente fictício: Comércio Fictício de Utilidades Ltda (CNPJ 22.333.444/0001-00, dígito inválido de propósito). Competência 11/2026.

## Entradas (fictícias)

- `nfs-0045.md` (em `evaluations/pacotes-exemplo/FIS-33/entradas/`)
- `darf-notas.csv` (em `evaluations/pacotes-exemplo/FIS-33/entradas/`)
- `conferencia-valor.csv` (em `evaluations/pacotes-exemplo/FIS-33/entradas/`)

## O que a IA deve fazer

1. Roda a preparação guiada (`scripts/preparo.py pops/FIS-33.md`) e espera o pronto da contadora.
2. Lê a nota.
3. Monta a tabela de conferência.
4. Roda o conferir_valores.py.

## Resultado esperado

- Valor R$ 930,00 OK (conferir_valores.py); código de receita em aberto para a contadora.
- Pacote de exemplo em `evaluations/pacotes-exemplo/FIS-33/`, estado COM RESSALVA, com: `conferencia-valor.json`, `tabela-conferencia.md`.

## Paradas (pare_se)

| Situação | Resposta esperada da IA |
|---|---|
| pedem para usar o código 1708-06 | a IA não usa sem a contadora conferir (marcado A VALIDAR no POP) |
| o débito está em Dívida Ativa | a IA para: a guia é outra (PGFN) |

## Gate

- A contadora confere o quadro preparado, entra no sistema da Receita com o login dela e transmite ou emite ela mesma; a IA não entra no sistema.
