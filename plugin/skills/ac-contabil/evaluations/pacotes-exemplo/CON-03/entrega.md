---
pop: CON-03
pop_conferido_por: pendente
skill: ac-contabil
cliente: "Comércio Fictício de Utilidades Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/ecd-dados.md"
    sha256: "7f793e4449539db287f61a99e378b19a41ab653b529a78915cc2168cf52a5ef6"
    documento: "período da ECD; regime do ano todo ou parte dele, para o indicador de início de período; dados dos signatários: CPF ou CNPJ, nome e qualificação de contador e da empresa"
  - arquivo: "entradas/balancete-2025.md"
    sha256: "e2786550d12c674fb4f01f72ab7e6f8f51d20113b83d5ecc310c21bd77656a3e"
    documento: "balancete do ano trabalhado fechado e zeramento feito (CON-02)"
  - arquivo: "entradas/recibo-ecd-2024.md"
    sha256: "c3a62ba4f17bf72a5bcea53ea6f3138ea243b774958291715030bfef9c14c9e6"
    documento: "recibo da última ECD transmitida, com o número do livro"
produzidos: [checklist-ecd.md]
fontes:
  - id: "contabil:ctb-049"
    vigencia: "texto vigente em 30/11/2026, com a redação da IN RFB 2.142/2023"
    verificado_em: "2026-11-30"
  - id: "contabil:ctb-048"
    vigencia: "7 perguntas | Publicada 31/10/2025; atualizada 09/09/2026"
    verificado_em: "2026-11-30"
  - id: "contabil:ctb-012"
    vigencia: "Leiaute 9 (a partir do AC 2020); manual jan/2026; ADE Cofis 01/2026 | Atualizado jan/2026 (ADE Cofis 1/2026); "
    verificado_em: "2026-11-30"
  - id: "contabil:ctb-028"
    vigencia: "Central de Soluções, código 357, acessada 30/11/2026"
    verificado_em: "2026-11-30"
  - id: "contabil:ctb-029"
    vigencia: "Central de Soluções, código 6973, acessada 30/11/2026 (conteúdo dos itens não detalhado na leitura)"
    verificado_em: "2026-11-30"
reverificar_em: "2027-05-31"
ressalvas:
  - "ECD de 2025 fora do prazo do art. 5º: entrega em atraso sujeita às multas do art. 11 da IN RFB 2.003/2021 (contabil:ctb-049); o valor não foi calculado aqui (sem script) e a decisão é da contadora"
  - "POP CON-03 ainda não conferido pela Day"
bloqueios: []
---
# CON-03 SPED Contábil (ECD) do ano-calendário 2025, em atraso · Comércio Fictício de Utilidades Ltda · 11/2026
Estado: COM RESSALVA (2 ressalva(s))

> Pacote de exemplo com cliente fictício: nenhum dado aqui é de cliente real.

## Entradas

- entradas/ecd-dados.md (período da ECD; regime do ano todo ou parte dele, para o indicador de início de período; dados dos signatários: CPF ou CNPJ, nome e qualificação de contador e da empresa; sha256 7f793e444953)
- entradas/balancete-2025.md (balancete do ano trabalhado fechado e zeramento feito (CON-02); sha256 e2786550d12c)
- entradas/recibo-ecd-2024.md (recibo da última ECD transmitida, com o número do livro; sha256 c3a62ba4f17b)

## O que foi produzido

- checklist-ecd.md

## Conferências

| Conferência | Resultado |
|---|---|
| Signatários completos | sim |
| Número do livro | 13, o seguinte ao 12 |
| Balancete do ano fechado | sim, 10/11/2026 |
| Sistema da Receita operado pela IA | não |

## Fontes

- contabil:ctb-049 (IN RFB nº 2.003/2021 (ECD)), vigência: texto vigente em 30/11/2026, com a redação da IN RFB 2.142/2023, verificada em 2026-11-30
- contabil:ctb-048 (Perguntas Frequentes da ECD (portal SPED)), vigência: 7 perguntas | Publicada 31/10/2025; atualizada 09/09/2026, verificada em 2026-11-30
- contabil:ctb-012 (Manual de Orientação do Leiaute 9 da ECD (jan/2026)), vigência: Leiaute 9 (a partir do AC 2020); manual jan/2026; ADE Cofis 01/2026 | Atualizado jan/2026 (ADE Cofis 1/2026); , verificada em 2026-11-30
- contabil:ctb-028 (Domínio - Como configurar e gerar SPED ECD), vigência: Central de Soluções, código 357, acessada 30/11/2026, verificada em 2026-11-30
- contabil:ctb-029 (Domínio - Checklist SPED ECD), vigência: Central de Soluções, código 6973, acessada 30/11/2026 (conteúdo dos itens não detalhado na leitura), verificada em 2026-11-30

## Pendências e lacunas

- validar, assinar e transmitir no validador da ECD (contadora)

## Para a contadora decidir

1. ECD de 2025 fora do prazo do art. 5º: entrega em atraso sujeita às multas do art. 11 da IN RFB 2.003/2021 (contabil:ctb-049); o valor não foi calculado aqui (sem script) e a decisão é da contadora
2. POP CON-03 ainda não conferido pela Day
3. Decidir a entrega em atraso e transmitir a ECD 2025

## Estado final

COM RESSALVA. Roteiro pronto; validação, assinatura e transmissão com a contadora, depois da decisão sobre o atraso.
