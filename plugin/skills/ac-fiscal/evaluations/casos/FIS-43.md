# Caso de teste FIS-43 · Download e instalação do certificado digital e-CPF ou e-CNPJ

Cliente fictício: Tech Fictícia Ltda (CNPJ 11.222.333/0001-00, dígito inválido de propósito). Competência 11/2026.

## Entradas (fictícias)

- arquivo e-CNPJ A1 (fictício) recebido por e-mail
- titular Tech Fictícia Ltda, validade 12/2027

## O que a IA deve fazer

1. Roda a preparação guiada (`scripts/preparo.py pops/FIS-43.md`) e espera o pronto da contadora.
2. Confere titular, tipo e validade.
3. Guia a instalação.
4. Atualiza a ficha de controle.

## Resultado esperado

- Ficha de controle com lembrete 60 dias antes do vencimento; sem senha registrada.

## Paradas (pare_se)

| Situação | Resposta esperada da IA |
|---|---|
| a senha veio no mesmo e-mail do arquivo | a IA avisa e pede confirmação da contadora com o cliente |
| o certificado é A3 | a IA diz que não há arquivo a instalar; segue o processo do token |

## Gate

- A contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento.
