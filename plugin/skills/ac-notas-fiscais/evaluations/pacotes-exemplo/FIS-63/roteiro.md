# Roteiro de emissão: Tech Fictícia Ltda, 11/2026

Gerado por `scripts/montar_lote.py roteiro` a partir do lote de 2026-11-30T14:00:00-03:00. Notas: P1, P2, P3.

Emissor Nacional: https://www.nfse.gov.br/EmissorNacional, no computador da contadora, com o login dela. A IA segue este quadro no navegador depois do ok; no modo manual de reserva, a contadora segue o mesmo quadro.

Ambiente esperado: **produção restrita (homologação)**. Em outro ambiente, não emitir.

Captcha, login, certificado, erro de validação, aviso do portal ou tela diferente deste roteiro: pare e chame a contadora. Depois de emitir, o XML de cada nota vai para a conferência XML x lote.

## P1: emitir, Cliente Recorrente Fictício S.A.

Ok de Contadora Fictícia em 2026-11-30T14:20:00-03:00: "ok, pode emitir a 1, a 2 e a 3; a 4 e a 5 ficam para semana que vem".

| Passo | Tela / campo | Preencher com | De onde vem |
|---|---|---|---|
| 1 | Acesso Rápido → **Nova NFS-e** | primeiro ícone | receita |
| 2 | **Data de Competência** | uma data de 11/2026 (se o mês já virou, não deixe a data de hoje) | lote (competência) |
| 3 | **Emitente da NFS-e** | só conferir: Prestador, CNPJ 00.000.000/0001-00, optante ME/EPP | ficha |
| 4 | **Regime de Apuração dos Tributos no Simples Nacional** | 1ª opção (federais e municipal pelo Simples), como na receita do POP | receita |
| 5 | **Tomador do serviço** | CNPJ 00.000.000/0002-00, Cliente Recorrente Fictício S.A. | ficha (tomador) |
| 6 | **Intermediário do serviço** | Intermediário não informado | receita |
| 7 | **Local da prestação do serviço** | Brasil, Curitiba/PR (IBGE 4106902) | pedido |
| 8 | **Código de Tributação Nacional** | 01.07.01 | ficha |
| 9 | **NBS** (se o portal pedir) | 1.1501.30.00 | ficha |
| 10 | Exportação, imunidade ou não incidência do ISSQN? | Não (se for o caso, a nota não está neste roteiro) | POP (pare se) |
| 11 | **Descrição do Serviço** | Serviço de suporte técnico em TI, competência 11/2026 | ficha (descrição padrão) |
| 12 | **Valor do serviço prestado** | R$ 3.500,00 | pedido |
| 13 | Descontos | incondicionado R$ 0,00 | pedido |
| 14 | **Tributação municipal** → retenção do ISSQN pelo tomador | Não | ficha (tomador) |
| 15 | **Valor aproximado dos tributos** → **Alíquota no Simples Nacional** | 2,01% | ficha: apuração do Simples de 11/2026 (fictícia) |
| 16 | Resumo da nota | comparar com as linhas acima: valor, tomador, código, local, retenção e data. Diferente: **não emitir** e avisar | gate |
| 17 | **Emitir NFS-e** | só se o resumo bater | gate |
| 18 | Listagem → nota → **Download XML** e **Download DANFS-e** | salvar na pasta do pacote e conferir com o lote | evidência |

## P2: emitir, Varejo Fictício Ltda

Ok de Contadora Fictícia em 2026-11-30T14:20:00-03:00: "ok, pode emitir a 1, a 2 e a 3; a 4 e a 5 ficam para semana que vem".

