# Checklist CON-06 · Integração contábil da folha

> As três etapas são as do POP da Day. A IA prepara o roteiro e o quadro de
> pagamentos; quem copia a configuração, dá as baixas e gera a integração no
> Domínio é a contadora. Comprovantes de INSS no e-CAC: a contadora consulta,
> sem robô (IN RFB 2.320/2026, art. 13).
>
> Fonte do caminho no Domínio: solução 822, configurar e gerar a integração
> contábil da folha (`contabil:ctb-027`, só por link). Todo lançamento que a
> integração gera precisa de data, conta devedora, conta credora, histórico e
> valor (ITG 2000 (R1), item 6, `contabil:ctb-006`).

## 0. Antes de começar

| Item | De onde vem | Situação |
|---|---|---|
| É a primeira vez (parametrizar) ou a rotina do mês? | entrevista | [ ] |
| Competência | contadora | [ ] |
| Folha do mês fechada e relatório de encargos | Domínio, módulo Folha | [ ] |
| Comprovantes de pagamento da folha, do INSS e do FGTS, com valor e data | `modelos/pagamentos-folha.exemplo.csv`; INSS e FGTS a contadora consulta e salva | [ ] |
| Plano de contas com as contas da folha | plano do cliente | [ ] |
| Integração já gerada para a competência? | contadora confere no relatório de integração | [ ] |

## 1. Parametrizar (só na primeira vez)

| Passo do POP | IA | Feito |
|---|---|---|
| Trocar a empresa; Arquivo > Contabilidade > Configurar Integração > Copiar | roteiro com a empresa de destino | [ ] |
| "Todas as Contas" > Empresas > escolher > OK | idem | [ ] |
| Empresa de origem (sempre a mesma do escritório) e empresa de destino > Copiar | confere que a origem é a de sempre; diferente: parar | [ ] |

## 2. Pagamentos (baixas)

| Pagamento | Valor da folha | Valor pago | Data | Feito |
|---|---|---|---|---|
| Folha (Processos > Pagamentos > Folha > Novo > Gerar > Gravar) | {{valor_folha}} | {{pago_folha}} | {{data_folha}} | [ ] |
| Cada encargo (selecionar > Pagar > Novo > Gerar > Gravar) | {{valor_encargo}} | {{pago_encargo}} | {{data_encargo}} | [ ] |

Valor pago diferente do calculado sem explicação: parar e chamar a contadora.

## 3. Integração contábil

- [ ] Processos > Integração Contábil > Gerar > Gravar (a contadora).
- [ ] Conferir no relatório de integração e no balancete que os valores da folha entraram uma vez só.

## Evidência no pacote

Quadro de pagamentos, relatório de integração da competência e balancete com
os valores da folha, em `Clientes/<cliente>/<AAAA-MM>/CON-06/`.
