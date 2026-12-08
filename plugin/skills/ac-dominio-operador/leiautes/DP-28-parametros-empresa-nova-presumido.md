---
arquivo: {formato: csv, separador: ";", extensao: csv, encoding: utf-8}
importacao: "não há importação de parâmetros da folha nem de serviços no Domínio (LACUNA DE FONTE); a contadora digita em Controle, Parâmetros e Arquivo, Serviços"
---

# Leiaute DP-28: parâmetros da folha de empresa nova do Lucro Presumido

**LACUNA DE FONTE:** o Domínio não tem leiaute público de importação de cadastro de empregados nem de eventos da folha (guia do Domínio na base, seção de importação e lacunas; só as rubricas entram por API, `softwares:DOM-18`). O gerador não monta arquivo: esta tabela é a ficha de digitação tela a tela que a IA prepara e confere, e a contadora digita no Domínio.

Executora: `ac-dominio-operador`. Os valores marcados como padrão do POP são da Day; o campo Empresa já enviada anteriormente está A VALIDAR no POP.

## Ficha de digitação (ordem das telas do POP)

| Ordem | Campo | Tipo | Tamanho | Obrigatório | Formato | De onde vem |
|---|---|---|---|---|---|---|
| 1 | eSocial: Gerar eSocial | texto |  | sim | Sim, Ambiente Oficial | contadora |
| 2 | eSocial: Empresa já enviada anteriormente (o print do POP mostra Sim: A VALIDAR) | texto |  | sim | Não na abertura | contadora |
| 3 | eSocial: Certificado digital | texto |  | sim | Empresa; Contador só se a empresa não tiver certificado | entrada.se a empresa tem certificado digital |
| 4 | Faseamento | texto |  | sim | grupo conforme o regime; em dúvida, consulta do CNPJ no site do Simples Nacional | contadora |
| 5 | SST | texto |  | não | não preencher | contadora |
| 6 | e-Social Geral: Classificação tributária | texto |  | sim | Pessoas jurídicas em geral | contadora |
| 7 | e-Social Geral: Optou pelo registro eletrônico de empregados | texto |  | sim | Sim | contadora |
| 8 | e-Social Geral: demais opções | texto |  | não | conforme a particularidade da empresa | entrada.particularidades do empregador no eSocial |
| 9 | Contratações: Contratação de pessoa com deficiência | texto |  | sim | Dispensado de acordo com a lei | contadora |
| 10 | Cálculo e Unidade de Cálculo | texto |  | não | manter o padrão do sistema | contadora |
| 11 | Personaliza, Rescisão, Geral: opções marcadas | texto |  | sim | multa de estabilidade do pedido de demissão em estabilidade por acidente; indenização adicional do temporário; base do FGTS do aviso indenizado separada a partir de 04/2023; não deduzir base negativa de FGTS a partir de 04/2023 | contadora |
| 12 | Personaliza, Data de Pagamento, Folha mensal (Empregados, Estagiários e Contribuintes) | texto |  | sim | No mesmo mês; Último dia útil | contadora |
| 13 | Personaliza, Aviso Prévio Lei 12.506/2011 | texto |  | não | manter o padrão do sistema | contadora |
| 14 | Personaliza, Covid-19 | texto |  | sim | marcar: não compensar valores previdenciários do afastamento por Covid-19 a partir de 07/2020 | contadora |
| 15 | Regime | texto |  | sim | conforme o porte do cartão CNPJ | entrada.cartão CNPJ |
| 16 | Adiantamento: calcular para | texto |  | não | manter o padrão do sistema | contadora |
| 17 | Adiantamento: base de cálculo | texto |  | sim | Salário contratual | contadora |
| 18 | Adiantamento: percentual | valor |  | sim | virgula, 2 casas | contadora (padrão do POP: 40,00) |
| 19 | Adiantamento, Proporcionalidade | texto |  | sim | opções do POP (férias, maternidade, outros afastamentos e admissão) | contadora |
| 20 | 13º Salário, Geral | texto |  | sim | opções do POP | contadora |
| 21 | 13º Adiantamento: percentual | valor |  | sim | virgula, 2 casas | contadora (padrão do POP: 50,00) |
| 22 | Férias, Geral | texto |  | sim | opções do POP; Opções e Rescisão sem mudança | contadora |
| 23 | Contabilidade: Gera lançamentos contábeis e Opções | texto |  | sim | Gera lançamentos contábeis; Considerar integralmente no mês início do gozo; Opções: Rescisão e Férias | contadora |
| 24 | Gravar os parâmetros | texto |  | sim | com o ok da contadora | gate |
| 25 | Serviço INSS: Código FPAS | numero |  | sim | pesquisar pelo CNAE principal (Tabela 04) | entrada.cartão CNPJ |
| 26 | Serviço INSS: Código de terceiros | numero |  | sim | 4 dígitos (Tabela 04 e Econet) | entrada.código de terceiros conforme a Econet |
| 27 | Serviço INSS: INSS Empresa (%) | valor |  | sim | virgula, 2 casas | contadora (padrão do POP: 20,00) |
| 28 | Serviço INSS: Acid. Trabalho (%) | texto |  | sim | Conforme CNAE; alíquota Automática | contadora |
| 29 | Serviço INSS: Pró-Lab./Aut. (%) | valor |  | sim | virgula, 2 casas | contadora (padrão do POP: 20,00) |
| 30 | Serviço INSS: Código SEFIP | numero |  | sim | 115 (padrão do POP) | contadora |
| 31 | Serviço INSS: Código GPS | numero |  | sim | 2100 (Empresa em Geral, padrão do POP) | contadora |
| 32 | Gravar o serviço | texto |  | sim | com o ok da contadora | gate |

## Exemplo fictício (preenchido)

```
ordem;campo;valor;origem
1;Gerar eSocial;Sim, Ambiente Oficial;POP
2;Empresa já enviada anteriormente;Não (A VALIDAR: o print do POP mostra Sim);POP
3;Certificado digital;Empresa (tem e-CNPJ);POP e cliente
4;Classificação tributária;Pessoas jurídicas em geral;POP
5;Registro eletrônico de empregados;Sim;POP
6;Regime;demais (não é ME nem EPP);cartão CNPJ
7;Adiantamento;Salário contratual; 40,00;POP
8;13º Adiantamento;50,00;POP
9;Código FPAS;pela Tabela 04 conforme o CNAE (a contadora confirma);contadora pelo CNAE 7112-0/00
10;Código de terceiros;a contadora preenche pela Econet (não preenchido no exemplo);Econet (contadora)
11;INSS Empresa (%);20,00;POP
12;Pró-Lab./Aut. (%);20,00;POP
13;Acid. Trabalho (%);Conforme CNAE; Automática;POP
14;Código SEFIP;115;POP
15;Código GPS;2100;POP
```

## Como lançar (a contadora)

1. Controle, Parâmetros: a contadora digita aba por aba, na ordem da ficha, e grava com o ok dela.
2. Arquivo, Serviços, aba INSS: digita FPAS, terceiros, RAT, SEFIP e GPS e grava.

## Pare se

- dado do cliente que não bate com o cartão CNPJ
- CNAE com FPAS duvidoso
- Domínio pedindo um campo que não está na ficha
