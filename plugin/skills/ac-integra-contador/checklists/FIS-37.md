# FIS-37 · Checklist do Simples sem movimento (PGDAS-D zerado)

> Meio do POP FIS-37 (nível A). Enquanto não houver contrato do Integra Contador
> (Serpro), quem faz o ato no sistema da Receita é a contadora, com o login dela
> (ou o cliente, com o dele). A IA prepara, confere antes e depois e monta o
> pacote. Ela não abre o e-CAC nem o PGDAS-D, não clica, não digita e não lê tela logada:
> sistemas da Receita Federal ficam sem automação (IN RFB 2.320/2026, art. 13,
> `comum:RFB-28`; Termo de Uso da RFB, item 7.2.2, `softwares:ECAC-06`).
> A IA nunca pede, lê, digita ou guarda senha, código de acesso ou certificado.

## O que pedir antes

| O que | De onde vem | Obrigatório |
|---|---|---|
| competência (MM/AAAA) | rotina do mês | sim |
| confirmação escrita do cliente de que não houve receita, nota nem movimento no mês | cliente (WhatsApp ou e-mail guardado) | sim |
| consulta ao ISS e ao Domínio mostrando que não há notas na competência | portal da prefeitura e Domínio | sim |

## Passos

1. **IA:** Conferir que a confirmação do cliente é da competência certa e está guardada.
2. **IA:** Conferir que o ISS e o Domínio não têm nota na competência; havendo nota, o caso vai para o FIS-36.
3. **IA:** Conferir se a empresa tem filial (a tela lembra que vale a soma de todos os estabelecimentos).
4. **IA:** Preparar o nome dos arquivos do recibo e da declaração.
5. **Contadora:** Entra no e-CAC com o certificado dela, troca o perfil para Procurador de pessoa jurídica (CNPJ {cnpj}, {razao_social}).
6. **Contadora (ato externo, gate):** Abre o PGDAS-D, faz a verificação Sou humano, informa o período {competencia_br} e receita zero, calcula e transmite.
7. **Contadora:** Pega o recibo e a declaração em Consultar Declarações.
8. **IA, depois do ato:** Ler o recibo: competência e receita zero.
9. **IA, depois do ato:** Salvar recibo e declaração na pasta do cliente.

## Evidência que vai para o pacote

- confirmação escrita do cliente
- recibo e declaração do PGDAS-D da competência

## Pare se

- sem a confirmação escrita do cliente
- nota ou receita na competência
- procuração do e-CAC vencida ou ausente (a procuração é sempre da contadora)
- captcha ou tela diferente (a contadora resolve)

## Quando houver contrato do Integra Contador

Serviço PGDASD da API (`fiscal:FIS-KB-019`). Até lá, este checklist é o meio. A troca para a API só entra com o ok da
AC (contrato, certificado e procuração por serviço: `softwares:IC-02`).
