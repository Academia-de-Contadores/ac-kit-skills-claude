# FIS-75 · Modelo do guia do Lucro Presumido para o cliente prestador de serviços

> Meio do POP FIS-75. O texto explicativo é o do guia da Day (corpo do POP); este
> modelo diz de onde vem cada número. Todo número sai de
> `scripts/simulador_tributario.py` (tabela `dados/presumido-real-<ano>.json`):
> nada de conta feita à mão. O guia vai à contadora para conferir e assinar; o
> envio ao cliente é dela. Em 2027 a CBS entra no lugar do PIS e da Cofins: a
> tabela de 2027 calcula só IRPJ e CSLL e avisa que CBS e IBS ficaram fora da
> conta até a alíquota da CBS sair.

## De onde vem cada campo

| Campo | Origem |
|---|---|
| `{{cliente}}`, `{{escritorio}}`, `{{cnpj_escritorio}}`, `{{crc}}` | cadastro do cliente e do escritório |
| `{{receita_trimestre}}`, `{{receita_mes}}` | Domínio (faturamento do trimestre e do mês) |
| `{{iss_aliquota}}` | alíquota do município conferida pela contadora (FIS-78 para Curitiba) |
| `{{limite_trimestre}}`, `{{excedente}}`, `{{base_irpj}}`, `{{base_csll}}` | simulador, campo `presumido` |
| `{{pis}}`, `{{cofins}}`, `{{iss}}`, `{{irpj}}`, `{{irpj_adicional}}`, `{{csll}}`, `{{total}}` | simulador, campo `tributos` e `total` |
| `{{provisao_mensal}}` | `{{irpj}} + {{irpj_adicional}} + {{csll}}` dividido por 3, conta do simulador (rodar com `meses` = 3 e dividir na planilha conferida) |
| `{{vencimentos}}` | agenda conferida pela contadora no ano (sem fonte na base: não preencher sozinho) |

## Quadro do trimestre ({{trimestre}})

| Tributo | Base | Alíquota | Valor |
|---|---|---|---|
| PIS (mês) | {{receita_mes}} | 0,65% | {{pis}} |
| Cofins (mês) | {{receita_mes}} | 3% | {{cofins}} |
| ISS (mês) | {{receita_mes}} | {{iss_aliquota}} | {{iss}} |
| IRPJ | {{base_irpj}} | 15% | {{irpj}} |
| IRPJ adicional | base acima de R$ 60.000,00 no trimestre | 10% | {{irpj_adicional}} |
| CSLL | {{base_csll}} | 9% | {{csll}} |
| **Total do mês de pagamento** | | | **{{total}}** |

Presunção majorada (LC 224/2025): limite do trimestre {{limite_trimestre}}; receita acima dele {{excedente}}. No 1º trimestre de 2026 a CSLL ainda não tinha o acréscimo (vale desde 01/04/2026).

## Provisão mensal recomendada

Reservar {{provisao_mensal}} por mês para o IRPJ e a CSLL do trimestre.

## Assinatura

{{escritorio}} · CNPJ {{cnpj_escritorio}} · CRC {{crc}} · (assinatura digital da contadora)

## Pare se

- a empresa ainda pode estar no Simples (decidir regime é pelo FIS-10)
- a alíquota de ISS ou a retenção não foram conferidas
- o período é de 2027 (CBS)
- o número do guia não saiu do simulador
