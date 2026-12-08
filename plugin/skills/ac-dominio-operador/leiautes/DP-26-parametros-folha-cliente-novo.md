---
arquivo: {formato: csv, separador: ";", extensao: csv, encoding: utf-8}
importacao: "não há importação de parâmetros da folha nem de serviços no Domínio (LACUNA DE FONTE); a contadora digita em Controle, Parâmetros e Arquivo, Serviços"
---

# Leiaute DP-26: parâmetros da folha, serviço e contribuinte de cliente novo (Simples)

**LACUNA DE FONTE:** o Domínio não tem leiaute público de importação de cadastro de empregados nem de eventos da folha (guia do Domínio na base, seção de importação e lacunas; só as rubricas entram por API, `softwares:DOM-18`). O gerador não monta arquivo: esta tabela é a ficha de digitação tela a tela que a IA prepara e confere, e a contadora digita no Domínio.

Executora: `ac-dominio-operador`. O POP manda Pró-Lab./Aut. 11,00 no Simples; no Simples anexos I a III e V a parte da empresa está no DAS (LC 123, art. 13, VI) e os 11% são do sócio (Lei 8.212, art. 21): a contadora confere o que o Domínio espera neste campo. Rubrica do pró-labore: 9380 no POP e 100 no artigo do Domínio (`dp:dp-066`).

## Ficha de digitação (ordem das telas do POP)

| Ordem | Campo | Tipo | Tamanho | Obrigatório | Formato | De onde vem |
|---|---|---|---|---|---|---|
| 1 | eSocial: Gerar eSocial | texto |  | sim | Sim, Ambiente Oficial | contadora |
| 2 | eSocial: Empresa já enviada anteriormente | texto |  | sim | Não | contadora |
| 3 | eSocial: Certificado digital | texto |  | sim | Contador (padrão do DP-26) | contadora |
| 4 | eSocial: Contador (código e nome) | texto |  | sim | contador responsável no Domínio | contadora |
| 5 | eSocial: Tipo de centralização | texto |  | sim | Centralizadora | contadora |
| 6 | eSocial: Inscrição do transmissor | texto |  | sim | CNPJ do escritório | contadora |
| 7 | Faseamento | texto |  | sim | 3º grupo no Simples (padrão do POP); data automática | contadora |
| 8 | SST | texto |  | não | não preencher | contadora |
| 9 | e-Social Geral: Classificação tributária | texto |  | sim | Simples Nacional anexos I a III e V (anexo IV: parar) | entrada.cartão CNPJ e contadora |
| 10 | e-Social Geral: Optou pelo registro eletrônico de empregados | texto |  | sim | Sim | contadora |
| 11 | e-Social Geral: demais opções | texto |  | sim | Não | contadora |
| 12 | Contratações: Contratação de pessoa com deficiência | texto |  | sim | Dispensado de acordo com a lei | contadora |
| 13 | Cálculo e Unidade de Cálculo | texto |  | não | manter os campos em verde; Unidade: INICIAL, Conforme unidade das rubricas | contadora |
| 14 | Personaliza, Rescisão, Geral: opções marcadas | texto |  | sim | multa de estabilidade e indenização adicional na rescisão (opções ticadas no print do POP) | contadora |
| 15 | Personaliza, Contribuições ao Sindicato | texto |  | não | calcular a contribuição sindical sobre as médias (ticada no print) | contadora |
| 16 | Personaliza, Data de Pagamento, Folha mensal | texto |  | sim | Mês de pagamento e Forma de vencimento como no print do POP (o texto não traz o valor) | contadora |
| 17 | Personaliza, Aviso Prévio Lei 12.506/2011 | texto |  | não | manter o padrão do sistema | contadora |
| 18 | Personaliza, Covid-19 | texto |  | sim | marcar: não compensar valores previdenciários do afastamento por Covid-19 a partir de 07/2020 | contadora |
| 19 | Regime | texto |  | sim | conforme o porte do cartão CNPJ | entrada.cartão CNPJ |
| 20 | Adiantamento: calcular para | texto |  | sim | Para contribuintes | contadora |
| 21 | Adiantamento: base de cálculo | texto |  | sim | Salário contratual | contadora |
| 22 | Adiantamento: percentual | valor |  | sim | virgula, 2 casas | contadora (padrão do POP: 40,00) |
| 23 | Adiantamento, Proporcionalidade | texto |  | sim | opções do POP (férias, maternidade, outros afastamentos e admissão) | contadora |
| 24 | 13º Salário, Geral | texto |  | sim | opções do POP | contadora |
| 25 | 13º Adiantamento: percentual | valor |  | sim | virgula, 2 casas | contadora (padrão do POP: 50,00) |
| 26 | Férias, Geral | texto |  | sim | opções do POP; Opções e Rescisão sem mudança | contadora |
| 27 | Contabilidade: Gera lançamentos contábeis e Opções | texto |  | sim | como os campos em amarelo do print do POP | contadora |
| 28 | Gravar os parâmetros | texto |  | sim | com o ok da contadora | gate |
| 29 | Serviço INSS: Código FPAS | numero |  | sim | pesquisar pelo CNAE principal (Tabela 04) | entrada.cartão CNPJ |
| 30 | Serviço INSS: Código de terceiros | numero |  | sim | 0000 (Simples: sem terceiros) | contadora |
| 31 | Serviço INSS: Acid. Trabalho (%) | texto |  | sim | Conforme CNAE; alíquota Automática | contadora |
| 32 | Serviço INSS: Pró-Lab./Aut. (%) (o POP diz 11,00: a conferir) | valor |  | sim | virgula, 2 casas | contadora |
| 33 | Serviço INSS: Código SEFIP | numero |  | sim | 115 (padrão do POP) | contadora |
| 34 | Serviço INSS: Código GPS | numero |  | sim | 2003 (Simples, padrão do POP) | contadora |
| 35 | Gravar o serviço | texto |  | sim | com o ok da contadora | gate |
| 36 | Enviar o eSocial e conferir no Painel de Pendências (Validados: Empresa, Lotações, Estabelecimentos) | texto |  | sim | com o ok da contadora | gate |
| 37 | Contribuinte: CPF e PIS | texto |  | sim | como no documento do sócio | entrada.PIS e CPF do sócio |
| 38 | Contribuinte: Serviço (F2) | texto |  | sim | o serviço gravado acima | contadora |
| 39 | Contribuinte: Categoria SEFIP | numero |  | sim | 11 (padrão do POP) | contadora |
| 40 | Contribuinte: Tipo | texto |  | sim | Empregador | contadora |
| 41 | Contribuinte: Categoria eSocial | numero |  | sim | 723 (Tabela 01) | contadora |
| 42 | Contribuinte: Rubrica do pró-labore | numero |  | sim | 9380 no POP; o artigo do Domínio cita 100: conferir | contadora |
| 43 | Contribuinte: Cargo (F7) | texto |  | sim | Sócio administrador, CBO 252105, data no 1º dia do mês do pró-labore | contadora |
| 44 | Contribuinte: Departamento e Centro de Custo (F7) | texto |  | sim | Geral; Fatores de Risco II: todos Sim | contadora |
| 45 | Contribuinte: Início do contrato | data |  | sim | dd/mm/aaaa | entrada.cartão CNPJ (abertura) ou 1º dia do mês do pró-labore |
| 46 | Contribuinte: Pró-labore | valor |  | sim | virgula, 2 casas | entrada.confirmação do pró-labore |
| 47 | Contribuinte: endereço, nascimento e outros dados | texto |  | sim | como no documento do sócio | entrada.dados pessoais do sócio |
| 48 | Qualificar e Gravar; enviar e conferir Trabalhador sem vínculo, início | texto |  | sim | com o ok da contadora | gate |

