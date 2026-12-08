---
portal: "Receita Estadual do Paraná, sistema Receita/PR (DF-e, NFC-e, CSC)"
url: "https://receita.pr.gov.br/"
modo: navegador
login: senha_contadora
saidas: ["registro do Id Token e da situação (CSC tarjado)", "confirmação do emissor"]
---
# Receita: CSC e Id Token da NFC-e no Receita/PR (POP FIS-44)

Base: POP FIS-44 "Geração do CSC da NFC-e na Receita Estadual do PR". Portal
da NFC-e do PR (`fiscal:FIS-KB-131`, não aberto na base). **LACUNA DE FONTE
OFICIAL:** a NPF 101/2014, citada na tela, não está na base. As regras abaixo
(até 2 CSC válidos por CNPJ base, revogação, produção só depois da
autorização do emissor) vêm da tela do portal mostrada no POP.

## Quem opera

A IA navega no navegador da contadora, com a sessão que ela abriu no Receita/PR.
**O CSC é segredo do contribuinte:** a IA não copia o CSC para arquivo,
mensagem ou pacote. A contadora copia o CSC direto para o sistema emissor. No
pacote fica só o Id Token, a situação e o CSC tarjado.

## Antes de entrar (a IA prepara)

| O que | De onde vem |
|---|---|
| CNPJ base (8 dígitos) | cliente.cnpj |
| Ambiente (produção ou homologação) | entrada.pedido (modelo `modelos/FIS-44-pedido-csc.exemplo.csv` da ac-fiscal) |
| Emissor autorizado para NFC-e e quantos CSC válidos já existem | entrada.pedido |

## Solicitar, campo a campo

| Passo | Tela / campo | O que preencher | De onde vem |
|---|---|---|---|
| 1 | Receita/PR, login | a contadora entra | contadora |
| 2 | menu à esquerda **DF-e** → **NFC-e** → **CSC** → **Controle** | clicar | — |
| 3 | tabela de CSC | contar os CSC com situação Ativo; com 2 ativos, parar | — |
| 4 | **Ambiente** | Produção (ou Homologação, se o pedido for de teste) | entrada.pedido |
| 5 | **CNPJ** | CNPJ do cliente | cliente.cnpj |
| 6 | gate | mostrar à contadora ambiente, CNPJ e quantos CSC ativos; esperar o ok | gate |
| 7 | **Solicitar** | depois do ok | contadora |
| 8 | tabela: **CSC** e **Id Token** | a contadora copia os dois para o emissor; a IA anota só o Id Token e a situação | contadora |
| 9 | **Revogar** | não usar: revogação é decisão da contadora, fora desta receita | — |

## Evidência

- Registro com CNPJ base, ambiente, Id Token, situação e data, com o CSC
  tarjado, e a confirmação de que o emissor aceitou os códigos.

## Pare se

- já existem 2 CSC válidos (a contadora decide qual revogar);
- o emissor ainda não tem autorização de uso para NFC-e em produção;
- não há cadastro no Receita/PR (FIS-42);
- alguém pedir o CSC por e-mail ou chat;
- a tela estiver diferente desta receita.

## Critério de conclusão (do POP)

O CSC e o Id Token gerados estão informados no sistema emissor de nota.
