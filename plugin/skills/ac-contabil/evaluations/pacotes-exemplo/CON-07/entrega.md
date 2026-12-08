---
pop: CON-07
pop_conferido_por: pendente
skill: ac-contabil
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/baixas.csv"
    sha256: "7eb297362d96e52097c33f5518d4fbef32c8c5cf271a7ea328392927393c757a"
    documento: "comprovantes de pagamento do DAS e do DARF do e-CAC, com valor e data de cada mês"
  - arquivo: "entradas/balancete-e-folha.md"
    sha256: "4867823484f0a06a9be5542f32ad74aa4df2aeef73a067aaef374552cd9993ff"
    documento: "balancete atual; relatório da folha e do pró-labore"
  - arquivo: "entradas/honorarios.csv"
    sha256: "cefe4dcd2d93d3aec78c4827c4ef56f13eddacb8eb3bd2e1d4f5761ab9aaf335"
    documento: "lançamentos de honorários do período (a pagar e pagamento); período a trabalhar (competências); valor do honorário do cliente"
  - arquivo: "entradas/plano-contas.csv"
    sha256: "6dde277335d686eb5a752fae55e150ebac736092cfa0f078a9fafe6f7c837b94"
    documento: "plano de contas do cliente com as contas de honorários e caixa"
produzidos: [quadro-baixas.md, conferencia-lancamentos.md, relatorio-importacao.json, lancamentos-4707.csv]
fontes:
  - id: "contabil:ctb-022"
    vigencia: "codigo 4707"
    verificado_em: "2026-11-30"
  - id: "contabil:ctb-006"
    vigencia: "ITG 2000 (R1) (texto consolidado; item 10b alterado pela R1); 2 de 6 páginas lidas"
    verificado_em: "2026-11-30"
  - id: "contabil:ctb-004"
    vigencia: "Publicada no DOU em dez/2021; vigência: exercícios iniciados a partir de 01/01/2023 (adoção antecipada 2022) -"
    verificado_em: "2026-11-30"
reverificar_em: "2027-05-31"
ressalvas:
  - "POP CON-07 ainda não conferido pela Day"
bloqueios: []
---
# CON-07 Lançamento contábil detalhado no Domínio · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (1 ressalva(s))

> Pacote de exemplo com cliente fictício: nenhum dado aqui é de cliente real.

## Entradas

- entradas/baixas.csv (comprovantes de pagamento do DAS e do DARF do e-CAC, com valor e data de cada mês; sha256 7eb297362d96)
- entradas/balancete-e-folha.md (balancete atual; relatório da folha e do pró-labore; sha256 4867823484f0)
- entradas/honorarios.csv (lançamentos de honorários do período (a pagar e pagamento); período a trabalhar (competências); valor do honorário do cliente; sha256 cefe4dcd2d93)
- entradas/plano-contas.csv (plano de contas do cliente com as contas de honorários e caixa; sha256 6dde277335d6)

## O que foi produzido

- quadro-baixas.md
- conferencia-lancamentos.md
- relatorio-importacao.json
- lancamentos-4707.csv

## Conferências

| Conferência | Resultado |
|---|---|
| Conferência dos lançamentos | OK, montar_lancamentos.py |
| Arquivo gerado | gerar_importacao.py, 4 linhas, total 4.800,00 |
| Baixas pela planilha | não (telas do Domínio) |
| Valor pago com juros | DAS de 10/2026, do comprovante |

## Fontes

- contabil:ctb-022 (Domínio Central de Soluções 4707 - importar lançamentos de planilha Excel/CSV), vigência: codigo 4707, verificada em 2026-11-30
- contabil:ctb-006 (ITG 2000 (R1) - Escrituração Contábil), vigência: ITG 2000 (R1) (texto consolidado; item 10b alterado pela R1); 2 de 6 páginas lidas, verificada em 2026-11-30
- contabil:ctb-004 (NBC TG 1001 - Contabilidade para Pequenas Empresas), vigência: Publicada no DOU em dez/2021; vigência: exercícios iniciados a partir de 01/01/2023 (adoção antecipada 2022) -, verificada em 2026-11-30

## Pendências e lacunas

- a contadora dá as baixas e importa a planilha; depois, balancete final para conferir

## Para a contadora decidir

1. POP CON-07 ainda não conferido pela Day
2. Aprovar o arquivo de honorários (gerar_importacao.py aprovar) e importar no Domínio

## Estado final

COM RESSALVA. Arquivo pronto e conferido; importação e baixas no Domínio com a contadora.
