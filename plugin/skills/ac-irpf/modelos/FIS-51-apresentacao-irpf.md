# FIS-51 · Modelo da apresentação do IRPF do exercício

> Meio do POP FIS-51. Os 8 slides seguem o texto da Day (corpo do POP); aqui
> estão os campos que mudam todo ano e de onde cada um vem. Nenhum número do
> exercício entra sem a contadora conferir na Receita: prazo, limites de
> obrigatoriedade, multa mínima e número de quotas não estão na base (LACUNA DE
> FONTE OFICIAL). A IA não repete os números de 2026 do POP para o exercício
> seguinte. O envio à carteira é da contadora.

## Campos e origem

| Campo | Origem |
|---|---|
| `{{exercicio}}`, `{{ano_base}}` | ano corrente e anterior |
| `{{inicio_prazo}}`, `{{fim_prazo}}` | site da Receita, conferido pela contadora em `{{data_conferencia}}` |
| `{{limite_tributaveis}}`, `{{limite_isentos}}`, `{{limite_bens}}`, `{{limite_rural}}` | regras do exercício publicadas pela Receita, conferidas pela contadora (no IRPF 2026 a receita bruta rural também era critério, `contabil:ctb-154`) |
| `{{multa_minima}}`, `{{quotas_maximo}}`, `{{valor_minimo_quota}}` | regras do exercício, conferidas pela contadora |
| `{{escritorio}}`, `{{canal}}`, `{{email}}` | dados do escritório |
| `{{data_conferencia}}` | data em que a contadora conferiu os números |

## Slides (só os trechos que mudam)

1. **Imposto de Renda {{exercicio}}:** período de entrega da declaração, ano-base {{ano_base}}.
2. **Prazo de entrega:** de {{inicio_prazo}} até {{fim_prazo}}. Enviar os documentos o quanto antes.
3. **Quem precisa declarar:** rendimentos tributáveis acima de {{limite_tributaveis}}; isentos acima de {{limite_isentos}}; bens acima de {{limite_bens}} em 31/12/{{ano_base}}; receita bruta da atividade rural acima de {{limite_rural}}; bolsa, ganho de capital e exterior conforme as regras do exercício. A partir do IRPF 2027: quem recebeu mais de R$ 600 mil no ano (somando isentos e lucros) entra na tributação mínima, e quem recebeu lucros acima de R$ 50 mil por mês da mesma empresa teve 10% retidos (Lei 15.270/2025, `fiscal:FIS-KB-014`); a regra de obrigatoriedade sai na IN do exercício.
4. **Documentos necessários:** lista do FIS-52.
5. **Imposto a pagar:** quota única ou até {{quotas_maximo}} quotas (mínimo de {{valor_minimo_quota}} por quota), conforme a regra do exercício.
6. **Multa por atraso:** mínimo de {{multa_minima}}, conforme a regra do exercício.
7. **Como enviar os documentos:** pelo {{canal}} ou pelo e-mail {{email}}.
8. **Fechamento:** {{escritorio}}.

## Mensagem de envio (WhatsApp ou e-mail)

> Olá! Começou o período do Imposto de Renda {{exercicio}}. Preparamos um resumo com prazo, quem precisa declarar e a lista de documentos. Quanto antes você mandar, mais tranquilo fica. Qualquer dúvida, é só chamar no {{canal}}.

## Pare se

- algum campo do exercício não foi conferido na Receita (não enviar com o número do ano anterior)
- a contadora não aprovou a apresentação
