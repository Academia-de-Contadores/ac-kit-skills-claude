---
pop: CON-04
pop_conferido_por: pendente
skill: ac-contabil
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/saldos.csv"
    sha256: "addf942524a7647c131db4a4fbeae6e698ae1923a3519f308264c19c745ab985"
    documento: "saldo final do extrato e saldo contábil de cada conta"
  - arquivo: "entradas/documentos-do-mes.md"
    sha256: "a5a6eb53a23d90251ca426ec02238559319712e596861145aaf636bf2b74497a"
    documento: "extratos de todas as contas do mês (OFX, PDF ou planilha), incluindo poupança e investimentos; XML ou relatório das notas de entrada e saída; guias pagas no mês; balancete do mês anterior"
produzidos: [saldos-conferidos.md, checklist-executado.md]
fontes:
  - id: "contabil:ctb-004"
    vigencia: "Publicada no DOU em dez/2021; vigência: exercícios iniciados a partir de 01/01/2023 (adoção antecipada 2022) -"
    verificado_em: "2026-11-30"
  - id: "contabil:ctb-006"
    vigencia: "ITG 2000 (R1) (texto consolidado; item 10b alterado pela R1); 2 de 6 páginas lidas"
    verificado_em: "2026-11-30"
  - id: "contabil:ctb-026"
    vigencia: "Multivigente; Anexo III extraído da página (tabela com colunas NCM, bens, vida útil, taxa) | Publicada 16/03/2"
    verificado_em: "2026-11-30"
reverificar_em: "2027-05-31"
ressalvas:
  - "POP CON-04 ainda não conferido pela Day"
bloqueios: []
---
# CON-04 Início do fechamento contábil · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (1 ressalva(s))

> Pacote de exemplo com cliente fictício: nenhum dado aqui é de cliente real.

## Entradas

- entradas/saldos.csv (saldo final do extrato e saldo contábil de cada conta; sha256 addf942524a7)
- entradas/documentos-do-mes.md (extratos de todas as contas do mês (OFX, PDF ou planilha), incluindo poupança e investimentos; XML ou relatório das notas de entrada e saída; guias pagas no mês; balancete do mês anterior; sha256 a5a6eb53a23d)

## O que foi produzido

- saldos-conferidos.md
- checklist-executado.md

## Conferências

| Conferência | Resultado |
|---|---|
| Diferenças vindas do script | sim, conferir_saldos.py |
| Contas OK | 2 |
| Contas com diferença explicada | 1 (aplicação) |
| Contas sem extrato | 0 |

## Fontes

- contabil:ctb-004 (NBC TG 1001 - Contabilidade para Pequenas Empresas), vigência: Publicada no DOU em dez/2021; vigência: exercícios iniciados a partir de 01/01/2023 (adoção antecipada 2022) -, verificada em 2026-11-30
- contabil:ctb-006 (ITG 2000 (R1) - Escrituração Contábil), vigência: ITG 2000 (R1) (texto consolidado; item 10b alterado pela R1); 2 de 6 páginas lidas, verificada em 2026-11-30
- contabil:ctb-026 (IN RFB 1.700/2017 com Anexo III (taxas anuais de depreciação) - texto oficial), vigência: Multivigente; Anexo III extraído da página (tabela com colunas NCM, bens, vida útil, taxa) | Publicada 16/03/2, verificada em 2026-11-30

## Pendências e lacunas

- nenhuma

## Para a contadora decidir

1. POP CON-04 ainda não conferido pela Day
2. Lançar o rendimento da aplicação de 11/2026 e marcar o fechamento como ok

## Estado final

COM RESSALVA. Nada foi enviado ao cliente; sem pendências com ele neste mês.
