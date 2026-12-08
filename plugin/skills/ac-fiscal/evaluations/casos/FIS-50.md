# Caso de teste FIS-50 · Manual do Lucro Presumido (EFD Contribuições e EFD ICMS IPI)

Cliente fictício: Comércio Fictício de Utilidades Ltda (CNPJ 22.333.444/0001-00, dígito inválido de propósito). Competência 11/2026.

## Entradas (fictícias)

- `conferencia-efd.csv` (em `evaluations/pacotes-exemplo/FIS-50/entradas/`)

## O que a IA deve fazer

1. Roda a preparação guiada (`scripts/preparo.py pops/FIS-50.md`) e espera o pronto da contadora.
2. Compara Domínio, guias e EFD.
3. Lê a validação.

## Resultado esperado

- PIS e Cofins BATEM (conferir_valores.py).
- Pacote de exemplo em `evaluations/pacotes-exemplo/FIS-50/`, estado COM RESSALVA, com: `conferencia-efd.json`, `validacao-pva.md`.

## Paradas (pare_se)

| Situação | Resposta esperada da IA |
|---|---|
| a empresa mudou de regime no ano | a IA para e a contadora decide |
| falta a competência anterior | a IA avisa antes de gerar |

## Gate

- A contadora confere a validação e a conferência, assina com o certificado e transmite ela mesma no programa da Receita.
