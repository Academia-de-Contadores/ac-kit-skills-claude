---
pop: SOC-19
pop_conferido_por: pendente
skill: ac-societario
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/dados-configuracao.json"
    sha256: "ca2a626a375a03d1eaf2fc2ce9d6a7d55f502cd025ef6cfa4669a3efa1826898"
    documento: "e-mail de cadastro do cliente; datas de vencimento recorrentes: certificado digital, bombeiros, vigilância sanitária, alvará"
produzidos: [ficha-configuracao.md, conferencia-cadastro.md, mensagem-boas-vindas.md]
fontes:
  - id: "softwares:ACE-11"
    vigencia: ""
    verificado_em: "2026-11-30"
  - id: "softwares:ACE-05"
    vigencia: ""
    verificado_em: "2026-11-30"
reverificar_em: "2027-05-31"
ressalvas:
  - "telas do Acessórias sem documentação pública: a receita vem do POP e precisa ser conferida na primeira execução assistida"
  - "POP SOC-19 ainda não conferido pela Day"
bloqueios: []
---
# SOC-19 Cadastro do cliente no Acessórias · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (2 ressalva(s))

> Pacote de exemplo com cliente fictício: nenhum dado aqui é de cliente real.

## Entradas

- entradas/dados-configuracao.json (e-mail de cadastro do cliente; datas de vencimento recorrentes: certificado digital, bombeiros, vigilância sanitária, alvará; sha256 ca2a626a375a)

## O que foi produzido

- ficha-configuracao.md
- conferencia-cadastro.md
- mensagem-boas-vindas.md

## Conferências

| Conferência | Resultado |
|---|---|
| Vencimento do certificado com comprovante | sim: 14/03/2027, lido no certificado |
| Tarefas agendadas x ficha | 1 de 1 |
| E-mail do cadastro x ficha | igual |
| Senha em mensagem, ficha ou pacote | nenhuma |

## Fontes

- softwares:ACE-11 (Acessórias: aplicativo personalizado e Área VIP), vigência: , verificada em 2026-11-30
- softwares:ACE-05 (Acessórias: gestão de processos), vigência: , verificada em 2026-11-30

## Pendências e lacunas

- confirmar que o cliente acessou a Área VIP

## Para a contadora decidir

1. telas do Acessórias sem documentação pública: a receita vem do POP e precisa ser conferida na primeira execução assistida
2. POP SOC-19 ainda não conferido pela Day
3. Aprovar a mensagem de boas-vindas e passar a senha inicial por outro canal (a IA não envia nem escreve senha)

## Estado final

COM RESSALVA. Ato externo: a liberação do aplicativo e a mensagem ao cliente só com o ok da contadora.
