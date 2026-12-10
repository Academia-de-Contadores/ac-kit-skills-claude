# Modelo DP-32: mensagem de pró-labore para o cliente

> Texto da Day com os números trocados por campos. Todo número vem de
> `scripts/calculo_eventos.py pro-labore` (e `fator-r` na versão com Fator R),
> com a competência do envio. Os exemplos do POP (R$ 1.320,00, R$ 145,20,
> IR de R$ 50 a R$ 70) são de anos anteriores: em 2026 o salário mínimo é
> R$ 1.621,00 e a redução da Lei 15.270/2025 zera o IR até R$ 5.000,00.

## Versão 1: pró-labore fixo

Oiee {{nome_cliente}}, boa tarde! Tudo bem?

Vou te explicar um pouquinho sobre o seu pró-labore.

Ele é o salário mensal do dono da empresa, ou podemos dizer que é sua retirada
mensal de faturamento, e vocês podem usar inclusive para comprovar renda.

Então, por exemplo, se tiramos um pró-labore no valor de *{{pro_labore}}*, você
vai pagar {{aliquota_inss}} de INSS, que totaliza um valor de *{{inss}} mensal*{{frase_irrf}}.

Esse INSS, com a formalização, você passa a ter benefícios previdenciários, se
estiver dentro da carência e com o pagamento em dia, por exemplo: aposentadoria
por idade, salário-maternidade, pensão por morte.

A guia mandamos mensalmente aqui no grupo e também incluímos no Portal do
Cliente; ela vence no dia *{{dia_vencimento}} de cada mês*.

## Versão 2: pró-labore com Fator R

(texto da Day, seção 2 do POP, com os mesmos campos acima e mais:)

- faturamento de notas: *{{faturamento_mes}}*
- pró-labore pela regra prática (28% do faturamento): *{{pro_labore_regra_pratica}}*
- INSS sobre ele: *{{inss_regra_pratica}}*

## De onde vem cada campo

| Campo | Origem |
|---|---|
| `nome_cliente` | cadastro do cliente |
| `pro_labore` | valor pedido |
| `aliquota_inss`, `inss` | `calculo_eventos.py pro-labore` → `inss_retido` (11%, com teto) |
| `frase_irrf` | vazio se `irrf` = 0; senão ", e o valor de Imposto de Renda de *{{irrf}}*" |
| `dia_vencimento` | `vencimento_guia` do script (dia 20) |
| `faturamento_mes`, `pro_labore_regra_pratica` | `calculo_eventos.py fator-r --faturamento-mes` |
| `inss_regra_pratica` | `calculo_eventos.py pro-labore` com o valor da regra prática |

Pare se: o valor fica abaixo do salário mínimo do ano (o script avisa) ou o
cliente não é do Simples com Fator R e pediu a versão 2.

Distribuição de lucros: desde 01/2026, lucro acima de R$ 50.000,00 no mês pago
pela mesma empresa ao mesmo sócio tem retenção de 10% de IR na fonte, sem
deduções (Lei 15.270/2025, art. 6º-A da Lei 9.250, `comum:dp-013`). Se o
cliente pergunta "pró-labore ou lucro?", a mensagem não fecha a conta: chamar o
Contábil e o Fiscal, que consideram a retenção no equilíbrio.
