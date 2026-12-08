---
portal: "Empregador Web (seguro-desemprego, MTE)"
url: "https://sd.maisemprego.trabalho.gov.br/sdweb/empregadorweb/login.jsf"
modo: navegador
login: certificado
saidas: ["requerimento do seguro-desemprego em PDF"]
---

# Receita: requerimento do seguro-desemprego no Empregador Web (DP-41)

Base: POP DP-41 da Day. Endereço de entrada pelo `dp:dp-075` (o POP, de 2023, cita
https://sd.maisemprego.mte.gov.br/sdweb/empregadorweb/index.jsf e o Internet Explorer). O arquivo do requerimento sai do Domínio (Relatórios,
Requerimento Seguro Desemprego, Tipo de emissão Arquivo, Últimos Salários,
Importar, Gravar). O cadastro do gestor e a senha são da contadora e do
cliente: a IA não faz o cadastro, não recebe nem digita a senha.

Aviso "este site não é seguro" no navegador: a IA **não** continua; para e
chama a contadora.

## Passo a passo

| Passo | Tela / campo | O que preencher | De onde vem |
|---|---|---|---|
| 1 | Opções de Acesso, COM Certificado Digital | a contadora escolhe o certificado e entra com o usuário e a senha do gestor | contadora |
| 2 | Selecionar Empresa | o CNPJ do cliente | cliente.cnpj |
| 3 | Requerimento, Importar Arquivo | arquivo gerado no Domínio, na pasta do pacote | entrada.últimos salários |
| 4 | Importar (envio do requerimento) | com o ok da contadora | gate |
| 5 | Requerimento, Consultar Requerimentos | data de início e de fim = data da importação | contadora |
| 6 | Número do requerimento | localizar o requerimento gerado e abrir | contadora |
| 7 | Imprimir ou salvar em PDF | salvar na pasta do colaborador | contadora |

## Depois do ato

Salvar o requerimento em PDF, anexar no Portal do Cliente e mandar ao empregador com o ok da contadora.

## Pare se

- rescisão sem direito ao seguro
- sem login do gestor (a contadora faz o cadastro)
- últimos salários não importados no Domínio
- Empregador Web fora do ar, pedindo navegador antigo ou mostrando aviso de site não seguro
- CPF do funcionário em canal sem proteção

A IA nunca pede, lê, digita ou guarda senha, token ou certificado. Captcha,
login, dois fatores, certificado, erro ou tela diferente da descrita: pare e
chame a contadora.
