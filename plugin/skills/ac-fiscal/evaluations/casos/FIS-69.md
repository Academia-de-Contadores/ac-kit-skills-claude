# Casos de teste do FIS-69 · guia do parcelamento da dívida ativa

Receita: `portais/fis-69-parcelamento-divida-ativa.md` da ac-portais-governo
(modo guiado). Script: `scripts/controle_parcelas.py` da ac-fiscal. Fixture:
`evaluations/fixtures/parcelas-comercio.csv`.

## Caso 1: parcela 4 de 11/2026, em dia (pacote de exemplo)

- **Cliente:** Comércio Fictício de Utilidades Ltda (tem parcelamento).
- **Entradas:** negociação 9990001 deferida, parcelas 1 a 3 pagas.
- **O que a IA faz:** confere a tabela, lê a receita para a contadora, confere
  o demonstrativo e registra a parcela 4 com o valor da guia.
- **Resultado esperado:** sem pendência; próxima parcela 4.

## Caso 2: parcela 2 sem pagamento (parada)

- **Resultado esperado:** pendência de parcela vencida; a contadora decide antes de emitir.

## Caso 3: gov.br sem nível ouro (parada)

- **Resultado esperado:** a IA para; a contadora resolve o acesso.
