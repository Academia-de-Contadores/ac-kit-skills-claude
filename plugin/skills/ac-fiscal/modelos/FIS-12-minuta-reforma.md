# FIS-12 · Modelo da minuta de resposta da Reforma (5 caixas)

> Meio do POP FIS-12. Executora: `ac-reforma-tributaria-rag`: a IA consulta o
> corpus com o contrato de busca da executora (`references/retrieval-contract.md`)
> e escreve a minuta abaixo. Dado mínimo por tipo de pergunta:
> `knowledge/source-package/14-15-FICHA-DADOS-MINIMOS-POR-PERGUNTA.md`. Resposta
> de WhatsApp: 6 a 10 linhas, sem tabela
> (`knowledge/source-package/10-11-FICHA-MODO-WHATSAPP-CLIENTE.md`). A contadora
> confere e envia.

## De onde vem cada campo

| Campo | Origem |
|---|---|
| `{{canal}}`, `{{data}}`, `{{pergunta}}` | mensagem do cliente como chegou |
| `{{dados_usados}}` | cadastro do cliente e o que ele mandou |
| `{{dados_faltantes}}` | ficha de dados mínimos da executora |
| `{{fonte_ou_lacuna}}` | resultado da busca na executora (id, trecho e data) ou `LACUNA DE FONTE OFICIAL` |
| `{{leitura}}` | leitura preliminar, sem conclusão fechada |
| `{{proximo_passo}}` | pedido de documento, FIS-10 (decisão de regime) ou retorno da contadora |

## As 5 caixas (para a contadora)

1. **Dados usados:** {{dados_usados}}
2. **Dados que faltam:** {{dados_faltantes}}
3. **Fonte ou lacuna:** {{fonte_ou_lacuna}}
4. **Leitura preliminar:** {{leitura}}
5. **Próximo passo:** {{proximo_passo}}

## Versão WhatsApp (6 a 10 linhas)

> Oi, {{nome}}! Sobre {{tema}}: {{o_que_muda}}. Isso importa porque {{por_que_importa}}. Para te responder certinho, preciso de {{dados_faltantes}}. Próximo passo: {{proximo_passo}}. (Regra ainda pode mudar até {{data_reverificar}}; confirmo antes de qualquer decisão.)

## Registro da dúvida (linha na página do cliente)

`{{data}} | {{canal}} | {{tema}} | caixa 3: {{fonte_ou_lacuna}} | próximo passo: {{proximo_passo}} | enviado em: [após o ok]`

## Pare se

- a pergunta pede decisão de regime, cálculo, classificação ou contrato (vai para o FIS-10 ou a contadora)
- não há fonte: a caixa 3 diz LACUNA DE FONTE OFICIAL e a leitura não conclui
- o cliente pede para "garantir" carga ou economia
