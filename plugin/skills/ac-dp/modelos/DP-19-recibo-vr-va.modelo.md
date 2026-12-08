# Modelo DP-19: recibo de vale-refeição e vale-alimentação

> Modelo do relatório "Recibo de Vale Refeição - Personalizado" do Domínio
> (Relatórios → Gerenciador de Relatórios → Vale Refeição-Transporte-Compra).
> Não há conta: o valor vem do cliente ou da CCT. No campo Valor R$ do Domínio,
> usar ponto e não vírgula.

**RECIBO VALE REFEIÇÃO**
**Razão Social:** {{razao_social}} · **CNPJ/CEI:** {{cnpj}}
**Endereço:** {{endereco}} · **Nº:** {{numero}}
**Cidade:** {{cidade}} · **UF:** {{uf}} · **CEP:** {{cep}}

Eu, {{nome}}, portador da Carteira de Trabalho e Previdência Social sob nº
{{ctps_numero}}, série: {{ctps_serie}}, UF: {{ctps_uf}}, recebi da empresa acima
o Vale Refeição correspondente ao mês de {{competencia_extenso}}, no valor de
R$ {{valor}} ({{valor_extenso}}).

{{cidade}}, {{data_emissao_extenso}}.

______________________
{{nome}}

## De onde vem cada campo

| Campo | Origem |
|---|---|
| razão social, CNPJ, endereço | cadastro do cliente (`cliente.json`) |
| nome e CTPS | cadastro do funcionário no Domínio |
| `competencia_extenso` | competência pedida |
| `valor`, `valor_extenso` | valor informado pelo cliente ou cláusula da CCT; no Domínio com ponto decimal |
| `data_emissao_extenso` | data de emissão pedida |

Pare se: valor diferente da cláusula da CCT do cliente, pedido de pagar o
vale em dinheiro (Lei 14.442/2022, `dp:dp-002`) ou funcionário afastado no mês
sem orientação do cliente.
