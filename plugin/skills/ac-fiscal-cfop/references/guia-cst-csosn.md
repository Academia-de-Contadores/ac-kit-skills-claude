# CST, CSOSN e origem

Os textos oficiais estão em `dados/cst-icms.csv`, `dados/csosn.csv` e
`dados/origem.csv` (MOC 7.0 Anexo I, versão 7.03). Use a coluna
`descricao_oficial` na resposta e a coluna `em_portugues_simples` para
explicar.

## Qual dos dois a empresa usa

- **CSOSN** (3 dígitos): empresa do Simples Nacional (CRT 1). O MEI também
  informa CSOSN; o código de regime do MEI na NF-e veio por Nota Técnica
  posterior ao MOC 7.03, então confirme no emissor do cliente.
- **CST do ICMS** (2 dígitos): Lucro Presumido, Lucro Real e Simples com
  excesso de sublimite (CRT 2 ou 3).
- Informar CST no Simples ou CSOSN fora do Simples gera rejeição 590 ou 591
  onde a UF aplica a regra.

## Origem

O item leva também a origem (1 dígito, de 0 a 8) antes do CST. "060" quer
dizer origem 0 (nacional) e CST 60. Na dúvida sobre importação ou conteúdo
importado (origens 1 a 8), escale.

## Pares que mais aparecem

| Situação | CSOSN (Simples) | CST (regime normal) |
|---|---|---|
| Venda tributada normal | 102 (ou 101 com crédito ao comprador) | 00 |
| Mercadoria com ICMS-ST já pago antes (substituído) | 500 | 60 |
| Empresa que retém o ICMS-ST (substituta) | 201 ou 202 | 10 |
| Exportação | 300 | 41 |
| Isenta | 103 (faixa de receita) ou 400, conforme o caso | 40 |

Os pares acima ajudam a explicar. Para cada cliente, vale o que o escritório
aprovou no cardápio. CSOSN 101 exige informar o percentual de crédito e só o
escritório define.

## Fora desta versão

CST 02, 15, 53 e 61 (combustível monofásico) não estão no MOC 7.03 usado
aqui. CST e cClassTrib do IBS/CBS também não: ver `reforma.md`.
