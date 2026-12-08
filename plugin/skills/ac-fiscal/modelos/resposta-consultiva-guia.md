# Modelo da resposta consultiva dos guias (FIS-74, FIS-76, FIS-77 e FIS-78)

> Meio dos guias de consulta do Fiscal. A IA responde a partir do capítulo do
> guia (corpo do POP), confere a regra na fonte citada na ficha e, quando houver
> número, roda o script indicado. A resposta vai à contadora; o envio ao cliente é
> dela. Guia antigo (2020 a 2024) não vale sozinho: o aviso de legislação no topo
> do POP e `references/legislacao-vigente.md` mandam.

## De onde vem cada campo

| Campo | Origem |
|---|---|
| `{{pergunta}}`, `{{ano_base}}` | pedido do cliente ou da contadora |
| `{{capitulo}}` | seção do guia (corpo do POP) que trata do tema |
| `{{regra}}` e `{{fonte}}` | fonte da ficha do POP (id `pasta:id`, artigo ou pergunta) lida antes de responder; sem fonte, `LACUNA DE FONTE OFICIAL` |
| `{{quadro}}` | saída do script: `simulador_tributario.py` (Presumido e Real), `fator_r.py` (Fator r), nenhum script para alíquota de ISS (linha da tabela da prefeitura, conferida) |
| `{{faltam}}` | dados que a pergunta exige e o cliente não mandou |

## Resposta para a contadora

1. **Pergunta:** {{pergunta}} (ano-base {{ano_base}})
2. **Onde está no guia:** {{capitulo}}
3. **Regra vigente conferida:** {{regra}} · fonte {{fonte}} · conferida em {{data}}
4. **Quadro com as premissas:** {{quadro}}
5. **O que ainda falta:** {{faltam}}
6. **Para a contadora decidir:** {{decisao}}

## Ficha de consulta do ISS de Curitiba (FIS-78)

| CNAE | Subitem LC 116 | Alíquota na tabela | Alíquota conferida no site da Prefeitura | Local de incidência | Retenção |
|---|---|---|---|---|---|
| {{cnae}} | {{subitem}} | {{aliquota_tabela}} | {{aliquota_conferida}} (em {{data}}) | {{local}} | {{retencao}} |

## Pare se

- a regra do guia é anterior ao aviso de legislação e não foi conferida
- a pergunta é decisão de regime (FIS-10) ou de forma de apuração (contadora)
- a classificação final (CNAE, subitem, CST, NCM, anexo) é da contadora
- o cliente é do Simples e a dúvida é de ISS (o ISS segue o DAS, não a tabela do município)
