# Checklist CON-05 · Processos da contabilidade (competência)

> As três seções são as do POP da Day: folha, fiscal e contabilidade, até o
> balancete do mês. A coluna "IA" diz o que a IA prepara; o que se grava no
> Domínio é a contadora quem grava. Pedir extrato ou documento ao cliente sai
> pela `ac-coleta-documentos`, com o ok da contadora. Consulta de comprovante
> no e-CAC é da contadora, sem robô (IN RFB 2.320/2026, art. 13). Processo
> interno do escritório; as regras legais do complemento de dez/2026 (lucros e
> presunção) vêm com a fonte na linha.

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
| Distribuição de lucros do mês (desde 2026) | soma por sócio e por mês com `montar_lancamentos.py retencao-lucros`; acima de R$ 50.000,00, retenção de 10% sobre o total, DARF 1841-01, EFD-Reinf e DCTFWeb (`comum:dp-013`, `contabil:ctb-152`); lançamentos pelo CON-08, seção 8 | [ ] |
| Lucro presumido com receita do ano acima de R$ 5 milhões | confere se a provisão de IRPJ e CSLL usou o acréscimo na presunção: 10% em 2026 (`fiscal:FIS-KB-043`), 20% em 2027 (`comum:FED-60`); a conta é do fiscal | [ ] |
| Balancete mensal para conferência | a contadora tira; a IA aponta conta com saldo estranho | [ ] |

## 4. Paradas

- folha ou pró-labore sem listagem;
- notas sem importar ou extrato faltando;
- Demonstrativo de Faturamento diferente do que foi para o Contábil;
- balancete anterior não fechado;
- no módulo Fiscal, as "duas abas" do pagamento ainda estão a validar com a Day;
- lucro acima de R$ 50.000,00 no mês para o mesmo sócio sem a retenção, lucro de 2025 aprovado em janeiro de 2026 ou sócio não residente (a contadora decide).

## Evidência no pacote

Checklist marcado, lista do que foi pedido e recebido, quadros de baixas e
balancete do mês em PDF, em `Clientes/<cliente>/<AAAA-MM>/CON-05/`.
