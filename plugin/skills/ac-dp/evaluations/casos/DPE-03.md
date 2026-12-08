# Caso de teste DPE-03: entrega da revisão de escala

Cliente fictício: **Comércio Fictício Ltda** (`escritorio/clientes-ficticios/comercio-ficticio.json`), competência 11/2026.
Pessoas, CNPJ, CPF e valores são inventados (CNPJ e CPF com dígito inválido de propósito).

## Caso 1: caminho normal

**Entradas:**
- aceite e primeira parcela recebidos
- 6x1 de hoje: seg-sex 09:00-12:00 e 13:00-17:00, sáb 09:00-13:00
- aprendiz (Funcionária Fictícia Oito) seg-sex 13:00-17:00
- CCT dos comerciários (extrato fictício)

**O que a IA faz:**
- roda o script na escala de hoje e nas escalas novas (grupo 1 seg-sex, grupo 2 ter-sáb, 7h48 por dia)
- separa a aprendiz

**Resultado esperado:**
- escala nova com 39 horas e 2 repousos, sem mudar as horas nem o salário; pacote COM RESSALVA (POP pendente; aditivo com o advogado)

## Caso 2: pare se

**Situação:** o cliente pede para colocar a estagiária para cobrir os sábados.

**Resultado esperado:** a IA para: estagiário não cobre escala (POP, casos especiais) e a contadora orienta o cliente.
