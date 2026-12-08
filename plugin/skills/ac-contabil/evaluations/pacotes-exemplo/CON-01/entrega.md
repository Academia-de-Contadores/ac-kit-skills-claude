---
pop: CON-01
pop_conferido_por: pendente
skill: ac-contabil
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/carta-dados.md"
    sha256: "11b70e09fbc850e1f0a8a4b8d9e82f13794bdfd57f1c9ebebcedef49bc12839c"
    documento: "período-base: exercício encerrado em data ou competência; lista de fatos relevantes do período a confirmar com o cliente: processos, autuações, parcelamentos, contingências, mudanças societárias; como será a assinatura: plataforma eletrônica ou certificado digital"
  - arquivo: "entradas/alteracao-contratual.md"
    sha256: "a27eed2a65907bf2bc4db8c77cf66fbd29b495ad6561a29b80539d6b46055805"
    documento: "razão social, CNPJ, nome, CPF e cargo do administrador"
produzidos: [carta-preenchida.md, fatos-relevantes.md, mensagem-envio.md]
fontes:
  - id: "contabil:ctb-005"
    vigencia: "'Norma Brasileira de Contabilidade, ITG 1000, de 15 de dezembro de 2022' (Ata CFC nº 1.093); aplicar junto com"
    verificado_em: "2026-11-30"
  - id: "contabil:ctb-024"
    vigencia: "Art. 11 revogado pela Res CFC 1.703/2023 | Aprovada 19/03/2020; DOU 26/03/2020; vigência 01/07/2020"
    verificado_em: "2026-11-30"
reverificar_em: "2027-05-31"
ressalvas:
  - "POP CON-01 ainda não conferido pela Day"
bloqueios: []
---
# CON-01 Carta de responsabilidade da administração · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (1 ressalva(s))

> Pacote de exemplo com cliente fictício: nenhum dado aqui é de cliente real.

## Entradas

- entradas/carta-dados.md (período-base: exercício encerrado em data ou competência; lista de fatos relevantes do período a confirmar com o cliente: processos, autuações, parcelamentos, contingências, mudanças societárias; como será a assinatura: plataforma eletrônica ou certificado digital; sha256 11b70e09fbc8)
- entradas/alteracao-contratual.md (razão social, CNPJ, nome, CPF e cargo do administrador; sha256 a27eed2a6590)

## O que foi produzido

- carta-preenchida.md
- fatos-relevantes.md
- mensagem-envio.md

## Conferências

| Conferência | Resultado |
|---|---|
| Representante consta como administradora | sim, última alteração contratual |
| Texto das cláusulas mudado | não |
| Fatos relevantes informados | nenhum |
| Carta enviada | não, aguarda o ok |

## Fontes

- contabil:ctb-005 (ITG 1000 (nova, de 15/12/2022) - Normas aplicáveis e modelos de plano de contas e demonstrações contábeis para microenti), vigência: 'Norma Brasileira de Contabilidade, ITG 1000, de 15 de dezembro de 2022' (Ata CFC nº 1.093); aplicar junto com, verificada em 2026-11-30
- contabil:ctb-024 (Resolução CFC 1.590/2020 - contrato de prestação de serviços contábeis obrigatório), vigência: Art. 11 revogado pela Res CFC 1.703/2023 | Aprovada 19/03/2020; DOU 26/03/2020; vigência 01/07/2020, verificada em 2026-11-30

## Pendências e lacunas

- nenhuma

## Para a contadora decidir

1. POP CON-01 ainda não conferido pela Day
2. Revisar a carta preenchida e autorizar o envio para assinatura

## Estado final

COM RESSALVA. Ato externo: o envio da carta só com o ok da contadora.
