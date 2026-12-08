---
arquivo: {formato: csv, separador: ";", extensao: csv, encoding: utf-8}
importacao: "não há importação no Domínio para contribuinte (LACUNA DE FONTE); a contadora digita em Arquivo, Contribuintes"
---

# Leiaute DP-33: cadastro de contribuinte (sócio com pró-labore)

**LACUNA DE FONTE:** o Domínio não tem leiaute público de importação de cadastro de empregados nem de eventos da folha (guia do Domínio na base, seção de importação e lacunas; só as rubricas entram por API, `softwares:DOM-18`). O gerador não monta arquivo: esta tabela é a ficha de digitação tela a tela que a IA prepara e confere, e a contadora digita no Domínio.

Executora: `ac-dominio-operador`. A rubrica do POP (9380) e a do artigo do Domínio (100, `dp:dp-066`) são diferentes: a contadora confirma qual o escritório usa.

## Ficha de digitação (ordem das telas do POP)

| Ordem | Campo | Tipo | Tamanho | Obrigatório | Formato | De onde vem |
|---|---|---|---|---|---|---|
| 1 | Cargo | texto |  | sim | 252105, Sócio Administrador (padrão do POP) | contadora |
| 2 | Categoria SEFIP | numero |  | sim | 11 (padrão do POP) | contadora |
| 3 | Tipo | texto |  | sim | Empregador | contadora |
| 4 | Categoria eSocial | numero |  | sim | 723 (Tabela 01) | contadora |
| 5 | Rubrica do pró-labore | numero |  | sim | 9380 no POP; o artigo do Domínio cita 100: conferir | contadora |
| 6 | Identidade: número, órgão, UF, emissão | texto |  | sim | como no Meu INSS ou RG | entrada.PDF do cadastro no Meu INSS |
| 7 | Endereço: CEP e Buscar endereço; número | texto |  | sim | CEP de 8 dígitos | entrada.PDF do cadastro no Meu INSS |
| 8 | Nascimento, nacionalidade, município, pai e mãe | texto |  | sim | como no Meu INSS | entrada.PDF do cadastro no Meu INSS |
| 9 | Sexo, estado civil, grau de instrução | texto |  | sim | lista do Domínio | entrada.PDF do cadastro no Meu INSS |
| 10 | Dependentes: nome, nascimento, local, tipo; IRRF e Determinar fim | texto |  | não | sem CPF e nascimento não cadastra | entrada.dados dos dependentes |
| 11 | Qualificar | texto |  | sim | mensagem 'Os dados estão corretos.' | contadora |
| 12 | Gravar | texto |  | sim | com o ok da contadora | gate |

## Exemplo fictício (preenchido)

```
nome;cpf;categoria_esocial;cargo;pro_labore
Sócia Fictícia A;111.222.333-00;723;252105;4500,00
```

## Como lançar (a contadora)

1. Arquivo, Contribuintes, e digita cada linha na ordem.
2. Dependentes, Novo (se houver).
3. Qualificar e Gravar.

## Pare se

- qualificação cadastral com erro
- dependente sem CPF
- dados do Meu INSS diferentes do RG
- rubrica do pró-labore diferente da usada pelo escritório
