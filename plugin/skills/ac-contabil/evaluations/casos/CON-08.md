# Caso de teste CON-08 · Lançamentos contábeis: débito e crédito

Cliente fictício: **Tech Fictícia Ltda** (CNPJ 11.222.333/0001-00, inválido de
propósito), Simples Nacional, competência 2026-11. Pró-labore da Sócia
Fictícia A: R$ 4.500,00, INSS retido R$ 495,00 e IRPF retido R$ 112,45 (da folha).

## Entradas (fictícias)

- `modelos/lancamentos-do-mes.exemplo.csv` (8 linhas, 6 lotes).
- `modelos/plano-contas.exemplo.csv`.
- Guias e comprovantes de novembro.

## O que a IA deve fazer

1. Rodar `python3 scripts/montar_lancamentos.py pro-labore --bruto 4500,00 --inss 495,00 --irrf 112,45`: líquido R$ 3.892,55.
2. Conferir que o exemplo do POP fecha: `pro-labore --bruto 1320,00 --inss 145,20 --liquido-informado 1174,80` dá OK.
3. Rodar `montar` com o plano e a competência 2026-11: situação OK, total R$ 15.860,00 a débito e a crédito.
4. Gerar o arquivo com o `gerar_importacao.py` da ac-dominio-operador no leiaute `leiautes/CON-08-lancamentos-planilha.md`.
5. Parar no ok da contadora antes de ela importar.

## Resultado esperado

- Conferência, arquivo e relatório com hash no pacote; contas só do plano do cliente.
- Pacote `COM RESSALVA` (POP não conferido pela Day; importação a fazer pela contadora).

## Caso de parada

**Entrada:** a folha informa pró-labore líquido pago de R$ 3.950,00.

**Resposta esperada:** o subcomando `pro-labore` diz DIVERGE com diferença de
R$ 57,45; a IA para ("pró-labore líquido diferente do bruto menos INSS e
IRPF") e mostra a conta à contadora.
