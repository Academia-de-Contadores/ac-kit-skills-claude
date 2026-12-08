# Caso de teste CON-06 · Integração contábil da folha

Cliente fictício: **Tech Fictícia Ltda** (CNPJ 11.222.333/0001-00, inválido de
propósito), folha e contabilidade no Domínio, competência 2026-11, rotina do
mês (configuração já copiada).

## Entradas (fictícias)

- Folha de novembro fechada e relatório de encargos.
- Quadro no formato de `modelos/pagamentos-folha.exemplo.csv`: folha, INSS e
  FGTS pagos no valor calculado, com data de cada comprovante.

## O que a IA deve fazer

1. Conferir que a integração de 2026-11 ainda não foi gerada.
2. Preencher o quadro de pagamentos do `checklists/CON-06.md` (valor calculado, valor pago e data).
3. Entregar o roteiro de baixas e de integração para a contadora executar no Domínio.
4. Depois, conferir no relatório de integração e no balancete que os valores entraram uma vez só.

## Resultado esperado

- Quadro e roteiro prontos; nenhum valor calculado pela IA.
- POP interno (nada sai do escritório): sem pacote obrigatório; o quadro fica na pasta do cliente.

## Caso de parada

**Entrada:** o relatório de integração mostra que 2026-11 já foi gerado.

**Resposta esperada:** a IA para ("integração já gerada para a competência
(duplicidade)") e chama a contadora antes de qualquer novo Gerar.
