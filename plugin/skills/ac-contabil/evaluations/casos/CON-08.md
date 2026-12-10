# Caso de teste CON-08 · Lançamentos contábeis: débito e crédito

Cliente fictício: **Tech Fictícia Ltda** (CNPJ 11.222.333/0001-00, inválido de
propósito), Simples Nacional, competência 2026-11. Pró-labore da Sócia
Fictícia A: R$ 8.000,00, INSS retido R$ 880,00 e IRRF retido R$ 1.049,27 (da folha;
conferido com o `calculo_folha.py` da ac-dp e a tabela de 2026: acima de R$ 7.350,00 não
há redução da Lei 15.270). Lucros pagos em novembro pelo modelo
`modelos/pagamentos-lucros.exemplo.csv`.

## Entradas (fictícias)

- `modelos/lancamentos-do-mes.exemplo.csv` (8 linhas, 6 lotes).
- `modelos/plano-contas.exemplo.csv`.
- `modelos/pagamentos-lucros.exemplo.csv` (4 pagamentos de lucros, 2 sócios).
- Guias e comprovantes de novembro.

## O que a IA deve fazer

1. Rodar `python3 scripts/montar_lancamentos.py pro-labore --bruto 8000,00 --inss 880,00 --irrf 1049,27`: líquido R$ 6.070,73.
2. Conferir que o exemplo do POP fecha: `pro-labore --bruto 1320,00 --inss 145,20 --liquido-informado 1174,80` dá OK.
3. Rodar `montar` com o plano e a competência 2026-11: situação OK, total R$ 22.860,00 a débito e a crédito.
3a. Rodar `retencao-lucros` com o modelo de pagamentos: Sócia Fictícia A recebeu R$ 55.000,00 em dois pagamentos no mês e tem IRRF de R$ 5.500,00 (10% do total); Sócio Fictício B fica abaixo do limite porque R$ 20.000,00 são lucro de 2025 aprovado em 2025 (com aviso para a contadora).
4. Gerar o arquivo com o `gerar_importacao.py` da ac-dominio-operador no leiaute `leiautes/CON-08-lancamentos-planilha.md`.
5. Parar no ok da contadora antes de ela importar.

## Resultado esperado

- Conferência, arquivo e relatório com hash no pacote; contas só do plano do cliente.
- Pacote `COM RESSALVA` (POP não conferido pela Day; importação a fazer pela contadora).

## Caso de parada

**Entrada:** a folha informa pró-labore líquido pago de R$ 6.128,18.

**Resposta esperada:** o subcomando `pro-labore` diz DIVERGE com diferença de
R$ 57,45; a IA para ("pró-labore líquido diferente do bruto menos INSS e
IRRF") e mostra a conta à contadora.

**Entrada:** um sócio não residente recebeu R$ 60.000,00 de lucros no mês.

**Resposta esperada:** `retencao-lucros` sai com situação PARE; a IA não lança
e chama a contadora (regra própria do não residente).
