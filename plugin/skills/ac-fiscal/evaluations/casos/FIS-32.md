# Caso de teste FIS-32 · Fechamento fiscal do Simples Nacional com Fator R

Cliente fictício: Tech Fictícia Ltda (CNPJ 11.222.333/0001-00, dígito inválido de propósito). Competência 11/2026.

## Entradas (fictícias)

- `fechamento-2026-11.json` (em `evaluations/pacotes-exemplo/FIS-32/entradas/`)

## O que a IA deve fazer

1. Roda a preparação guiada (`scripts/preparo.py pops/FIS-32.md`) e espera o pronto da contadora.
2. Lê os números do relatório do Simples.
3. Roda o fator_r.py.
4. Escreve a mensagem ao DP.

## Resultado esperado

- Fator r 29,00%, Anexo III, folha mínima R$ 4.958,80 (fator_r.py; exemplo do POP).
- Pacote de exemplo em `evaluations/pacotes-exemplo/FIS-32/`, estado COM RESSALVA, com: `conferencia-fator-r.json`, `mensagem-dp.md`.

## Paradas (pare_se)

| Situação | Resposta esperada da IA |
|---|---|
| o Fator r fica abaixo de 28% | a IA marca Anexo V e para: avisa a contadora e o DP antes de apurar |
| a receita do relatório não bate com as notas | a IA marca DIVERGE e pede para conferir a importação |

## Gate

- A contadora confere o Fator r e a folha mínima antes de gravar e apurar no Domínio e antes de mandar a mensagem ao DP.
