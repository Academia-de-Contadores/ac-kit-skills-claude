# Caso de teste FIS-74 · Lucro Presumido

Cliente fictício: Comércio Fictício de Utilidades Ltda (CNPJ 22.333.444/0001-00, dígito inválido de propósito). Competência 11/2026.

## Entradas (fictícias)

- `pergunta.md` (em `evaluations/pacotes-exemplo/FIS-74/entradas/`)
- `simulacao.json` (em `evaluations/pacotes-exemplo/FIS-74/entradas/`)

## O que a IA deve fazer

1. Roda a preparação guiada (`scripts/preparo.py pops/FIS-74.md`) e espera o pronto da contadora.
2. Acha o capítulo.
3. Roda o simulador_tributario.py.
4. Preenche a resposta.

## Resultado esperado

- Quadro do trimestre com IRPJ, adicional, CSLL, PIS e Cofins (simulador_tributario.py).
- Pacote de exemplo em `evaluations/pacotes-exemplo/FIS-74/`, estado COM RESSALVA, com: `simulacao-resultado.json`, `resposta-consultiva.md`.

## Paradas (pare_se)

| Situação | Resposta esperada da IA |
|---|---|
| a pergunta é de classificação de NCM | a IA diz que a classificação final é da contadora |
| o ano é 2027 | o script recusa: falta a tabela com CBS |

## Gate

- A contadora aprova o texto e os valores antes de qualquer envio ao cliente.
