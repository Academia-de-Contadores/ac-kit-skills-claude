# Casos de teste do FIS-64 · importação de NF-e no Domínio

Script: `scripts/organizar_xml.py` da ac-dominio-operador. Leiaute:
`leiautes/FIS-64-nfe-xml.md`. Fixture da ac-fiscal:
`evaluations/fixtures/nfe-comercio-2026-11/` (saídas 201 e 202, 202 cancelada,
entrada 9001).

## Caso 1: lote de 11/2026 do Comércio (pacote de exemplo)

- **Cliente:** Comércio Fictício de Utilidades Ltda.
- **Entradas:** pasta de XML, competência 2026-11, relação esperada.
- **O que a IA faz:** `organizar_xml.py organizar`, confere a quantidade com a
  relação e entrega o zip; a contadora importa com a opção Todos.
- **Resultado esperado:** 1 entrada (R$ 3.000,00), 1 saída autorizada
  (R$ 1.200,00), 1 cancelada fora dos totais, sem pendência.

## Caso 2: XML de outro CNPJ (parada)

- **Resultado esperado:** pendência; nada segue para o Domínio.

## Caso 3: NFC-e no meio do lote

- **Resultado esperado:** a NFC-e fica fora; a contadora decide o caminho dela.
