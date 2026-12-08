# Caso de teste FIS-75 · Lucro Presumido para prestação de serviços

Cliente fictício: Comércio Fictício de Utilidades Ltda (CNPJ 22.333.444/0001-00, dígito inválido de propósito). Competência 11/2026.

## Entradas (fictícias)

- `faturamento-trimestre.json` (em `evaluations/pacotes-exemplo/FIS-75/entradas/`)

## O que a IA deve fazer

1. Roda a preparação guiada (`scripts/preparo.py pops/FIS-75.md`) e espera o pronto da contadora.
2. Roda o simulador_tributario.py com o trimestre.
3. Preenche o guia.

## Resultado esperado

- Total do trimestre R$ 305.600,27 com ISS de R$ 44.466,82 (simulador_tributario.py).
- Pacote de exemplo em `evaluations/pacotes-exemplo/FIS-75/`, estado COM RESSALVA, com: `quadro-trimestre.json`, `guia-cliente.md`.

## Paradas (pare_se)

| Situação | Resposta esperada da IA |
|---|---|
| a empresa ainda pode estar no Simples | a IA encaminha ao FIS-10 |
| pedem a CBS de 2027 no guia | o script recusa 2027; a IA deixa fora |

## Gate

- A contadora aprova o texto e os valores antes de qualquer envio ao cliente.
