# FIS-10 · Modelo do diagnóstico de adequação ao Simples 2027

> Meio do POP FIS-10. Executora: `ac-reforma-tributaria-rag`. A IA monta o
> dossiê, a lista de lacunas, a matriz de cenários, o roteiro da reunião e as
> minutas; a decisão de regime é do cliente com a contadora e fica registrada em
> ata. Regras desta skill da Reforma valem aqui: cenário consultivo, nunca "o
> melhor regime é" nem promessa de economia (`knowledge/source-package/11-12-FICHA-CALCULO-REGIME-MOTOR.md`
> da executora); dado crítico faltando vira NÃO CALCULADO
> (`knowledge/source-package/14-15-FICHA-DADOS-MINIMOS-POR-PERGUNTA.md`).
> Números de 2027 só com a premissa datada de `references/cbs-2027-simulation.md`
> da executora (CBS de referência de 11,3% calculada pelo TCU, pendente do Senado
> até 15/12/2026; IBS de 0,1%). Depois dessa data, reconferir antes de usar.

## De onde vem cada campo

| Campo | Origem |
|---|---|
| `{{cliente}}`, `{{cnpj}}`, `{{cnae}}`, `{{anexos}}`, `{{municipio}}` | cadastro do cliente |
| `{{rbt12}}`, `{{receita_mensal}}`, `{{aliquota_efetiva_atual}}` | PGDAS-D ou Domínio da última competência |
| `{{folha12}}`, `{{fator_r}}` | `scripts/fator_r.py` (FIS-32) |
| `{{pct_b2b}}`, `{{clientes_grandes}}`, `{{credito_comprador}}` | dossiê, bloco Vendas e carteira (cliente) |
| `{{compras_creditaveis}}`, `{{margem}}`, `{{prazo_recebimento}}` | cliente e financeiro |
| `{{cenario_A}}` a `{{cenario_D}}` | Simulador Quatro Regimes do KAC (cópia do cliente); sem dado, `NÃO CALCULADO` |
| `{{data_analise}}`, `{{fonte_premissa_2027}}` | data do dia e linha de `cbs-2027-simulation.md` usada |

## Ficha 1 · Identificação

Cliente {{cliente}} · CNPJ {{cnpj}} · CNAE {{cnae}} · anexo(s) {{anexos}} · {{municipio}} · análise de {{data_analise}}

## Dossiê em 4 blocos

| Bloco | Dado | Valor | Situação (ok, falta, divergente) |
|---|---|---|---|
| Regime e receita | RBT12 / receita mensal / alíquota efetiva | {{rbt12}} / {{receita_mensal}} / {{aliquota_efetiva_atual}} | |
| Folha | folha 12 meses / Fator r | {{folha12}} / {{fator_r}} | |
| Vendas e carteira | % para PJ do regime regular / clientes grandes / crédito ao comprador | {{pct_b2b}} / {{clientes_grandes}} / {{credito_comprador}} | |
| Custos e caixa | compras com crédito / margem / prazo | {{compras_creditaveis}} / {{margem}} / {{prazo_recebimento}} | |

## Ficha 2 · Lacunas

| Dado que falta | Quem manda | Até quando | Cenário que fica NÃO CALCULADO |
|---|---|---|---|
| | | | |

## Matriz de cenários (premissa de 2027: {{fonte_premissa_2027}})

| Cenário | Tributos líquidos estimados | Crédito para o comprador | Efeito no caixa | Premissas |
|---|---|---|---|---|
| A · Simples como hoje | {{cenario_A}} | | | |
| B · Simples com IBS e CBS no regime regular | {{cenario_B}} | | | |
| C · Lucro Presumido | {{cenario_C}} | | | |
| D · Lucro Real | {{cenario_D}} | | | |

Leitura permitida: "Sob estas premissas, o cenário mais favorável parece ser ...". Proibido: "o melhor regime é", "vai economizar".

## Roteiro da reunião (60 minutos)

1. O que muda em 2027 (10 min) · 2. O que os números mostram e o que falta (20 min) · 3. Perguntas do cliente (15 min) · 4. Decisão ou data da decisão (10 min) · 5. Próximos passos (5 min)

## Minuta da ata

Em {{data_reuniao}}, {{cliente}} decidiu {{decisao}}, ciente das premissas e lacunas listadas. Responsável pela opção no portal: contadora {{contadora}}, até {{prazo_opcao}} (prazo conferido na norma vigente).

## Plano D7, D30, D90

| Ação | O quê | Responsável | Prazo | Evidência |
|---|---|---|---|---|
| A-01 | | | D7 | |
| A-02 | | | D30 | |
| A-03 | | | D90 | |

## Pare se

- faltam RBT12, folha ou o perfil de venda (os cenários ficam NÃO CALCULADO)
- o prazo de opção não foi conferido na norma vigente
- alguém pede promessa de economia ou a decisão pela IA
