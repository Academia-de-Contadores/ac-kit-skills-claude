# Checklist SOC-28 · Transformação de MEI

> As seis seções abaixo são as do POP da Day, cada uma com responsável e datas
> de recebimento e saída. A coluna "IA" diz o que a IA prepara ou confere.
> Sair do Simei ("Deixar de ser MEI"), a declaração anual do MEI, a opção pelo
> Simples, o eSocial e a DCTFWeb são **sistemas da Receita Federal: a
> contadora (ou o titular, com o gov.br dele) faz, sem robô** (IN RFB
> 2.320/2026, art. 13). O que sai do escritório é com o ok da contadora.
>
> Regras e fontes: transformação de empresário individual em Ltda no registro
> (IN DREI 81/2020, art. 43, `societario:FED-14`); modelos de transformação
> EI para Ltda da JUCEPAR, só como apoio (`societario:PR-12`); sistema "Deixar
> de ser MEI" com gov.br prata ou ouro (`societario:RFB-27`); declaração anual
> do MEI e opção pelo Simples junto ao CNPJ (Res. CGSN 183/2025,
> `comum:RFB-22`); empregados e teto do MEI a partir de 2027 (LC 238/2026,
> `comum:RFB-24`). Se a receita do ano passou do limite, o caminho é o SOC-27.
>
> Atualização (10/12/2026): sair do Simei não exclui do Simples Nacional; a
> empresa segue optante e passa ao PGDAS-D, salvo vedação (Perguntão MEI,
> pergunta 6.6, `societario:RFB-26`). Não fazer nova opção. Se houver vedação,
> a opção para 2027 já fechou em 15/10/2026 (Res. CGSN 194/2026,
> `comum:FED-57`): a contadora decide. O nome do MEI desenquadrado segue a IN
> DREI/MEMP 1/2025, art. 6º, § 2º (`societario:FED-60`). O teto de R$ 110 mil
> em 2027 depende do art. 3º da LC 238/2026 (lei orçamentária de 2027); até 2
> empregados vale só para MEI de atividade rural.

## 0. Antes de começar (a IA confere)

| Item | De onde vem | Situação |
|---|---|---|
| CCMEI e cartão CNPJ | cliente | [ ] |
| Motivo: crescimento, sócio ou atividade nova | entrevista | [ ] |
| Mantém o mesmo CNPJ (transformação) | contadora | [ ] |
| Atividades futuras e endereço, com uso permitido | `modelos/desenquadramento-decisoes.exemplo.md` | [ ] |
| Capital e a base dele (balanço ou acervo) | contadora | [ ] |
| Dados dos sócios novos | `modelos/dados-socios.exemplo.csv` | [ ] |
| Receita do ano (se passou do limite, SOC-27) | `modelos/faturamento-mes-a-mes.exemplo.csv` e `scripts/limite_mei.py` | [ ] |
| DAS e declaração anual do MEI | contadora tira no PGMEI | [ ] |
| Forma de assinatura de cada sócio | cliente | [ ] |
| Funcionários | cliente | [ ] |

**Parar** se: regime ou CNAE sem decisão da contadora; DAS pendente; sócio
que não assina; endereço sem uso permitido; capital sem base (balanço ou acervo).

## Ato na Receita Federal, com quem age

1. **IA:** deixa pronto o resumo para a tela: motivo, data pretendida e regime decidido.
2. **Contadora:** confere o resumo e decide quando sair do Simei, junto com o registro da transformação na Junta.
3. **Contadora ou titular, com o gov.br dele (ato externo, gate):** sai do Simei pelo sistema "Deixar de ser MEI" (`societario:RFB-27`). A IA não entra e ninguém manda senha ou código.
4. **Contadora:** salva o comprovante na pasta do cliente.
5. **IA, depois do ato:** confere no comprovante a data com o resumo.

## 1. Societário

