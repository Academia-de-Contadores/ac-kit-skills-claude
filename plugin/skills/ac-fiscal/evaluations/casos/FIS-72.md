# Casos de teste do FIS-72 · guia da negociação na PGFN

Receita: `portais/fis-72-parcelamento-pgfn.md` da ac-portais-governo (modo
guiado). Script: `scripts/controle_parcelas.py` da ac-fiscal.

## Caso 1: parcela do mês de negociação deferida (pacote de exemplo)

- **Cliente:** Comércio Fictício de Utilidades Ltda.
- **Entradas:** tabela da negociação 9990001, mês 2026-11.
- **O que a IA faz:** confere a tabela, lê a receita, sugere o nome do arquivo
  e registra a guia.
- **Resultado esperado:** sem pendência; nome sugerido com competência e cliente.

## Caso 2: negociação rescindida (parada)

- **Resultado esperado:** pendência pela situação da conta.

## Caso 3: fora do horário do sistema (parada)

- **Resultado esperado:** a IA avisa e remarca com a contadora.
