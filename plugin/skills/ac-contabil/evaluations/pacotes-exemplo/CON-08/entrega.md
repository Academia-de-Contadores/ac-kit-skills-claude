---
pop: CON-08
pop_conferido_por: pendente
skill: ac-contabil
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-12-10T15:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/lancamentos.csv"
    sha256: "f389153f99972d9352b188c200fbe5d44fcc07a7f32caa9753a9b0dbf3d5dc85"
    documento: "lançamentos do mês, uma linha por fato; guias do Simples, INSS, pró-labore e IRRF com valor, vencimento e data de pagamento"
  - arquivo: "entradas/plano-contas.csv"
    sha256: "5b05d272769200ebafddbc55b702071abc96aa41891d1732eadbf44aa27c27f9"
    documento: "plano de contas do cliente com os códigos das contas"
produzidos: [pro-labore.json, pro-labore-exemplo-pop.json, conferencia-lancamentos.md, relatorio-importacao.json, lancamentos-4707.csv]
fontes:
  - id: "contabil:ctb-004"
    vigencia: "Publicada no DOU em dez/2021; vigência: exercícios iniciados a partir de 01/01/2023 (adoção antecipada 2022) -"
    verificado_em: "2026-11-30"
  - id: "contabil:ctb-006"
    vigencia: "ITG 2000 (R1) (texto consolidado; item 10b alterado pela R1); 2 de 6 páginas lidas"
    verificado_em: "2026-11-30"
  - id: "contabil:ctb-022"
    vigencia: "codigo 4707"
    verificado_em: "2026-11-30"
  - id: "dp:dp-034"
    vigencia: "tabela mensal do IRRF de 2026 e redução da Lei 15.270 (pró-labore até R$ 5.000,00 sem IRRF)"
    verificado_em: "2026-12-10"
reverificar_em: "2027-05-31"
ressalvas:
  - "POP CON-08 ainda não conferido pela Day"
bloqueios: []
---
# CON-08 Lançamentos contábeis: débito e crédito · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (1 ressalva(s))

> Pacote de exemplo com cliente fictício: nenhum dado aqui é de cliente real.

## Entradas

- entradas/lancamentos.csv (lançamentos do mês, uma linha por fato; guias do Simples, INSS, pró-labore e IRRF com valor, vencimento e data de pagamento; sha256 f389153f9997)
- entradas/plano-contas.csv (plano de contas do cliente com os códigos das contas; sha256 5b05d2727692)

## O que foi produzido

- pro-labore.json
- pro-labore-exemplo-pop.json
- conferencia-lancamentos.md
- relatorio-importacao.json
- lancamentos-4707.csv

## Conferências

| Conferência | Resultado |
|---|---|
| Pró-labore líquido de 10/2026 | 6.070,73 pelo script (bruto 8.000,00 - INSS 880,00 - IRRF 1.049,27; IRRF da folha, conferido com a tabela de 2026) |
| Exemplo do POP | 1.174,80, OK pelo script |
| Conferência dos lançamentos | OK, 8 linhas, 6 lotes |
| Arquivo gerado | gerar_importacao.py, total 22.860,00 |

## Fontes

- contabil:ctb-004 (NBC TG 1001 - Contabilidade para Pequenas Empresas), vigência: Publicada no DOU em dez/2021; vigência: exercícios iniciados a partir de 01/01/2023 (adoção antecipada 2022) -, verificada em 2026-11-30
- contabil:ctb-006 (ITG 2000 (R1) - Escrituração Contábil), vigência: ITG 2000 (R1) (texto consolidado; item 10b alterado pela R1); 2 de 6 páginas lidas, verificada em 2026-11-30
- contabil:ctb-022 (Domínio Central de Soluções 4707 - importar lançamentos de planilha Excel/CSV), vigência: codigo 4707, verificada em 2026-11-30
- dp:dp-034 (Receita Federal, tributação de 2026: tabela mensal do IRRF e redução da Lei 15.270), verificada em 2026-12-10

## Pendências e lacunas

- a contadora importa a planilha no Domínio e tira o balancete

## Para a contadora decidir

1. POP CON-08 ainda não conferido pela Day
2. Aprovar o arquivo (gerar_importacao.py aprovar) e importar no Domínio

## Estado final

COM RESSALVA. Arquivo pronto e conferido; importação no Domínio com a contadora.
