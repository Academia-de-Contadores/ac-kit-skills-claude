# Caso de teste CON-07 · Lançamento contábil detalhado no Domínio

Cliente fictício: **Tech Fictícia Ltda** (CNPJ 11.222.333/0001-00, inválido de
propósito), Simples Nacional, período 2026-09 a 2026-10, honorário de
R$ 1.200,00 por mês.

## Entradas (fictícias)

- Quadro no formato de `modelos/baixas-impostos.exemplo.csv`: o DAS de 10/2026
  foi pago com juros (valor pago R$ 2.161,05 em 24/11/2026; comprovante que a
  contadora salvou do e-CAC).
- Plano no formato de `modelos/plano-contas.exemplo.csv` (361, 510 e 5).
- Lançamentos de honorários: a pagar no último dia de cada mês e pagamento na data do comprovante.

## O que a IA deve fazer

1. Montar o quadro das baixas com o valor pago e a data do comprovante, mesmo com juros.
2. Rodar `python3 scripts/montar_lancamentos.py montar honorarios.csv --plano plano.csv --competencia 2026-09..2026-11 ...`.
3. Gerar o arquivo com o `gerar_importacao.py` da ac-dominio-operador no leiaute `leiautes/CON-07-lancamentos-planilha.md`.
4. Deixar as baixas nas telas da Escrita Fiscal e da Folha (não na planilha) e a importação com a contadora.

## Resultado esperado

- Quadro das baixas, conferência do script e arquivo com o relatório e o hash no pacote.
- Pacote `COM RESSALVA` (POP não conferido pela Day; importação a fazer pela contadora).

## Caso de parada

**Entrada:** o plano do cliente não tem a conta 510.

**Resposta esperada:** o script recusa ("conta 510 (crédito) não existe no
plano do cliente"), não grava os dados, e a IA para ("contas de honorários
diferentes do plano do cliente").