| Passo | Tela / campo | Preencher com | De onde vem |
|---|---|---|---|
| 1 | Acesso Rápido → **Nova NFS-e** | primeiro ícone | receita |
| 2 | **Data de Competência** | uma data de 11/2026 (se o mês já virou, não deixe a data de hoje) | lote (competência) |
| 3 | **Emitente da NFS-e** | só conferir: Prestador, CNPJ 00.000.000/0001-00, optante ME/EPP | ficha |
| 4 | **Regime de Apuração dos Tributos no Simples Nacional** | 1ª opção (federais e municipal pelo Simples), como na receita do POP | receita |
| 5 | **Tomador do serviço** | CNPJ 00.000.000/0003-00, Varejo Fictício Ltda | ficha (tomador) |
| 6 | **Intermediário do serviço** | Intermediário não informado | receita |
| 7 | **Local da prestação do serviço** | Brasil, Curitiba/PR (IBGE 4106902) | pedido |
| 8 | **Código de Tributação Nacional** | 01.07.01 | ficha |
| 9 | **NBS** (se o portal pedir) | 1.1501.30.00 | ficha |
| 10 | Exportação, imunidade ou não incidência do ISSQN? | Não (se for o caso, a nota não está neste roteiro) | POP (pare se) |
| 11 | **Descrição do Serviço** | Serviço de suporte técnico em TI, competência 11/2026 | ficha (descrição padrão) |
| 12 | **Valor do serviço prestado** | R$ 1.200,00 | pedido |
| 13 | Descontos | incondicionado R$ 0,00 | pedido |
| 14 | **Tributação municipal** → retenção do ISSQN pelo tomador | Não | ficha (tomador) |
| 15 | **Valor aproximado dos tributos** → **Alíquota no Simples Nacional** | 2,01% | ficha: apuração do Simples de 11/2026 (fictícia) |
| 16 | Resumo da nota | comparar com as linhas acima: valor, tomador, código, local, retenção e data. Diferente: **não emitir** e avisar | gate |
| 17 | **Emitir NFS-e** | só se o resumo bater | gate |
| 18 | Listagem → nota → **Download XML** e **Download DANFS-e** | salvar na pasta do pacote e conferir com o lote | evidência |

## P3: emitir, Cliente Recorrente Fictício S.A.

Ok de Contadora Fictícia em 2026-11-30T14:20:00-03:00: "ok, pode emitir a 1, a 2 e a 3; a 4 e a 5 ficam para semana que vem".

| Passo | Tela / campo | Preencher com | De onde vem |
|---|---|---|---|
| 1 | Acesso Rápido → **Nova NFS-e** | primeiro ícone | receita |
| 2 | **Data de Competência** | uma data de 11/2026 (se o mês já virou, não deixe a data de hoje) | lote (competência) |
| 3 | **Emitente da NFS-e** | só conferir: Prestador, CNPJ 00.000.000/0001-00, optante ME/EPP | ficha |
| 4 | **Regime de Apuração dos Tributos no Simples Nacional** | 1ª opção (federais e municipal pelo Simples), como na receita do POP | receita |
| 5 | **Tomador do serviço** | CNPJ 00.000.000/0002-00, Cliente Recorrente Fictício S.A. | ficha (tomador) |
| 6 | **Intermediário do serviço** | Intermediário não informado | receita |
| 7 | **Local da prestação do serviço** | Brasil, Curitiba/PR (IBGE 4106902) | pedido |
| 8 | **Código de Tributação Nacional** | 01.07.01 | ficha |
| 9 | **NBS** (se o portal pedir) | 1.1501.30.00 | ficha |
| 10 | Exportação, imunidade ou não incidência do ISSQN? | Não (se for o caso, a nota não está neste roteiro) | POP (pare se) |
| 11 | **Descrição do Serviço** | Serviço de suporte técnico em TI, competência 11/2026 | ficha (descrição padrão) |
| 12 | **Valor do serviço prestado** | R$ 2.800,00 | pedido |
| 13 | Descontos | incondicionado R$ 0,00 | pedido |
| 14 | **Tributação municipal** → retenção do ISSQN pelo tomador | Não | ficha (tomador) |
| 15 | **Valor aproximado dos tributos** → **Alíquota no Simples Nacional** | 2,01% | ficha: apuração do Simples de 11/2026 (fictícia) |
| 16 | Resumo da nota | comparar com as linhas acima: valor, tomador, código, local, retenção e data. Diferente: **não emitir** e avisar | gate |
| 17 | **Emitir NFS-e** | só se o resumo bater | gate |
| 18 | Listagem → nota → **Download XML** e **Download DANFS-e** | salvar na pasta do pacote e conferir com o lote | evidência |
