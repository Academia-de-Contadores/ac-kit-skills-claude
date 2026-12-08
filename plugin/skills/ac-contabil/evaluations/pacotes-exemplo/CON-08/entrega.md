---
pop: CON-08
pop_conferido_por: pendente
skill: ac-contabil
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/lancamentos.csv"
    sha256: "1e273ecb87b81dc10dc319cca8824aa697026abb45d822439751803b721210ef"
    documento: "lançamentos do mês, uma linha por fato; guias do Simples, INSS, pró-labore e IRPF com valor, vencimento e data de pagamento"
  - arquivo: "entradas/plano-contas.csv"
    sha256: "6dde277335d686eb5a752fae55e150ebac736092cfa0f078a9fafe6f7c837b94"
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
reverificar_em: "2027-05-31"
ressalvas:
  - "POP CON-08 ainda não conferido pela Day"
bloqueios: []
---
# CON-08 Lançamentos contábeis: débito e crédito · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (1 ressalva(s))

> Pacote de exemplo com cliente fictício: nenhum dado aqui é de cliente real.

## Entradas

- entradas/lancamentos.csv (lançamentos do mês, uma linha por fato; guias do Simples, INSS, pró-labore e IRPF com valor, vencimento e data de pagamento; sha256 1e273ecb87b8)
- entradas/plano-contas.csv (plano de contas do cliente com os códigos das contas; sha256 6dde277335d6)

## O que foi produzido

- pro-labore.json
- pro-labore-exemplo-pop.json
- conferencia-lancamentos.md
- relatorio-importacao.json
- lancamentos-4707.csv

## Conferências

| Conferência | Resultado |
|---|---|
| Pró-labore líquido de 10/2026 | 3.892,55 pelo script (bruto 4.500,00 - INSS 495,00 - IRPF 112,45) |
| Exemplo do POP | 1.174,80, OK pelo script |
| Conferência dos lançamentos | OK, 8 linhas, 6 lotes |
| Arquivo gerado | gerar_importacao.py, total 15.860,00 |

## Fontes

- contabil:ctb-004 (NBC TG 1001 - Contabilidade para Pequenas Empresas), vigência: Publicada no DOU em dez/2021; vigência: exercícios iniciados a partir de 01/01/2023 (adoção antecipada 2022) -, verificada em 2026-11-30
- contabil:ctb-006 (ITG 2000 (R1) - Escrituração Contábil), vigência: ITG 2000 (R1) (texto consolidado; item 10b alterado pela R1); 2 de 6 páginas lidas, verificada em 2026-11-30
- contabil:ctb-022 (Domínio Central de Soluções 4707 - importar lançamentos de planilha Excel/CSV), vigência: codigo 4707, verificada em 2026-11-30

## Pendências e lacunas

- a contadora importa a planilha no Domínio e tira o balancete

## Para a contadora decidir

1. POP CON-08 ainda não conferido pela Day
2. Aprovar o arquivo (gerar_importacao.py aprovar) e importar no Domínio

## Estado final

COM RESSALVA. Arquivo pronto e conferido; importação no Domínio com a contadora.
