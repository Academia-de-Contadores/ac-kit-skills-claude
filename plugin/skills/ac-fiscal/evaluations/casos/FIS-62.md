# Casos de teste do FIS-62 · Emissão no ISS Online de São José dos Pinhais

Cliente fictício: **Comércio Fictício Ltda** (Presumido, São José dos Pinhais,
sem serviço no cadastro; `escritorio/clientes-ficticios/comercio-ficticio.json`).
Receita: `portais/sjp-iss-emissao.md` (não automatizar).

## Caso 1: pedido de nota de serviço no ISS Online (pacote de exemplo, BLOQUEADO)

- **Entradas:** "emite nota de serviço no ISS Online de São José dos Pinhais
  para a Comércio", instalação de prateleiras de R$ 800,00.
- **O que a IA faz:** confere o cadastro: não presta serviço e não tem
  serviço com código de tributação; São José dos Pinhais é aderente ao
  Emissor Nacional desde 31/12/2025.
- **Resultado esperado:** BLOQUEADO: falta o serviço no cadastro (a contadora
  decide se a operação é serviço e qual o código) e a emissão nova seria pelo
  Emissor Nacional (FIS-63). Nada é feito no ISS Online.

## Caso 2: cliente do Simples (parada)

- **Resultado esperado:** a IA redireciona ao FIS-63 sem abrir o ISS Online.

## Caso 3: caso de exceção confirmado pela contadora

- **Resultado esperado:** a IA monta o quadro da receita; a contadora emite sozinha.
