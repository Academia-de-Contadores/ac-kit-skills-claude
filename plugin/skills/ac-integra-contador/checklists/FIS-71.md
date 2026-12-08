# FIS-71 · Checklist da guia de parcelamento do Simples Nacional

> Meio do POP FIS-71 (nível A). Enquanto não houver contrato do Integra Contador
> (Serpro), quem faz o ato no sistema da Receita é a contadora, com o login dela
> (ou o cliente, com o dele). A IA prepara, confere antes e depois e monta o
> pacote. Ela não abre o e-CAC, não clica, não digita e não lê tela logada:
> sistemas da Receita Federal ficam sem automação (IN RFB 2.320/2026, art. 13,
> `comum:RFB-28`; Termo de Uso da RFB, item 7.2.2, `softwares:ECAC-06`).
> A IA nunca pede, lê, digita ou guarda senha, código de acesso ou certificado.

## O que pedir antes

| O que | De onde vem | Obrigatório |
|---|---|---|
| CNPJ da empresa do Simples | cadastro do cliente | sim |
| número do parcelamento | pasta do cliente | sim |
| mês da parcela a emitir | rotina do mês | sim |
| comprovantes das parcelas anteriores | cliente | sim |

## Passos

1. **IA:** Conferir no controle se a parcela de {competencia_br} já foi impressa ou paga e se há parcela em atraso.
2. **IA:** Preparar o nome `PARC.SIMPLES NACIONAL <MMAAAA> <cliente>.pdf`. A pasta que o POP indica é a do MEI, marcada A VALIDAR: a IA salva na pasta de parcelamentos do Simples e avisa a contadora.
3. **IA:** Montar a mensagem ao cliente com valor e vencimento lidos do PDF.
4. **Contadora:** Entra no e-CAC com o certificado do escritório e troca o perfil para o CNPJ {cnpj} ({razao_social}).
5. **Contadora:** Vai em Simples Nacional, Parcelamento (Simples e Simei).
6. **Contadora (ato externo, gate):** Em Solicitar, acompanhar e emitir DAS de parcelamento, Emissão de Parcela, confere parcela e valor de {competencia_br} e clica em Imprimir.
7. **IA, depois do ato:** Ler o PDF: CNPJ, parcela, valor e vencimento.
8. **IA, depois do ato:** Registrar no controle de parcelamentos.

## Evidência que vai para o pacote

- DAS da parcela em PDF
- linha no controle de parcelamentos

## Pare se

- parcela em atraso ou parcelamento rescindido
- procuração ausente ou vencida
- captcha ou tela diferente (a contadora resolve)

## Quando houver contrato do Integra Contador

Serviço PARCSN da API (`fiscal:FIS-KB-019`). Até lá, este checklist é o meio. A troca para a API só entra com o ok da
AC (contrato, certificado e procuração por serviço: `softwares:IC-02`).
