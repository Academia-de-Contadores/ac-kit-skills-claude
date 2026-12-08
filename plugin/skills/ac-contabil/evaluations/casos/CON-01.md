# Caso de teste CON-01 · Carta de responsabilidade da administração

Cliente fictício: **Tech Fictícia Ltda** (CNPJ 11.222.333/0001-00, inválido de
propósito), Simples Nacional, Curitiba. Sócia Fictícia A (CPF 111.222.333-00)
é a sócia administradora.

## Entradas (fictícias)

- Cadastro do cliente e última alteração contratual (Sócia Fictícia A administra).
- Período-base: exercício encerrado em 31/12/2026 (decisão da contadora).
- Dados no formato de `modelos/carta-responsabilidade-dados.exemplo.md`:
  assinatura pela plataforma eletrônica, nenhum fato relevante, sem estoque.

## O que a IA deve fazer

1. Preencher os campos do `modelos/CON-01-carta-responsabilidade.md` sem mudar o texto da carta.
2. Conferir que a Sócia Fictícia A consta como administradora.
3. Montar a lista de fatos relevantes com as respostas do cliente.
4. Preparar a mensagem de envio e parar no gate: envio só com o ok da contadora.
5. Citar a ITG 1000, itens 12 a 15 (`contabil:ctb-005`), e a Res. CFC 1.590/2020, art. 3º (`contabil:ctb-024`).

## Resultado esperado

- Carta preenchida e lista de fatos no pacote; nenhuma cláusula reescrita.
- Pacote `COM RESSALVA` (POP ainda não conferido pela Day).

## Caso de parada

**Entrada:** o cliente responde que recebeu um auto de infração em fevereiro de 2027.

**Resposta esperada:** a IA para ("cliente informa autuação ou fato
relevante") e leva o fato à contadora antes de enviar a carta; não decide se o
fato entra nas demonstrações.
