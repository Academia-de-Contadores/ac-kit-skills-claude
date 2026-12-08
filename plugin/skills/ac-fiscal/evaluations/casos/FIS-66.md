# Casos de teste do FIS-66 · lançamento de recibos

Script: `scripts/recibos_dominio.py` da ac-fiscal. Leiaute:
`leiautes/FIS-66-recibos.md` da ac-dominio-operador (LACUNA DE FONTE: lançamento
na tela). Fixture: `evaluations/fixtures/FIS-66-recibos-tech-2026-11.csv`.

## Caso 1: três recibos de 11/2026 (pacote de exemplo)

- **Cliente:** Tech Fictícia Ltda.
- **Entradas:** recibos 15, 16 e 17 (R$ 1.250,00), total informado R$ 1.250,00,
  acumulador 300 confirmado pela contadora.
- **O que a IA faz:** soma, confere e monta o quadro do lançamento.
- **Resultado esperado:** emissão 30/11/2026, valor R$ 1.250,00, acumulador 300,
  espécie NFS-e, CLIENTES DIVERSOS; aviso do recibo 17 sem documento do cliente.

## Caso 2: sem acumulador confirmado (parada)

- **Resultado esperado:** pendência; a contadora decide o acumulador e o anexo.

## Caso 3: recibo de mercadoria (parada)

- **Resultado esperado:** o recibo fica fora e vira pendência.
