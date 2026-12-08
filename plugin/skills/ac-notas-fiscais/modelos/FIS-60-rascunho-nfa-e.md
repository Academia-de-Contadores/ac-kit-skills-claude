# Rascunho da NFA-e (Receita/PR) · {{cliente}} · {{data_emissao}}

> Modelo do POP FIS-60. A IA preenche os campos `{{...}}` e a contadora aprova
> antes de qualquer clique em **Emitir**. CFOP, NCM, indicador da IE e
> consumidor final são decisão da contadora (a skill não escolhe). Nada de
> senha aqui.

Estado: {{estado}} (pronto para o ok, pergunta ou fora)

## Emitente

| Campo | Valor | De onde vem |
|---|---|---|
| Nome/Razão Social | {{emitente_nome}} | cliente.razao_social |
| CNPJ | {{emitente_cnpj}} | cliente.cnpj |
| Endereço | {{emitente_endereco}} | cliente.municipio, cliente.uf (só conferir na tela) |

## Destinatário

| Campo | Valor | De onde vem |
|---|---|---|
| Tipo de Documento | {{dest_tipo}} (CPF, CNPJ ou Identificação Estrangeira) | entrada.pedido |
| Documento | {{dest_documento}} | entrada.pedido; CNPJ conferido pela contadora na consulta de CNPJ da RFB |
| Nome/Razão Social | {{dest_nome}} | entrada.pedido ou entrada.cartao_cnpj |
| País, CEP, Logradouro, UF, Município, Bairro | {{dest_endereco}} | entrada.pedido ou entrada.cartao_cnpj |
| Indicador da IE do Destinatário | {{dest_indicador_ie}} (1 - Contribuinte ICMS ou Não contribuinte) | contadora (consulta ao Sintegra/PR) |
| Inscrição Estadual (se contribuinte) | {{dest_ie}} | contadora (Sintegra/PR) |

## Identificação da Nota

| Campo | Valor | De onde vem |
|---|---|---|
| Natureza da Operação | {{natureza}} (POP: Venda) | contadora (POP: valor indicado) |
| Tipo de Operação | 1 - Saída | — |
| Destino da Operação | {{destino}} (POP: 1 - Operação Interna) | entrada.pedido (UF do destinatário) |
| Finalidade da Emissão | 1 - NF-e normal | — |
| Indicador de Presença do Comprador | {{presenca}} (POP: 0 - Não se aplica) | contadora (POP: valor indicado) |
| Data de Entrada/Saída diferente da emissão? | {{data_saida_diferente}} (POP: Não) | entrada.pedido |
| Consumidor final? | {{consumidor_final}} (POP: Sim) | contadora |
| Existe intermediador? | Não | — |
| Documentos Fiscais Referenciados | Não | — |
| Possui autorização para obter XML? | Não | — |

## Produtos

| Código | Descrição | NCM | CFOP | Unidade | Quantidade | Valor unitário | Total |
|---|---|---|---|---|---|---|---|
| {{codigo}} | {{descricao}} | {{ncm}} | {{cfop}} | {{unidade}} | {{quantidade}} | {{valor_unitario}} | {{total_item}} |

CFOP do POP: 5102 venda dentro do estado, 6102 fora do estado. NCM: conforme o
produto. Os dois são escolhidos pela contadora (a `ac-fiscal-cfop` pode
sugerir o CFOP; a decisão fica registrada aqui).

## Pagamento e transporte

| Campo | Valor | De onde vem |
|---|---|---|
| Meio de Pagamento | {{pagamento}} (sem informação: 90 - Sem pagamento) | entrada.pedido |
| Modalidade do Frete | {{frete}} (POP: 9 - Sem Ocorrência de Transporte) | entrada.pedido |

## Total

| Total dos produtos | Total da nota |
|---|---|
| {{total_produtos}} | {{total_nota}} |

## Ok da contadora

- Por: {{aprovado_por}}
- Em: {{aprovado_em}}
- Texto: "{{aprovado_texto}}"
