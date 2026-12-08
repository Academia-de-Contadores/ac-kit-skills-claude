---
arquivo: {formato: csv, separador: ";", extensao: csv, encoding: utf-8}
importacao: "não há importação no Domínio para cadastro de empregado (LACUNA DE FONTE); a contadora digita em Arquivo, Empregados, Novo"
---

# Leiaute DP-09: admissão de empregado no Domínio

**LACUNA DE FONTE:** o Domínio não tem leiaute público de importação de cadastro de empregados nem de eventos da folha (guia do Domínio na base, seção de importação e lacunas; só as rubricas entram por API, `softwares:DOM-18`). O gerador não monta arquivo: esta tabela é a ficha de digitação tela a tela que a IA prepara e confere, e a contadora digita no Domínio.

Executora: `ac-dominio-operador`. 

## Ficha de digitação (ordem das telas do POP)

| Ordem | Campo | Tipo | Tamanho | Obrigatório | Formato | De onde vem |
|---|---|---|---|---|---|---|
| 1 | Nome, CPF e PIS (Geral) | texto |  | sim | como no documento | entrada.ficha de cadastro DP-03 |
| 2 | Serviço, Cargo, Departamento, Centro de custos (F2; F7 cria) | texto |  | sim | cadastros do Domínio | entrada.dados do contrato |
| 3 | Sindicato (F2) | texto |  | sim | sindicato que atende o cliente | cliente.sindicato |
| 4 | Admissão (até 2 dias depois do ASO, regra do POP) | data |  | sim | dd/mm/aaaa | entrada.dados do contrato |
| 5 | Valor (salário; não abaixo do piso da CCT nem do mínimo) | valor |  | sim | virgula, 2 casas | entrada.dados do contrato |
| 6 | Contrato de experiência: dias e prorrogação | numero |  | sim | 45 e 45, salvo pedido do cliente | entrada.dados do contrato |
| 7 | CTPS número e série; UF | texto |  | sim | sem CTPS: dados do CPF | entrada.ficha de cadastro DP-03 |
| 8 | Jornada (F2; F7 cria) | texto |  | sim | sem 6x1 a partir de 16/12/2026 | entrada.dados do contrato |
| 9 | ASO: data, tipo Admissional, resultado Apto, vencimento (1 ano depois do ASO, regra do POP) | data |  | sim | dd/mm/aaaa | entrada.ASO admissional apto |
| 10 | Exame realizado: código 295 (clínico admissional), ordem Inicial, Normal | texto |  | sim | um por exame do ASO | entrada.ASO admissional apto |
| 11 | Identidade: número, UF, emissão | texto |  | sim | como no RG | entrada.ficha de cadastro DP-03 |
| 12 | Endereço: CEP, número, bairro, município (F2) | texto |  | sim | como no comprovante | entrada.ficha de cadastro DP-03 |
| 13 | Nascimento, nacionalidade, pai e mãe | texto |  | sim | como no RG | entrada.ficha de cadastro DP-03 |
| 14 | Dependentes: nome, nascimento, CPF, tipo; IRRF e Salário Família | texto |  | não | sem CPF não cadastra | entrada.dependentes |
| 15 | Vale-transporte: competência início, itinerário, diário, quantidade | numero |  | não | vales por dia | entrada.dados do contrato |
| 16 | Qualificar (Consulta Qualificação Cadastral) | texto |  | sim | dados corretos antes de gravar | contadora |
| 17 | Gravar e enviar o S-2200 | texto |  | sim | só com o ok da contadora | gate |

## Exemplo fictício (preenchido)

```
nome;cpf;admissao;cargo;salario;experiencia;jornada;data_aso
Funcionário Fictício Nove;555.666.777-00;16/11/2026;vendedor;2300,00;45+45;seg a sex 08:00-17:48;13/11/2026
```

## Como lançar (a contadora)

1. Arquivo, Empregados, Novo, e digita cada linha da tabela na ordem.
2. Qualificar, Gravar; o S-2200 sai pelo Domínio com o ok dela.
3. Relatórios, Cadastrais, Admissionais: salva o PDF do relatório admissional na pasta do cliente.

## Pare se

- admissão mais de 2 dias depois do ASO ou sem ASO apto
- CPF, nome ou PIS divergente ou qualificação com erro
- cargo, sindicato ou jornada que não existem no Domínio sem decisão da contadora
- admissão com data passada (prazo do S-2200)
- escala 6x1 em admissão a partir de 16/12/2026
