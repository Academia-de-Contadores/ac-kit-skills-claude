# Checklist CON-05 · Processos da contabilidade (competência)

> As três seções são as do POP da Day: folha, fiscal e contabilidade, até o
> balancete do mês. A coluna "IA" diz o que a IA prepara; o que se grava no
> Domínio é a contadora quem grava. Pedir extrato ou documento ao cliente sai
> pela `ac-coleta-documentos`, com o ok da contadora. Consulta de comprovante
> no e-CAC é da contadora, sem robô (IN RFB 2.320/2026, art. 13). Processo
> interno do escritório: o POP não aplica regra legal própria.

## 0. Antes de começar

| Item | De onde vem | Situação |
|---|---|---|
| Competência | contadora | [ ] |
| Porte do roteiro: empresa menor (folha, notas de saída e honorários) ou maior (malotes e planilhas) | entrevista | [ ] |
| Balancete do mês anterior fechado | Domínio (a contadora tira) | [ ] |
| Documentos do mês pedidos e recebidos | `ac-coleta-documentos` (pedido e conferência) | [ ] |

## 1. Folha de pagamento

| Passo do POP | IA | Feito |
|---|---|---|
| Listagem da folha e do pró-labore | confere que chegaram e soma nada por conta própria | [ ] |
| Pagamentos (baixas) de INSS, FGTS, folha, pró-labore, rescisões e férias no Domínio | quadro com valor e data de cada comprovante (CON-06) | [ ] |
| Integração contábil da folha | segue o CON-06 | [ ] |

## 2. Fiscal

| Passo do POP | IA | Feito |
|---|---|---|
| Notas de entrada: pegar no Busca NF-e, importar e contabilizar | organiza os XML com o `organizar_xml.py` da ac-dominio-operador | [ ] |
| Notas de saída e de serviço: importar | idem | [ ] |
| Pagamento do Simples Nacional (baixa no Domínio) | quadro de baixas (CON-07) | [ ] |
| Integração contábil | a contadora gera; a IA confere o Demonstrativo de Faturamento contra o que foi importado | [ ] |

## 3. Contabilidade

| Passo do POP | IA | Feito |
|---|---|---|
| Despesas: grupos, portal do cliente, malotes | lista as despesas com o documento de cada uma | [ ] |
| Extratos bancários | pedidos pela `ac-coleta-documentos`; lançamentos de extrato pela skill lancamentos-contabeis | [ ] |
| Despesas da contabilidade, honorários e capital social | lançamentos montados pelo CON-08 (`scripts/montar_lancamentos.py`) | [ ] |
| Balancete mensal para conferência | a contadora tira; a IA aponta conta com saldo estranho | [ ] |

## 4. Paradas

- folha ou pró-labore sem listagem;
- notas sem importar ou extrato faltando;
- Demonstrativo de Faturamento diferente do que foi para o Contábil;
- balancete anterior não fechado;
- no módulo Fiscal, as "duas abas" do pagamento ainda estão a validar com a Day.

## Evidência no pacote

Checklist marcado, lista do que foi pedido e recebido, quadros de baixas e
balancete do mês em PDF, em `Clientes/<cliente>/<AAAA-MM>/CON-05/`.
