---
portal: "Econet Editora, RETENSERV"
url: "http://www.econeteditora.com.br/index.asp?url=inicial.php"
modo: navegador
login: senha_contadora
saidas: ["ficha de consulta de retenção por aba"]
---
# Receita: Econet, RETENSERV (serviço com retenção)

> Meio do POP FIS-82 (nível E3). Econet é serviço pago de consulta
> (`contabil:ctb-149`): só o caminho das telas do POP e o link; nenhum texto da
> Econet vai para o repositório, o pacote ou o cliente. A própria ferramenta avisa
> que a consulta é orientativa: o enquadramento é da contadora, com a descrição
> real da nota e o contrato.

## Quem opera

Depois do ok da contadora, a IA navega pelo navegador da contadora, com o login
do escritório que ela fez. A IA nunca pede, lê, digita ou guarda código ou
senha. Captcha, login, sessão expirada, erro ou tela diferente: pare e chame a
contadora.

Endereço: http://www.econeteditora.com.br/index.asp?url=inicial.php

## Consulta, campo a campo

| Passo | Tela / campo | O que preencher | De onde vem |
|---|---|---|---|
| 1 | Login | a contadora faz | contadora |
| 2 | Canto esquerdo, **GERAL** → **RETENSERV** → **AVANÇAR** | clicar | — |
| 3 | **Tipo** | **Código do Serviço (LC nº 116/2003)** (ou Descrição do serviço) | — |
| 4 | **Busca** | código do subitem, sem ponto (ex.: 702 para 7.02) | entrada.código do serviço na LC 116/2003 ou descrição do serviço da nota |
| 5 | **Buscar** → **Abrir** na linha certa | mais de uma linha possível = parar | entrada.código do serviço na LC 116/2003 ou descrição do serviço da nota |
| 6 | Abas **IRRF**, **Contribuições Sociais**, **INSS**, **Órgãos Federais**, **Órgãos Estaduais / Municipais / Distrital**, **ISS** | em cada aba, anotar: há retenção (sim ou não), alíquota, código de receita citado e vencimento | — |
| 7 | **Condições** | anotar se a condição depende de cessão de mão de obra, empreitada ou outro fato do contrato | — |

## Conferência antes de concluir

- A descrição da nota e o contrato batem com o subitem consultado (a retenção de INSS depende do que está descrito: arts. 111 e 112 da IN RFB 2.110/2022, citados pela ferramenta).
- Prestador do Simples: conferir as exceções na ficha antes de reter.
- Código de receita que vai para guia: conferir no Sicalc (FIS-33) ou na DCTFWeb antes de usar.

## Evidência

- ficha de consulta por aba (retém sim ou não, alíquota, código, vencimento, condição) com a data
- print das telas na pasta do cliente (não no repositório)

## Quando parar

- a descrição da nota não deixa claro o serviço
- o código aparece em mais de uma condição
- a condição exige análise do contrato
- captcha, login ou tela diferente desta receita (conferir na primeira execução)
