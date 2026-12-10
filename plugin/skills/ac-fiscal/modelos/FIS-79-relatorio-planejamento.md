# FIS-79 · Modelo do relatório de planejamento tributário

> Meio do POP FIS-79. O texto do relatório é o modelo da Day (corpo do POP); este
> arquivo diz de onde vem cada campo. O lado do Lucro Presumido sai de
> `scripts/simulador_tributario.py` (dados `dados/presumido-real-<ano>.json`). O
> lado do Simples NÃO é calculado pela IA: as tabelas dos Anexos não estão na base
> (LACUNA DE FONTE OFICIAL), então o valor vem do PGDAS-D ou do Domínio (DAS
> real dos últimos 12 meses ou simulação da contadora). Linguagem permitida:
> "sob estas premissas"; proibido prometer economia.

## De onde vem cada campo

| Campo | Origem |
|---|---|
| `{{empresa}}`, `{{cnpj}}`, `{{atividade}}`, `{{regime_atual}}`, `{{contadora}}` | cadastro do cliente |
| `{{frentes}}` (nome, natureza, receita atual, projeção) | entrevista com o cliente |
| `{{contrato_obra}}` (empreitada total ou parcial) | contrato do cliente, lido pela contadora |
| `{{simples_por_frente}}` | DAS dos últimos 12 meses (PGDAS-D) ou simulação da contadora no Domínio |
| `{{presumido_por_frente}}`, `{{presumido_total}}` | simulador, uma rodada por frente (atividade `empreitada_total_materiais`, `empreitada_mao_de_obra`, `servicos_em_geral` ou `comercio_industria`) |
| `{{diferenca}}` | campo `comparacao_presumido.diferenca_simples_menos_outro` do simulador |
| `{{data_analise}}` | data do dia |

## Comparativo por frente (cenário {{cenario}}: empreitada total ou parcial)

| Frente | Receita | Simples (informado) | Lucro Presumido (simulador) | Diferença |
|---|---|---|---|---|
| {{frente_1}} | {{receita_1}} | {{simples_1}} | {{presumido_1}} | {{diferenca_1}} |
| {{frente_2}} | {{receita_2}} | {{simples_2}} | {{presumido_2}} | {{diferenca_2}} |
| **Total** | | {{simples_total}} | {{presumido_total}} | {{diferenca}} |

## Premissas que o relatório precisa dizer

- Ano da simulação: 2026 (em 2027 a CBS substitui PIS e Cofins; a tabela de 2027 já calcula IRPJ e CSLL, mas CBS e IBS ficam fora até a alíquota da CBS sair: sem eles o relatório não compara com o Simples).
- Presunção majorada (LC 224/2025) acima de R$ 5 milhões no ano.
- IRRF de 10% sobre lucros acima de R$ 50 mil por mês por sócio (Lei 15.270/2025, `fiscal:FIS-KB-014`), quando houver distribuição.
- IRRF de 17,5% sobre juros sobre capital próprio, quando houver JCP (Lei 9.249/1995, art. 9º, § 2º, com a LC 224/2025, `fiscal:FIS-KB-022`).
- Empreitada total só com contrato e notas que provem o fornecimento de todos os materiais (Perguntão PJ 2026, cap. XIII, p-019).

## Conclusão (texto da contadora)

Sob estas premissas, o regime com menor valor estimado é {{regime_menor}}. A decisão é do cliente com a contadora.

## Pare se

- faltam receitas por natureza ou o DAS real do Simples
- o enquadramento da empreitada depende de contrato que não existe
- alguém pede promessa de economia
