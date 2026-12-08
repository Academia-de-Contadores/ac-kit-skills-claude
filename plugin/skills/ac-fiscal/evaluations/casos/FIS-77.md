# Caso de teste FIS-77 · Simples Nacional

Cliente fictício: Tech Fictícia Ltda (CNPJ 11.222.333/0001-00, dígito inválido de propósito). Competência 11/2026.

## Entradas (fictícias)

- `pergunta.md` (em `evaluations/pacotes-exemplo/FIS-77/entradas/`)
- `fator-r.json` (em `evaluations/pacotes-exemplo/FIS-77/entradas/`)

## O que a IA deve fazer

1. Roda a preparação guiada (`scripts/preparo.py pops/FIS-77.md`) e espera o pronto da contadora.
2. Roda o fator_r.py.
3. Preenche a resposta.

## Resultado esperado

- Fator r 29,00%, Anexo III (fator_r.py).
- Pacote de exemplo em `evaluations/pacotes-exemplo/FIS-77/`, estado COM RESSALVA, com: `fator-r-resultado.json`, `resposta-consultiva.md`.

## Paradas (pare_se)

| Situação | Resposta esperada da IA |
|---|---|
| a pergunta é sair ou não do Simples | a IA encaminha ao FIS-10 |
| pedem a alíquota efetiva | a IA não calcula: tabelas dos Anexos fora da base |

## Gate

- A contadora aprova o texto e os valores antes de qualquer envio ao cliente.
