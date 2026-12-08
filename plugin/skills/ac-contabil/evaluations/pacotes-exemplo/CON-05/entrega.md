---
pop: CON-05
pop_conferido_por: pendente
skill: ac-contabil
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/extratos.md"
    sha256: "69e36a102dfcc21e44b901d774c9a95dc45941003a5ea39882bf2ccb86b915d1"
    documento: "extratos bancários do mês"
  - arquivo: "entradas/listagens-folha.md"
    sha256: "0128fb3616162ca4b51eacc2e768d9a8e45a0019544979508b6644ea90aed7db"
    documento: "listagem da folha e do pró-labore da competência; guias de INSS e FGTS e comprovantes; balancete do mês anterior"
  - arquivo: "entradas/notas-saida.md"
    sha256: "a104e94ef35d532c0d89748ccf8baedcb2dfd120b9af8253e53c5a3a480ee2b8"
    documento: "XML ou relatório das notas de entrada e saída"
produzidos: [checklist-executado.md, pedido-extratos.md]
fontes:
  - id: "contabil:ctb-004"
    vigencia: "Publicada no DOU em dez/2021; vigência: exercícios iniciados a partir de 01/01/2023 (adoção antecipada 2022) -"
    verificado_em: "2026-11-30"
  - id: "contabil:ctb-006"
    vigencia: "ITG 2000 (R1) (texto consolidado; item 10b alterado pela R1); 2 de 6 páginas lidas"
    verificado_em: "2026-11-30"
reverificar_em: "2027-05-31"
ressalvas:
  - "POP CON-05 ainda não conferido pela Day"
bloqueios: []
---
# CON-05 Processos da contabilidade · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (1 ressalva(s))

> Pacote de exemplo com cliente fictício: nenhum dado aqui é de cliente real.

## Entradas

- entradas/extratos.md (extratos bancários do mês; sha256 69e36a102dfc)
- entradas/listagens-folha.md (listagem da folha e do pró-labore da competência; guias de INSS e FGTS e comprovantes; balancete do mês anterior; sha256 0128fb361616)
- entradas/notas-saida.md (XML ou relatório das notas de entrada e saída; sha256 a104e94ef35d)

## O que foi produzido

- checklist-executado.md
- pedido-extratos.md

## Conferências

| Conferência | Resultado |
|---|---|
| Roteiro | empresa menor |
| Extratos recebidos | sim |
| Despesas sem documento | 2, pedido pronto |
| Pedido enviado | não, aguarda o ok |

## Fontes

- contabil:ctb-004 (NBC TG 1001 - Contabilidade para Pequenas Empresas), vigência: Publicada no DOU em dez/2021; vigência: exercícios iniciados a partir de 01/01/2023 (adoção antecipada 2022) -, verificada em 2026-11-30
- contabil:ctb-006 (ITG 2000 (R1) - Escrituração Contábil), vigência: ITG 2000 (R1) (texto consolidado; item 10b alterado pela R1); 2 de 6 páginas lidas, verificada em 2026-11-30

## Pendências e lacunas

- comprovantes de duas despesas do extrato

## Para a contadora decidir

1. POP CON-05 ainda não conferido pela Day
2. Autorizar o pedido dos comprovantes ao cliente

## Estado final

COM RESSALVA. Ato externo: o pedido ao cliente só com o ok da contadora; balancete depois dos comprovantes.
