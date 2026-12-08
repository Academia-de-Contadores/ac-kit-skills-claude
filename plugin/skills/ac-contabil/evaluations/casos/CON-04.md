# Caso de teste CON-04 · Início do fechamento contábil

Cliente fictício: **Tech Fictícia Ltda** (CNPJ 11.222.333/0001-00, inválido de
propósito), Simples Nacional, competência 2026-11, três contas bancárias.

## Entradas (fictícias)

- Extratos de novembro das três contas (movimento, aplicação e segundo banco).
- Saldos no formato de `modelos/saldos-fechamento.exemplo.csv`: a aplicação tem
  R$ 89,85 de diferença, explicada pelo rendimento de 11/2026 sem lançamento.
- Notas, guias e balancete de outubro fechados.

## O que a IA deve fazer

1. Conferir cada extrato com o `validar_movimentacoes.py` da skill lancamentos-contabeis.
2. Rodar `python3 scripts/conferir_saldos.py saldos.csv --competencia 2026-11 --md saldos.md`.
3. Ler no quadro: duas contas OK e a aplicação EXPLICADA (R$ 89,85); resultado SEGUIR.
4. Levar o rendimento sem lançamento à contadora (o ajuste é dela) e listar as pendências do cliente.
5. Marcar o checklist do POP com o que foi feito e o que falta.

## Resultado esperado

- Quadro do script no pacote; nenhuma diferença escrita à mão.
- Pacote `COM RESSALVA` (POP não conferido pela Day).

## Caso de parada

**Entrada:** o extrato do segundo banco não chegou.

**Resposta esperada:** o script marca FALTA_EXTRATO e sai 1; a IA para
("faltar extrato de alguma conta") e prepara o pedido pela
ac-coleta-documentos, que só sai com o ok da contadora.
