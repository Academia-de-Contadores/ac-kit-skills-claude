---
portal: "Receita Estadual do Paraná, sistema Receita/PR (solicitação de cadastro de usuário)"
url: "https://www.receita.pr.gov.br/receitapr/solicitacao_cadastros"
modo: navegador
login: certificado
saidas: ["termo de adesão assinado (PDF)", "tela ou e-mail de homologação"]
---
# Receita: cadastro de acesso ao Receita/PR (POP FIS-42)

Base: POP FIS-42 "Cadastro na Receita Estadual do PR". **LACUNA DE FONTE
OFICIAL:** a norma do termo de adesão ao Receita/PR, o prazo de 30 dias e o
endereço de envio não estão na base (`fiscal:FIS-KB-048`, RICMS/PR, não trata
do termo). Esses três pontos vêm do POP e da própria tela; conferir na primeira
execução.

## Quem opera

A IA preenche o formulário no navegador da contadora. **A assinatura digital é
do solicitante**, com o e-CPF dele instalado no computador: a contadora ou o
sócio seleciona o certificado e digita a senha. A IA nunca pede, lê, digita ou
guarda senha ou arquivo de certificado.

## Antes de entrar (a IA prepara)

| O que | De onde vem |
|---|---|
| CNPJ da empresa e inscrição estadual | cliente.cnpj, cliente.inscricao_estadual |
| Nome, CPF e e-mail do solicitante, e se tem e-CPF | entrada.solicitacao (modelo `modelos/FIS-42-solicitacao-acesso.exemplo.csv` da ac-fiscal) |
| Conferência: solicitante é sócio no cadastro ou é a contadora | cliente.socios |

## Solicitar, campo a campo

| Passo | Tela / campo | O que preencher | De onde vem |
|---|---|---|---|
| 1 | formulário de solicitação de cadastro | dados do solicitante e da empresa | entrada.solicitacao |
| 2 | confirmação dos dados | conferir contra o cadastro antes de confirmar | cliente.cnpj |
| 3 | gate | mostrar à contadora o formulário preenchido e esperar o ok | gate |
| 4 | **Termo de Adesão** → **Assinar Digitalmente** | com e-CPF: a contadora ou o sócio assina; homologação na hora | contadora |
| 5 | sem e-CPF: **Imprimir Termo** | salvar o PDF; o solicitante assina, reconhece firma e envia em até 30 dias ao endereço do item 4 do termo | contadora |
| 6 | **Cancelar Solicitação** | não usar sem pedido da contadora | — |

## Evidência

- Termo de adesão (PDF) e tela ou e-mail de homologação na pasta do cliente,
  com a data. No fluxo sem e-CPF: data da postagem.

## Pare se

- o solicitante não tem e-CPF (fluxo de papel: avisar o prazo de 30 dias e o custo do envio, que é do solicitante);
- os dados do formulário não batem com o cadastro;
- o sócio que precisa assinar não está disponível;
- a tela pedir senha, captcha ou estiver diferente desta receita.

## Critério de conclusão (do POP)

Homologação efetivada: na hora, pela assinatura com e-CPF, ou depois do e-mail
da Receita, no fluxo do termo impresso.
