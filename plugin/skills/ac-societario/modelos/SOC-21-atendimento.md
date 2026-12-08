# Modelo SOC-21 · Atendimento ao cliente (checklist, resumo e retorno)

> O checklist é o do POP da Day. A IA preenche cada pergunta com a resposta do
> cliente e de onde ela veio (conversa, documento ou "não informado"), monta o
> resumo de uma página e a mensagem de retorno. **A IA não escolhe regime nem
> CNAE e não promete serviço:** o próximo passo é uma sugestão para a
> contadora decidir.

---

## 1. Checklist de atendimento · {{nome_lead}} · {{data_atendimento}}

| Pergunta (POP) | Resposta | De onde veio |
|---|---|---|
| Como o cliente está atuando? (pessoa física / MEI / PJ; MEI ou PJ: peça o CNPJ) | {{atuacao}} {{cnpj_se_houver}} | {{fonte_atuacao}} |
| Como estão as vendas? (ainda não vendeu / já vendeu x reais em tal data / ajuda alguém a vender: coprodução, afiliado) | {{vendas}} | {{fonte_vendas}} |
| Quais as despesas? Tem comprovantes? (aluguel, ferramentas, impostos, taxas, funcionários) | {{despesas}} | {{fonte_despesas}} |
| Tem prestadores de serviços? (freelancers, PJs, MEIs) | {{prestadores}} | {{fonte_prestadores}} |
| Onde chega o dinheiro? (em mãos, conta PF, conta PJ, conta de terceiro) | {{entrada_dinheiro}} | {{fonte_entrada}} |
| Como sai o dinheiro? (crédito, débito, transferência, PIX) | {{saida_dinheiro}} | {{fonte_saida}} |
| Situação das notas fiscais? (já emitiu / nunca emitiu / "o que é isso?") | {{notas}} | {{fonte_notas}} |
| Tem estrutura ou estabelecimento físico? | {{estrutura}} | {{fonte_estrutura}} |
| Já tem contador? | {{contador_atual}} | {{fonte_contador}} |

## 2. Resumo de uma página

**Situação:** {{situacao_em_tres_linhas}}

**O que falta:** {{lista_do_que_falta}}

**Alertas para a contadora:** {{alertas}}

**Próximo passo sugerido (a contadora decide):** {{sugestao}}

| Situação encontrada | Sugestão para a contadora avaliar | POP seguinte |
|---|---|---|
| pessoa física que quer formalizar | abertura (MEI ou empresa: decisão da contadora) | SOC-22 (MEI) ou SOC-10 (abertura) |
| MEI ou PJ com outro contador | transferência de contabilidade | SOC-24 e SOC-26 |
| MEI com faturamento perto ou acima do limite | desenquadramento | SOC-27 |

## 3. Mensagem de retorno

```
Olá, {{nome_lead}}! Obrigada pela conversa. Pelo que você contou,
{{resumo_para_o_cliente}}. O próximo passo é {{proximo_passo_para_o_cliente}}.
Para seguir, me envie: {{documentos_que_faltam}}.
```

## 4. Pedido de documentos ao lead

A lista `{{documentos_que_faltam}}` sai do script da executora, que lê as
entradas de origem cliente da ficha do SOC-21 (o nome e o contato do lead já
chegam pelo canal do escritório e não entram no pedido):

```sh
python3 ../ac-coleta-documentos/scripts/montar_pedido.py montar \
  --lead "{{nome_lead}}" --canal whatsapp --competencia AAAA-MM --pops SOC-21 \
  --saida <pasta do pacote>/entradas/pedido.json --md <pasta do pacote>/entradas/pedido.md
```

O envio do pedido segue o gate da ac-coleta-documentos (`montar_pedido.py
aprovar` com o ok da contadora, depois `marcar-enviado`).

---

## De onde vem cada campo

| Campo | De onde vem |
|---|---|
| `nome_lead`, contato | entrada "nome e contato do lead" (canal do escritório) |
| `documentos_que_faltam` | `pedido.md` do `montar_pedido.py` (seção 4) |
| `atuacao`, `cnpj_se_houver` | conversa e cartão CNPJ |
| `vendas` | extratos, prints ou notas que mostram o faturamento; sem documento, "segundo o cliente" |
| `despesas` | relação das despesas com comprovantes |
| `prestadores` | contratos ou lista de prestadores |
| `notas` | notas já emitidas, se houver |
| `contador_atual` | conversa (nome do contador atual) |
| `fonte_*` | "conversa", nome do documento ou "não informado" |
| `alertas` | os `pare_se` da ficha que apareceram (conta de terceiros, dados que não fecham, PF já recebendo como empresa) |
| `sugestao` | tabela acima; a decisão é da contadora |

## Conferências

- toda resposta com a fonte; número de faturamento só com documento (ou marcado "segundo o cliente");
- valores que não fecham entre si (ex.: faturamento declarado x extrato): alerta, não correção;
- nada de regime, CNAE, preço ou prazo prometido na mensagem.
