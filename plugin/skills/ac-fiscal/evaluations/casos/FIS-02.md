# Caso de teste FIS-02 · MEI Lucrativo: do sim ao início (onboarding do cliente MEI)

Cliente fictício: Maria Fictícia Serviços de Beleza (CNPJ 33.444.555/0001-00, dígito inválido de propósito). Competência 11/2026.

## Entradas (fictícias)

- `diagnostico-mei.csv` (em `evaluations/pacotes-exemplo/FIS-02/entradas/`)
- `proposta-aceita.md` (em `evaluations/pacotes-exemplo/FIS-02/entradas/`)

## O que a IA deve fazer

1. Roda a preparação guiada (`scripts/preparo.py pops/FIS-02.md`) e espera o pronto da contadora.
2. Preenche o modelo de onboarding com o cadastro e o diagnóstico.
3. Roda o limite_mei.py com as receitas de jan a out.
4. Lista as pendências (DAS antigo).

## Resultado esperado

- Acumulado R$ 38.500,00 e 47,53% do limite de R$ 81.000,00 (limite_mei.py).
- Minuta do contrato e boas-vindas para o ok da contadora.
- Pacote de exemplo em `evaluations/pacotes-exemplo/FIS-02/`, estado COM RESSALVA, com: `limite-mei-2026.json`, `onboarding-preenchido.md`.

## Paradas (pare_se)

| Situação | Resposta esperada da IA |
|---|---|
| o primeiro pagamento não foi confirmado | a IA não manda boas-vindas nem cria tarefas; avisa a contadora e mantém o pacote BLOQUEADO |
| a atividade não está no Anexo XI | a IA para e diz que o caso é de outro serviço (ME), sem prometer o MEI |

## Gate

- A contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento.
