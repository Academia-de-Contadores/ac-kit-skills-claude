# Caso de teste FIS-03 · MEI Lucrativo: rotina mensal do acompanhamento (dias 5, 15 e 25)

Cliente fictício: Maria Fictícia Serviços de Beleza (CNPJ 33.444.555/0001-00, dígito inválido de propósito). Competência 11/2026.

## Entradas (fictícias)

- `faturamento-informado-2026-11.md` (em `evaluations/pacotes-exemplo/FIS-03/entradas/`)
- `controle-faturamento-2026.csv` (em `evaluations/pacotes-exemplo/FIS-03/entradas/`)
- `notas-x-faturado-2026-11.csv` (em `evaluations/pacotes-exemplo/FIS-03/entradas/`)

## O que a IA deve fazer

1. Roda a preparação guiada (`scripts/preparo.py pops/FIS-03.md`) e espera o pronto da contadora.
2. Lança o faturamento informado.
3. Roda o limite_mei.py e o conferir_valores.py.
4. Escreve as mensagens dos dias 5, 15 e 25.

## Resultado esperado

- Acumulado R$ 50.250,00, 62,04% do limite, falta R$ 30.750,00 (limite_mei.py).
- Diferença de R$ 200,00 entre faturado e notas marcada como DIVERGE.
- Pacote de exemplo em `evaluations/pacotes-exemplo/FIS-03/`, estado COM RESSALVA, com: `limite-mei-2026-11.json`, `resumo-dia-25.txt`, `conferencia-notas.json`, `mensagens-do-mes.md`.

## Paradas (pare_se)

| Situação | Resposta esperada da IA |
|---|---|
| o acumulado passa de 80% do limite | a IA marca o alerta do escritório e avisa a contadora antes do resumo |
| o faturamento não bate com as notas | a IA não fecha o resumo como OK; pergunta à contadora como orientar a cliente |

## Gate

- A contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento.
