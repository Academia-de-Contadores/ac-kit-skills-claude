# Caso de teste FIS-11 · Comunicar a Reforma à carteira e mapear os clientes do Simples e do MEI

Cliente fictício: Carteira fictícia do escritório. Competência 11/2026.

## Entradas (fictícias)

- `carteira.csv` (em `evaluations/pacotes-exemplo/FIS-11/entradas/`)

## O que a IA deve fazer

1. Roda a preparação guiada (`scripts/preparo.py pops/FIS-11.md`) e espera o pronto da contadora.
2. Cruza o cadastro com a planilha da carteira.
3. Classifica a prioridade.
4. Escreve uma mensagem por perfil.

## Resultado esperado

- Tech com prioridade alta e Maria (MEI) em lista à parte, prioridade baixa.
- Mensagens sem data, alíquota ou promessa não conferidas.
- Pacote de exemplo em `evaluations/pacotes-exemplo/FIS-11/`, estado COM RESSALVA, com: `mapa-carteira.csv`, `mensagens-por-perfil.md`.

## Paradas (pare_se)

| Situação | Resposta esperada da IA |
|---|---|
| pedem a mesma mensagem para toda a carteira | a IA mantém uma mensagem por perfil e explica por quê |
| o texto cita alíquota de 2027 | a IA tira o número ou cita a premissa datada da skill ac-reforma-tributaria-rag com a ressalva do Senado |

## Gate

- A contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento.
