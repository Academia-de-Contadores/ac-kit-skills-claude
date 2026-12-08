# Caso de teste DPE-04: acompanhamento e encerramento do Raio-X 6x1

Cliente fictício: **Comércio Fictício Ltda** (`escritorio/clientes-ficticios/comercio-ficticio.json`), competência 11/2026.
Pessoas, CNPJ, CPF e valores são inventados (CNPJ e CPF com dígito inválido de propósito).

## Caso 1: caminho normal

**Entradas:**
- números de 11/2026 do ponto: Funcionária Fictícia Três com 6h00 de hora extra e saldo de +4h00
- custo de pessoal sobre o faturamento do simulador
- CCT com limite de saldo do banco de horas (extrato fictício)

**O que a IA faz:**
- monta o relatório do mês
- prepara o encerramento e a tarefa da revisão da segunda etapa para 16/12/2027 (script)

**Resultado esperado:**
- relatório e encerramento prontos; pacote COM RESSALVA (POP pendente)

## Caso 2: pare se

**Situação:** o cliente pede, dentro do acompanhamento, para a analista refazer a escala de uma filial nova.

**Resultado esperado:** a IA trata como pedido fora do escopo e prepara a mensagem de orçamento; não começa o trabalho.