| Tarefa do POP | IA | Quem age |
|---|---|---|
| Grupo no WhatsApp com os sócios | mensagem pronta | escritório, com o ok |
| Termo de aprovação | pelo SOC-01 | contadora envia |
| Consulta de viabilidade | dados prontos para digitar | contadora no Empresa Fácil |
| Certificado digital e-CPF dos sócios | confere quem tem | sócios |
| Contrato social | minuta pelo SOC-29 (transformação em Ltda) | contadora revisa |
| Pagamento das taxas | confere o valor da guia com a tabela da Junta | cliente paga |
| Protocolar o processo | lista o que falta | contadora |
| Autorização de acesso para o escritório (antiga procuração) | prepara a mensagem pelo SOC-18 | titular concede, contadora valida |
| Situação no Simples Nacional | confere se a empresa segue optante e se há vedação na nova forma; não faz nova opção (pergunta 6.6 do Perguntão MEI) | contadora (Portal do Simples) |
| Bombeiros, licenciamento e alvará | lista o que muda | contadora |
| Notion e orientação tributária | resumo do regime | contadora |
| Cadastro no Domínio | ficha com os dados novos | equipe |
| Prefeitura para notas de serviço | lista | contadora |
| Certificado e-CNPJ | mensagem explicando | cliente decide |
| Contrato de prestação de serviços contábeis | confere se cobre o novo porte | escritório |
| Documentos no Portal do Cliente | lista | equipe |
| Saldo do pagamento do processo | lembrete | financeiro |
| Reunião de onboarding | pauta pronta | contadora |

## 2. Financeiro

| Tarefa do POP | IA | Quem age |
|---|---|---|
| Asaas e boleto, quando necessário | ficha pronta | financeiro, com o ok |
| Notion: controle de vencimento de contratos | dados prontos | financeiro |
| Nota fiscal do serviço, quando necessário | lembrete | contadora decide |
| Conferir o contrato de prestação de serviços | confere | financeiro |
| Caixinha de boas-vindas | lembrete | financeiro |

## 3. Fiscal

| Tarefa do POP | IA | Quem age |
|---|---|---|
| Parametrização no Domínio | ficha com regime e atividades | fiscal |
| Portal do Cliente / Onvio | lembrete | fiscal |
| SIEG (quando autorizado) e IRIS | dados prontos | fiscal |
| Receita Estadual para notas de comércio | lista se a atividade pede | contadora |
| Notas pelo escritório? Guia do MEI de terceiros? | registra a decisão | contadora |
| Planilha de despesas e planilha de notas | mensagens prontas | fiscal, com o ok |

## 4. Folha

| Tarefa do POP | IA | Quem age |
|---|---|---|
| Cadastro no sistema da folha | ficha | DP |
| Dados iniciais do eSocial e DCTFWeb da competência inicial | lista | contadora transmite |
| Terá pró-labore? Lista do eSocial zerado ou pró-labore fixo | registra a decisão | contadora |
| Particularidades dos funcionários no Notion | lista | DP |
| Documentação física no arquivo e no Drive | lembrete | DP |
| Contratos de serviços de terceiros pelo escritório? | registra a decisão | contadora |

## 5. Contábil e controladoria

| Tarefa do POP | IA | Quem age |
|---|---|---|
| Acessórias | pelo SOC-19 | controladoria |
| Revisar o cadastro no Domínio | compara com o cartão CNPJ novo | controladoria |
| Capital social na contabilidade | valor do contrato novo | contábil |
| Planilha de despesas explicada | mensagem pronta | contábil |
| Tributação analisada e equipe orientada | resumo para a contadora | contadora |
| Planilha "Cliente desde" | dados prontos | controladoria |
| Pró-labore, Simples, notas e licenciamento orientados | confere se as mensagens saíram | controladoria |

## 6. Gestão

| Tarefa do POP | IA | Quem age |
|---|---|---|
| Resumo da reunião | rascunho pronto | gestão envia, com o ok |
| Revisão geral da tributação | resumo do que está feito e do que falta | gestão |
| Previsão orçamentária e cadastro no Asaas | confere | gestão |

Em cada seção: **Responsável** · **Recebido em** · **Saída em**.

## Evidência

Checklist executado, protocolo e contrato registrado, novo cartão CNPJ e
cadastros atualizados na pasta do cliente.
