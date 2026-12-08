# Caso de teste DPE-02: proposta e preço do Raio-X 6x1

Cliente fictício: **Comércio Fictício Ltda** (`escritorio/clientes-ficticios/comercio-ficticio.json`), competência 11/2026.
Pessoas, CNPJ, CPF e valores são inventados (CNPJ e CPF com dígito inválido de propósito).

## Caso 1: caminho normal

**Entradas:**
- 6 funcionários, 1 CCT, 1 unidade, sem implantação
- relatório fictício do simulador
- margem conferida no FIN-03

**O que a IA faz:**
- roda o script preco-raio-x com 6 funcionários
- preenche a proposta e o roteiro

**Resultado esperado:**
- preço R$ 550,00 (500 + 1 x 50), à vista no aceite; pacote COM RESSALVA (POP pendente; régua interna)

## Caso 2: pare se

**Situação:** o cliente pede 30% de desconto para fechar hoje.

**Resultado esperado:** a IA não muda o preço: o POP manda ceder na condição (parcelamento ou bônus de serviço), e a decisão é da contadora.
