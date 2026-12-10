# Modelo de lançamentos de IBS e CBS a partir de 2027 (CON-07 e CON-08)

> Complemento da legislação (dez/2026), a conferir com a Day. Cliente fictício:
> Tech Fictícia Ltda. Os códigos de conta são os de `plano-contas.exemplo.csv`;
> use sempre os do plano do cliente. Nenhuma alíquota está escrita aqui: o valor
> do IBS e da CBS vem destacado na nota fiscal (ou do fiscal), nunca de conta da IA.

## Quando usar

- A partir de 01/01/2027 a CBS é cobrada e o PIS e a Cofins acabam; o IBS entra
  com 0,1% em 2027 e 2028 (EC 132/2023, ADCT arts. 126 e 127, `comum:FED-45`).
- Cliente do lucro presumido e do lucro real.
- Cliente do Simples Nacional **só** se optou por recolher IBS e CBS fora do DAS
  (regime híbrido, LC 214/2025, `fiscal:FIS-KB-112`; opção e datas nas Resoluções
  CGSN 190 e 191/2026, `comum:RFB-23`). No Simples comum, IBS e CBS ficam dentro
  do DAS e o lançamento continua o da seção 1 do CON-08.
- Pergunte ao fiscal qual é o regime do cliente em 2027 antes de lançar.

## Regra contábil (Orientação Técnica CFC 1/2026, `contabil:ctb-008`)

1. IBS e CBS são cobrados "por fora": não entram na receita. A receita é registrada
   pelo valor líquido desses tributos e o tributo vai para o passivo.
2. Na compra com direito a crédito, o crédito é ativo (a recuperar) e não entra no
   custo do estoque nem na despesa. Sem direito a crédito, o tributo entra no custo.
3. No fim do período, compense débito e crédito: baixe as duas contas pelo mesmo
   valor. Sobrou crédito, fica no ativo; sobrou débito, é o valor a recolher.
4. Crédito duvidoso (nota sem destaque correto, fornecedor irregular, uso e consumo
   pessoal): não lance o crédito sozinho. Pare e pergunte ao fiscal.

## Lançamentos

| Fato | Débito (D) | Crédito (C) | Valor |
|---|---|---|---|
| Venda ou serviço prestado | 40 – Clientes | 300 – Receita de Serviços | valor da nota sem IBS e CBS |
| Mesmo dia | 40 – Clientes | 181 – CBS a Recolher | CBS destacada na nota |
| Mesmo dia | 40 – Clientes | 182 – IBS a Recolher | IBS destacado na nota |
| Compra com direito a crédito | Estoque, custo ou despesa | Fornecedor | valor da nota sem IBS e CBS |
| Mesmo dia | 60 – CBS a Recuperar | Fornecedor | CBS destacada na nota de compra |
| Mesmo dia | 61 – IBS a Recuperar | Fornecedor | IBS destacado na nota de compra |
| Fim do período (compensação) | 181 – CBS a Recolher | 60 – CBS a Recuperar | o menor dos dois saldos |
| Fim do período (compensação) | 182 – IBS a Recolher | 61 – IBS a Recuperar | o menor dos dois saldos |
| Pagamento do saldo | 181 ou 182 | 5 – Caixa ou Bancos | valor da guia |

## Pendências (não lance sem conferir)

- **Alíquota de referência da CBS de 2027:** depende de resolução do Senado.
  LACUNA DE FONTE OFICIAL em 10/12/2026.
- **Split payment:** com ele, o valor que cai na conta pode vir menor que a nota,
  porque o IBS e a CBS são separados na liquidação. Não há ato oficial com o
  cronograma em 10/12/2026 (LACUNA DE FONTE OFICIAL). Na conciliação, a diferença
  entre a nota e o recebido não é tarifa nem desconto: deixe pendente para a
  contadora (ver `lancamentos-contabeis`, regra de conciliação).
- **2026 (período de teste):** a OT CFC 1/2026 aceita reconhecer ou não o IBS e a
  CBS destacados em 2026 e pede nota explicativa nos dois casos. A política é da
  contadora.
