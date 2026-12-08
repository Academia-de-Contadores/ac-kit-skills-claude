---
portal: "Econet Editora, ICMS Substituição Tributária"
url: "http://www.econeteditora.com.br/index.asp?url=inicial.php"
modo: navegador
login: senha_contadora
saidas: ["MVA e alíquota interna do NCM", "valor do ICMS-ST do simulador"]
---
# Receita: Econet, ICMS por substituição tributária (conferência da GNRE)

> Meio do POP FIS-30 (nível E3). A Econet é serviço pago de consulta
> (`contabil:ctb-149`): esta receita traz só o caminho das telas descrito no POP e
> o link; nenhum texto da Econet é copiado para o repositório, para o pacote ou
> para o cliente. O que a IA anota da tela são só os números da consulta (MVA,
> alíquota e base legal citada), para a conta paralela.

## Quem opera

Depois do ok da contadora, a IA navega na Econet pelo navegador da contadora
(navegador integrado do app Claude ou Claude in Chrome), no computador dela e
com o login do escritório que **ela** fez. A IA nunca pede, lê, digita ou
guarda código ou senha da Econet. Captcha ("Não sou um robô"), login, sessão
expirada, erro ou tela diferente da descrita: pare e chame a contadora.

Endereço: http://www.econeteditora.com.br/index.asp?url=inicial.php

## Login (a contadora faz)

Quadro **Autenticação**: Código, Senha, **Não sou um robô**, **LOGIN**. A IA só
começa com a página inicial aberta.

## Consulta e simulação, campo a campo

| Passo | Tela / campo | O que preencher | De onde vem |
|---|---|---|---|
| 1 | **EM DESTAQUE** → **ICMS** → **Substituição Tributária** | clicar | — |
| 2 | **Lista de Mercadorias Sujeitas à ST (Individual do Estado)** | clicar | — |
| 3 | Área Especial ICMS Substituição Tributária | bandeira do estado de destino | entrada.nota fiscal da operação |
| 4 | **Lista de mercadorias sujeitas à substituição tributária** → busca | 4 primeiros dígitos do NCM (ou CEST) e **Buscar** | entrada.nota fiscal da operação |
| 5 | Resultado → **Abrir** | linha do NCM certo; mais de uma linha = parar | entrada.nota fiscal da operação |
| 6 | Tela do NCM | anotar **MVA Original**, **MVA Ajustada 4%**, **MVA Ajustada 12%**, **Alíquota interna** e a base legal citada | — |
| 7 | Voltar → **Simulador de cálculos** | clicar | — |
| 8 | **Valor dos produtos** | valor do item | entrada.nota fiscal da operação |
| 9 | **Valor do frete** | frete do item (rateado, se a nota rateia) | entrada.nota fiscal da operação |
| 10 | **Alíquota do ICMS** | alíquota da operação | entrada.nota fiscal da operação |
| 11 | **MVA** | MVA escolhida pela contadora (original ou ajustada) | contadora |
| 12 | **Alíquota do ICMS Substituição Tributária** | alíquota interna do destino | contadora |
| 13 | **Calcular** | só depois de conferir os campos 8 a 12 com a contadora (consulta, não é ato externo) | contadora |
| 14 | Linha 18, **Valor do ICMS Substituição Tributária** | anotar o valor | — |

## Conferência antes de concluir

- Rodar `scripts/icms_st.py --entrada conferencia.json` com os mesmos valores dos passos 8 a 12 e o **Total a Recolher** da GNRE.
- O valor do simulador da Econet, o do script e o da GNRE precisam bater (tolerância de R$ 0,01). Qualquer diferença: `NAO BATE`, com os motivos prováveis do script, e a contadora decide.

## Evidência

- `conferencia.json` e a saída do script no pacote
- print da tela de resultado guardado na pasta do cliente (não no repositório)
- data e hora da consulta

## Quando parar

- NCM não aparece na lista de ST do estado, ou aparece em mais de uma linha
- MVA ou alíquota divergem entre a Econet e a nota
- o valor calculado não bate com a GNRE
- classificação do produto (NCM, CEST) em dúvida
- captcha, login, sessão expirada ou tela diferente desta receita (conferir na primeira execução)
