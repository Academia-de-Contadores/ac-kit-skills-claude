---
portal: "Econet Editora, simulador do Simples Nacional"
url: "http://www.econeteditora.com.br/"
modo: navegador
login: senha_contadora
saidas: ["ficha de consulta do CNAE"]
---
# Receita: Econet, consulta de CNAE no simulador do Simples Nacional

> Meio do POP FIS-81 (nível E3). Econet é serviço pago de consulta
> (`contabil:ctb-149`): só o caminho das telas do POP e o link; nenhum texto da
> Econet vai para o repositório, o pacote ou o cliente. A regra do Fator r que
> vale é a da lei (LC 123/2006, art. 18, `fiscal:FIS-KB-001`); a Econet só ajuda
> a achar o anexo do CNAE. Código e descrição do CNAE também podem ser conferidos
> na API do IBGE (`fiscal:FIS-KB-015`), sem login.

## Quem opera

Depois do ok da contadora, a IA navega pelo navegador da contadora (navegador
integrado do app Claude ou Claude in Chrome), com o login do escritório que ela
fez. A IA nunca pede, lê, digita ou guarda código ou senha. Captcha, login,
sessão expirada, erro ou tela diferente: pare e chame a contadora.

Endereço: http://www.econeteditora.com.br/

## Consulta, campo a campo

| Passo | Tela / campo | O que preencher | De onde vem |
|---|---|---|---|
| 1 | Login (Código, Senha, Não sou um robô) | a contadora faz | contadora |
| 2 | Menu **Em destaque** → **Federal** → **Simples Nacional** | clicar | — |
| 3 | Página Simples Nacional, Âmbito Federal e Conceitos Gerais → **Simulador de Cálculos** | clicar | — |
| 4 | Simulador de apuração → "Indique o CNAE ou a atividade de sua empresa" | código CNAE de 7 dígitos | cliente.cnaes |
| 5 | Lista (colunas CNAE e Descrição) | escolher a linha do CNAE exato; mais de uma = parar | cliente.cnaes |
| 6 | Resultado | anotar: anexo, se é sujeito ao Fator r e o fundamento legal citado | — |

## Conferência antes de concluir

- O CNAE consultado é o que está no cartão CNPJ e no contrato social.
- Se o resultado diz "sujeito ao Fator r", o anexo depende do Fator r do mês: rodar `scripts/fator_r.py` com a folha e a RBT12 (FIS-32).
- Conferir se o CNAE está nos Anexos VI (impeditivos) ou VII (ambíguos) da Res. CGSN 140/2018 (`fiscal:FIS-KB-023`).

## Evidência

- ficha de consulta (CNAE, descrição, anexo, Fator r sim ou não, fundamento citado, data)
- print da tela na pasta do cliente (não no repositório)

## Quando parar

- o CNAE não aparece no simulador
- o resultado depende de condição que só a contadora decide (anexo, Fator r, atividade ambígua)
- o CNAE é impeditivo do Simples
- captcha, login ou tela diferente desta receita (conferir na primeira execução)
