# FIS-54 · Checklist do DARF de quota do IRPF

> Meio do POP FIS-54 (nível A). Enquanto não houver contrato do Integra Contador
> (Serpro), quem faz o ato no sistema da Receita é a contadora, com o login dela
> (ou o cliente, com o dele). A IA prepara, confere antes e depois e monta o
> pacote. Ela não abre o e-CAC nem o Meu Imposto de Renda, não clica, não digita e não lê tela logada:
> sistemas da Receita Federal ficam sem automação (IN RFB 2.320/2026, art. 13,
> `comum:RFB-28`; Termo de Uso da RFB, item 7.2.2, `softwares:ECAC-06`).
> A IA nunca pede, lê, digita ou guarda senha, código de acesso ou certificado.

## O que pedir antes

| O que | De onde vem | Obrigatório |
|---|---|---|
| CPF do cliente | cadastro do cliente pessoa física | sim |
| ano da declaração | cliente ou dossiê do FIS-20 | sim |
| número da quota e data em que o cliente vai pagar | cliente | sim |
| forma de acesso: o cliente entra com o gov.br dele, ou a contadora entra com procuração | cliente e contadora | sim |

## Passos

1. **IA:** Conferir no dossiê do FIS-20 o número de quotas e o valor de cada uma.
2. **IA:** Conferir que a data de pagamento escolhida não passa do vencimento da quota (a tela mostra a data máxima).
3. **IA:** Preparar o nome do arquivo `DARF IRPF <ano> quota <n> <cliente>.pdf` e a mensagem para {razao_social} com valor e vencimento.
4. **IA:** Nunca pedir a senha do gov.br do cliente: ou ele mesmo gera, ou a contadora usa a procuração.
5. **Contadora:** Entra no e-CAC (certificado dela com procuração, ou o cliente entra com o gov.br dele).
6. **Contadora:** Abre Meu Imposto de Renda, escolhe o ano e vai em Consultar Débitos.
7. **Contadora (ato externo, gate):** Em Emitir DARF e Alterar Quotas, escolhe a data de pagamento e emite o DARF da quota que vence em {competencia_br}.
8. **IA, depois do ato:** Ler o PDF: CPF, quota, valor com juros (se houver) e data de pagamento.
9. **IA, depois do ato:** Mensagem ao cliente só depois do ok da contadora.

## Evidência que vai para o pacote

- DARF da quota em PDF com o nome padronizado
- linha no controle de pagamentos do cliente

## Pare se

- cliente oferece a senha do gov.br (recusar e orientar)
- procuração inexistente ou vencida
- quota já liquidada ou valor diferente do dossiê
- captcha ou tela diferente (a contadora resolve)

## Quando houver contrato do Integra Contador

Não há serviço de DARF de quota do IRPF listado na página da API em 30/11/2026 (`fiscal:FIS-KB-019`): conferir no catálogo (`softwares:IC-01`). Até lá, este checklist é o meio. A troca para a API só entra com o ok da
AC (contrato, certificado e procuração por serviço: `softwares:IC-02`).
