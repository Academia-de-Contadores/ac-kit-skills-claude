# FIS-31 · Checklist da guia mensal do MEI (DAS no PGMEI)

> Meio do POP FIS-31 (nível A). Enquanto não houver contrato do Integra Contador
> (Serpro), quem faz o ato no sistema da Receita é a contadora, com o login dela
> (ou o cliente, com o dele). A IA prepara, confere antes e depois e monta o
> pacote. Ela não abre o PGMEI, não clica, não digita e não lê tela logada:
> sistemas da Receita Federal ficam sem automação (IN RFB 2.320/2026, art. 13,
> `comum:RFB-28`; Termo de Uso da RFB, item 7.2.2, `softwares:ECAC-06`).
> A IA nunca pede, lê, digita ou guarda senha, código de acesso ou certificado.

## O que pedir antes

| O que | De onde vem | Obrigatório |
|---|---|---|
| CNPJ do MEI | cadastro do cliente (`cliente.json`) | sim |
| mês de apuração e data em que o cliente vai pagar | cliente ou rotina do FIS-03 (dia 15) | sim |
| DAS em atraso ou débito antigo do MEI | cliente e registro do FIS-03 | sim |
| faturamento do mês e % do limite (`limite_mei.py` da ac-fiscal) | rotina do FIS-03 (dia 5) | não |

## Passos

1. **IA:** Conferir no cadastro que o regime é `mei` e que o CNPJ tem 14 posições (o dígito de exemplo fictício é inválido de propósito).
2. **IA:** Conferir se a competência {competencia_br} já tem DAS pago no registro do cliente (para não sair um segundo DAS do mesmo mês).
3. **IA:** Se houver DAS em atraso, separar a lista de meses e marcar para a contadora decidir (remissão da LC 238/2026 para dívidas até 13/10/2026, `comum:RFB-24`: confirmar a regulamentação da PGFN antes de orientar).
4. **IA:** Rodar `limite_mei.py` (skill ac-fiscal) com o faturamento do ano: acima de 80% do limite, avisar a contadora antes do DAS do mês.
5. **IA:** Preparar o nome do arquivo `DAS-MEI <AAAA-MM> <cliente>.pdf` e a mensagem ao cliente com valor e vencimento lidos do PDF.
6. **Contadora:** Abre o PGMEI (ou o app MEI oficial) com o acesso dela ou pede ao cliente que gere.
7. **Contadora:** Informa o CNPJ {cnpj} ({razao_social}), o ano {competencia_ano} e o mês {competencia_mes}; confere a coluna de situação; informa a data de pagamento se o mês estiver em atraso.
8. **Contadora (ato externo, gate):** Clica em Apurar/Gerar DAS para emitir a guia de {competencia_br} e salva o PDF na pasta do mês do cliente.
9. **IA, depois do ato:** Ler o PDF salvo: CNPJ {cnpj}, competência {competencia_br}, valor total e data de vencimento batem com o pedido.
10. **IA, depois do ato:** Se o PDF trouxer multa e juros, explicar à contadora (DAS gerado depois do vencimento).
11. **IA, depois do ato:** Montar a mensagem ao cliente; o envio só depois do ok da contadora.

## Evidência que vai para o pacote

- PDF do DAS na pasta do mês, com o nome padronizado
- linha no registro do cliente: competência, valor, vencimento e quem gerou

## Pare se

- CNPJ não é de MEI no cadastro ou o cliente foi desenquadrado
- receita acima do limite do ano
- DAS de meses anteriores em aberto (a contadora decide antes)
- PGMEI pede captcha, código de acesso ou mostra tela diferente (a contadora resolve; a IA não contorna)

## Quando houver contrato do Integra Contador

Serviço PGMEI da API (documentação em `fiscal:FIS-KB-019` e catálogo em `softwares:IC-01`): gera o DAS do MEI pela chamada oficial. Até lá, este checklist é o meio. A troca para a API só entra com o ok da
AC (contrato, certificado e procuração por serviço: `softwares:IC-02`).