## Exemplo fictício (preenchido)

```
ordem;campo;valor;origem
1;Gerar eSocial;Sim, Ambiente Oficial;POP
2;Empresa já enviada anteriormente;Não;POP
3;Certificado digital;Contador (padrão do DP-26);POP e cliente
4;Classificação tributária;Simples Nacional anexos I a III e V (anexo III);Econet e cartão CNPJ
5;Registro eletrônico de empregados;Sim;POP
6;Regime;ME;cartão CNPJ
7;Adiantamento;Salário contratual; 40,00;POP
8;13º Adiantamento;50,00;POP
9;Código FPAS;pela Tabela 04 conforme o CNAE (a contadora confirma);contadora pelo CNAE 7311-4/00
10;Código de terceiros;515 com convênio 0000 (texto do POP; a contadora confirma);POP
11;Pró-Lab./Aut. (%);11,00 (POP; a conferir);POP
12;Acid. Trabalho (%);Conforme CNAE; Automática;POP
13;Código SEFIP;115;POP
14;Código GPS;2003;POP
15;Contribuinte: categoria eSocial;723;Tabela 01
16;Contribuinte: rubrica;9380 (POP) ou 100 (artigo do Domínio): confirmar;contadora
17;Contribuinte: início do contrato;03/11/2026;cartão CNPJ
18;Contribuinte: pró-labore;2.000,00;cliente
```

## Como lançar (a contadora)

1. Controle, Parâmetros: a contadora digita aba por aba, na ordem da ficha, e grava com o ok dela.
2. Arquivo, Serviços, aba INSS: digita FPAS, terceiros, RAT, SEFIP e GPS e grava.
3. Envia o eSocial e confere no Painel de Pendências.
4. Arquivo, Contribuintes: digita o sócio, qualifica, grava e confere o evento no Painel.

## Pare se

- dado do cliente que não bate com o cartão CNPJ
- CNAE com FPAS duvidoso
- Domínio pedindo um campo que não está na ficha
- anexo IV do Simples (classificação tributária diferente: a contadora confere)
- rubrica do pró-labore diferente da usada pelo escritório (9380 x 100)
