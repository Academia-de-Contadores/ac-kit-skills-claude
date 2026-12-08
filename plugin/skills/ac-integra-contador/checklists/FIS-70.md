# FIS-70 · Checklist da guia de parcelamento do MEI

> Meio do POP FIS-70 (nível A). Enquanto não houver contrato do Integra Contador
> (Serpro), quem faz o ato no sistema da Receita é a contadora, com o login dela
> (ou o cliente, com o dele). A IA prepara, confere antes e depois e monta o
> pacote. Ela não abre o e-CAC nem o Portal do Simples Nacional, não clica, não digita e não lê tela logada:
> sistemas da Receita Federal ficam sem automação (IN RFB 2.320/2026, art. 13,
> `comum:RFB-28`; Termo de Uso da RFB, item 7.2.2, `softwares:ECAC-06`).
> A IA nunca pede, lê, digita ou guarda senha, código de acesso ou certificado.

## O que pedir antes

| O que | De onde vem | Obrigatório |
|---|---|---|
| CNPJ do MEI e CPF do responsável | cadastro do cliente | sim |
| número do parcelamento ou confirmação de pedido ativo | pasta do cliente | sim |
| mês da parcela a emitir | rotina do mês | sim |
| comprovantes das parcelas anteriores | cliente | sim |

## Passos

1. **IA:** Conferir se a dívida parcelada é de antes de 13/10/2026: a LC 238/2026 prevê remissão a partir de 01/01/2027 com o DAS em dia por 6 meses (`comum:RFB-24`; a PGFN regulamenta). Antes da parcela de 2027, a contadora confere se a cobrança continua.
2. **IA:** Conferir no controle se a parcela de {competencia_br} já foi impressa ou paga.
3. **IA:** Preparar o nome do arquivo `PARC.MEI <MMAAAA> <cliente>.pdf` e a pasta Fiscal, Parcelamentos, ano, competência, MEI.
4. **IA:** Nunca pedir CPF e senha do gov.br do titular: ou o titular entra, ou a contadora usa o certificado dela com procuração.
5. **Contadora:** Entra no e-CAC com o certificado do escritório e troca o perfil para o CNPJ {cnpj} ({razao_social}) (ou o titular entra com o gov.br dele).
6. **Contadora:** Simples Nacional, Parcelamento (Simples e Simei), Parcelamento MEI, Emissão de Parcela.
7. **Contadora (ato externo, gate):** Confere parcela e valor e clica em Imprimir para emitir o DAS da parcela de {competencia_br}.
8. **IA, depois do ato:** Ler o PDF: CNPJ, número da parcela, valor e vencimento.
9. **IA, depois do ato:** Salvar com o nome padronizado e registrar no controle.

## Evidência que vai para o pacote

- DAS da parcela em PDF
- linha no controle de parcelamentos

## Pare se

- dívida que pode entrar na remissão de 2027 (a contadora decide)
- parcelamento rescindido ou sem pedido ativo
- pedido de senha do gov.br do titular
- captcha ou tela diferente (a contadora resolve)

## Quando houver contrato do Integra Contador

Serviço PARCMEI da API (`fiscal:FIS-KB-019`). Até lá, este checklist é o meio. A troca para a API só entra com o ok da
AC (contrato, certificado e procuração por serviço: `softwares:IC-02`).
