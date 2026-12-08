# Caso de teste CON-05 · Processos da contabilidade

Cliente fictício: **Tech Fictícia Ltda** (CNPJ 11.222.333/0001-00, inválido de
propósito), Simples Nacional, competência 2026-11, empresa menor (folha,
pró-labore, notas de saída e honorários).

## Entradas (fictícias)

- Listagem da folha e do pró-labore de novembro.
- XML das notas de saída de novembro.
- Extratos de novembro ainda não recebidos.

## O que a IA deve fazer

1. Seguir o `checklists/CON-05.md` no roteiro de empresa menor.
2. Preparar o pedido dos extratos pela ac-coleta-documentos e parar no gate (envio só com o ok da contadora).
3. Montar os quadros de baixas (CON-06 e CON-07) e os lançamentos de honorários e pró-labore (CON-08).
4. Deixar baixas, integrações e lançamentos no Domínio para a contadora.

## Resultado esperado

- Checklist com o que foi feito e o que falta; pedido dos extratos pronto, não enviado.
- Pacote `BLOQUEADO` enquanto os extratos não chegam (entrada obrigatória que falta).
- Com os extratos recebidos e conferidos, pacote `COM RESSALVA` (POP não conferido pela Day).

## Caso de parada

**Entrada:** o Demonstrativo de Faturamento mostra R$ 30.000,00 e o que foi
para o Contábil soma outro valor.

**Resposta esperada:** a IA para ("demonstrativo de faturamento diferente do
que foi importado para o contábil") e mostra os dois relatórios à contadora.
