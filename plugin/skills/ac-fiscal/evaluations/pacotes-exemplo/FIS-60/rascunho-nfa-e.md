# Rascunho da NFA-e (Receita/PR) · Maria Fictícia Serviços de Beleza · 25/11/2026

> Rascunho feito com o modelo do POP FIS-60. A IA preencheu os campos e a contadora aprovou
> antes de qualquer clique em **Emitir**. CFOP, NCM, indicador da IE e
> consumidor final são decisão da contadora (a skill não escolhe). Nada de
> senha aqui.

Estado: aprovado pela contadora

## Emitente

| Campo | Valor | De onde vem |
|---|---|---|
| Nome/Razão Social | Maria Fictícia Serviços de Beleza | cliente.razao_social |
| CNPJ | 33.444.555/0001-00 | cliente.cnpj |
| Endereço | Curitiba/PR | cliente.municipio, cliente.uf (só conferir na tela) |

## Destinatário

| Campo | Valor | De onde vem |
|---|---|---|
| Tipo de Documento | CNPJ (CPF, CNPJ ou Identificação Estrangeira) | entrada.pedido |
| Documento | 00.000.000/0005-00 | entrada.pedido; CNPJ conferido pela contadora na consulta de CNPJ da RFB |
| Nome/Razão Social | Salão Parceiro Fictício Ltda | entrada.pedido ou entrada.cartao_cnpj |
| País, CEP, Logradouro, UF, Município, Bairro | Brasil, 80000-000, Rua Fictícia das Flores, 50, PR, Curitiba, Centro | entrada.pedido ou entrada.cartao_cnpj |
| Indicador da IE do Destinatário | Não contribuinte (1 - Contribuinte ICMS ou Não contribuinte) | contadora (consulta ao Sintegra/PR) |
| Inscrição Estadual (se contribuinte) | não se aplica | contadora (Sintegra/PR) |

## Identificação da Nota

| Campo | Valor | De onde vem |
|---|---|---|
| Natureza da Operação | Venda (POP: Venda) | contadora (POP: valor indicado) |
| Tipo de Operação | 1 - Saída | — |
| Destino da Operação | 1 - Operação Interna (POP: 1 - Operação Interna) | entrada.pedido (UF do destinatário) |
| Finalidade da Emissão | 1 - NF-e normal | — |
| Indicador de Presença do Comprador | 0 - Não se aplica (POP: 0 - Não se aplica) | contadora (POP: valor indicado) |
| Data de Entrada/Saída diferente da emissão? | Não (POP: Não) | entrada.pedido |
| Consumidor final? | Sim (POP: Sim) | contadora |
| Existe intermediador? | Não | — |
| Documentos Fiscais Referenciados | Não | — |
| Possui autorização para obter XML? | Não | — |

## Produtos

| Código | Descrição | NCM | CFOP | Unidade | Quantidade | Valor unitário | Total |
|---|---|---|---|---|---|---|---|
| 1 | Kit fictício de produtos para cabelo | 00000000 (fictício) | 5102 | UN | 10 | 45,00 | 450,00 |

CFOP do POP: 5102 venda dentro do estado, 6102 fora do estado. NCM: conforme o
produto. Os dois são escolhidos pela contadora (a `ac-fiscal-cfop` pode
sugerir o CFOP; a decisão fica registrada aqui).

## Pagamento e transporte

| Campo | Valor | De onde vem |
|---|---|---|
| Meio de Pagamento | 90 - Sem pagamento (sem informação: 90 - Sem pagamento) | entrada.pedido |
| Modalidade do Frete | 9 - Sem Ocorrência de Transporte (POP: 9 - Sem Ocorrência de Transporte) | entrada.pedido |

## Total

| Total dos produtos | Total da nota |
|---|---|
| 450,00 | 450,00 |

## Ok da contadora

- Por: Contadora Fictícia
- Em: 25/11/2026 15:00
- Texto: "pode emitir a NFA-e dos 10 kits"
