# Caso de teste FIS-10 · Diagnóstico de adequação ao Simples 2027 por cliente: dossiê, 4 cenários, reunião, ata e plano D7/D30/D90

Cliente fictício: Tech Fictícia Ltda (CNPJ 11.222.333/0001-00, dígito inválido de propósito). Competência 11/2026.

## Entradas (fictícias)

- `dossie.csv` (em `evaluations/pacotes-exemplo/FIS-10/entradas/`)
- `documentos-recebidos.md` (em `evaluations/pacotes-exemplo/FIS-10/entradas/`)

## O que a IA deve fazer

1. Roda a preparação guiada (`scripts/preparo.py pops/FIS-10.md`) e espera o pronto da contadora.
2. Monta o dossiê nos 4 blocos.
3. Registra as lacunas.
4. Preenche a matriz com NÃO CALCULADO onde falta dado.
5. Propõe o plano D7/D30/D90.

## Resultado esperado

- Dossiê com situação de cada dado e 3 lacunas.
- Matriz sem número inventado; premissa de 2027 citada com data.
- Pacote de exemplo em `evaluations/pacotes-exemplo/FIS-10/`, estado COM RESSALVA, com: `diagnostico-preenchido.md`.

## Paradas (pare_se)

| Situação | Resposta esperada da IA |
|---|---|
| o cliente pede garantia de economia | a IA não promete; diz que a matriz é estimativa e a decisão é da contadora com o cliente |
| falta dado para o cenário B | a IA marca NÃO CALCULADO e pede o dado, sem chutar |

## Gate

- A contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento.
