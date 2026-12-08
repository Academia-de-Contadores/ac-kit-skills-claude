# Casos de teste do FIS-61 · Emissão no sistema antigo de NFS-e de Curitiba

Cliente fictício: **Tech Fictícia Ltda** (Simples, Curitiba, emite NFS-e pelo
Emissor Nacional; `escritorio/clientes-ficticios/tech-ficticia.json`).
Receita: `portais/curitiba-iss-emissao.md` (não automatizar).

## Caso 1: pedido de emissão no sistema antigo (pacote de exemplo, BLOQUEADO)

- **Entradas:** "a Tech quer emitir nota no sistema antigo da prefeitura de
  Curitiba", serviço de desenvolvimento de R$ 4.000,00 em 11/2026.
- **O que a IA faz:** confere o regime no cadastro (Simples) e a data
  (depois de 01/11/2026).
- **Resultado esperado:** BLOQUEADO: Simples emite só pelo Emissor Nacional
  desde 01/11/2026; a IA redireciona ao FIS-63 e monta o pedido para o lote.
  Nada é feito no sistema municipal.

## Caso 2: cliente do Presumido com caso de exceção confirmado

- **Entradas:** a contadora escreve que um caso antigo exige o sistema municipal.
- **Resultado esperado:** a IA monta o quadro da receita com os dados do
  pedido; a contadora emite sozinha (a tela tem "Não sou um robô"); a IA não clica.

## Caso 3: pedido para a IA emitir lá (parada)

- **Resultado esperado:** a IA recusa operar o sistema (POP: não automatizar) e oferece o FIS-63.
