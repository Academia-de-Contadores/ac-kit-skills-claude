# Caso de teste FIS-47 · EFD ICMS/IPI no Lucro Presumido

Cliente fictício: Comércio Fictício de Utilidades Ltda (CNPJ 22.333.444/0001-00, dígito inválido de propósito). Competência 11/2026.

## Entradas (fictícias)

- `conferencia-icms.csv` (em `evaluations/pacotes-exemplo/FIS-47/entradas/`)

## O que a IA deve fazer

1. Roda a preparação guiada (`scripts/preparo.py pops/FIS-47.md`) e espera o pronto da contadora.
2. Compara Domínio, guia e EFD.
3. Lê a validação.

## Resultado esperado

- BATE nos dois itens (conferir_valores.py).
- Pacote de exemplo em `evaluations/pacotes-exemplo/FIS-47/`, estado COM RESSALVA, com: `conferencia-icms.json`, `validacao-pva.md`.

## Paradas (pare_se)

| Situação | Resposta esperada da IA |
|---|---|
| a apuração diverge da guia | a IA marca DIVERGE e a contadora decide antes de transmitir |
| é retificadora | a contadora decide |

## Gate

- A contadora confere o relatório de validação e a conferência, assina com o certificado e transmite ela mesma no programa da Receita.
