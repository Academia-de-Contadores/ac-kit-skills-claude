# Checklist SOC-27 · Desenquadramento do MEI

> As sete seções abaixo são as do POP da Day, cada uma com responsável e datas
> de recebimento e saída. A coluna "IA" diz o que a IA prepara ou confere. O
> desenquadramento no Simei, o PGMEI, a declaração anual do MEI, a opção pelo
> Simples, o eSocial e a DCTFWeb são **sistemas da Receita Federal: a
> contadora (ou o titular, com o gov.br dele) faz, sem robô** (IN RFB
> 2.320/2026, art. 13). O que sai do escritório é com o ok da contadora.
>
> Regras e fontes: limite de 2026 e faixas do excesso (Perguntão MEI, seção 6,
> `societario:RFB-26`; Res. CGSN 190/2026, `comum:RFB-23`); serviço
> "Comunicar desenquadramento do Simei" e "Deixar de ser MEI", com gov.br prata
> ou ouro (`societario:RFB-27`); teto e empregados a partir de 2027 (LC
> 238/2026, `comum:RFB-24`, com condição no art. 3º); declaração anual do MEI
> (Res. CGSN 183/2025, `comum:RFB-22`); ocupações permitidas (Res. CGSN
> 140/2018, Anexo XI, `comum:RFB-21`); nome do MEI desenquadrado (IN
> DREI/MEMP 1/2025, art. 6º, § 2º, `societario:FED-60`) e transformação em
> Ltda no registro (IN DREI 81/2020, art. 43, `societario:FED-14`).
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
| Receita do ano, mês a mês, com a fonte de cada número | `modelos/faturamento-mes-a-mes.exemplo.csv` | [ ] |
| Quadro do `scripts/limite_mei.py`: acumulado, mês em que passou e faixa do excesso | script | [ ] |
| Motivo: excesso de receita, atividade fora do Anexo XI, sócio, empregados ou escolha do cliente | entrevista | [ ] |
| DAS pagos, declaração anual e pendências do MEI | contadora tira no PGMEI | [ ] |
| Atividades futuras, endereço e se vira Ltda (contrato pelo SOC-29) | cliente e contadora | [ ] |
| Regime depois do desenquadramento | contadora | [ ] |
| Forma de assinatura do titular e dos sócios novos | cliente | [ ] |
| Funcionários | cliente | [ ] |

**Parar** se: faltar mês na receita (o script avisa) ou a data do excesso não
estiver apurada; regime ou atividades sem decisão da contadora; DAS em atraso
sem plano; titular que não assina; empresa com funcionários (DP antes).

O script só mede. O efeito do desenquadramento (a partir de 1º de janeiro do
ano seguinte ou retroativo) e o prazo da comunicação a contadora confere na
fonte e decide.

## Ato na Receita Federal, com quem age

1. **IA:** deixa pronto o resumo para a tela: motivo, mês em que passou e faixa do excesso (quadro do `limite_mei.py`), e regime decidido.
2. **Contadora:** confere o resumo e decide a data do efeito na fonte (`societario:RFB-26`, `comum:RFB-23`).
3. **Contadora ou titular, com o gov.br dele (ato externo, gate):** comunica o desenquadramento do Simei no serviço gov.br (`societario:RFB-27`). A IA não entra e ninguém manda senha ou código.
4. **Contadora:** salva o comprovante da comunicação na pasta do cliente.
5. **IA, depois do ato:** confere no comprovante o motivo e a data do efeito com o resumo.

## 1. Societário

| Tarefa do POP | IA | Quem age |
|---|---|---|
| Grupo no WhatsApp com os sócios | mensagem de boas-vindas pronta | escritório, com o ok |
| Termo de aprovação | pelo SOC-01 | contadora envia |
| Consulta de viabilidade | dados prontos para digitar | contadora no Empresa Fácil |
| Certificado digital e-CPF dos sócios | confere quem tem e quem não tem | sócios |
| Contrato social | minuta pelo SOC-29 | contadora revisa |
| Pagamento das taxas | confere o valor da guia com a tabela da Junta | cliente paga |
| Protocolar o processo | lista o que falta para protocolar | contadora |
| Autorização de acesso para o escritório (antiga procuração) | prepara a mensagem pelo SOC-18 | titular concede, contadora valida |
| Situação no Simples Nacional | confere se a empresa segue optante e se há vedação; não faz nova opção (pergunta 6.6 do Perguntão MEI) | contadora (Portal do Simples) |
| Bombeiros, licenciamento e alvará | lista o que muda com o novo porte e a nova atividade | contadora |
| Notion e cadastro no Domínio | ficha com os dados novos | equipe |
| Precisa de e-CNPJ? | sim ou não, conforme o regime e as notas | contadora |
| Contrato de prestação de serviços contábeis | confere se o atual cobre o novo porte | escritório |
| Documentos no Portal do Cliente | lista | equipe |
| Saldo do pagamento do processo | lembrete | financeiro |
| Reunião de onboarding | pauta pronta | contadora |

## 2. Financeiro

| Tarefa do POP | IA | Quem age |
|---|---|---|
| Asaas e boletos recorrentes em Assinaturas | ficha pronta | financeiro, com o ok |
| Notion: controle de vencimento de contratos | dados prontos | financeiro |
| Nota fiscal do serviço, quando necessário | lembrete | contadora decide |
| Conferir o contrato de prestação de serviços | confere | financeiro |
| Caixinha de boas-vindas | lembrete | financeiro |

## 3. Fiscal

| Tarefa do POP | IA | Quem age |
|---|---|---|
| Parametrização no Domínio | ficha com regime e atividades | fiscal |
| Portal do Cliente / Onvio | lembrete | fiscal |
| Orientação tributária no Notion | resumo do regime decidido | contadora |
| Receita Estadual para notas de comércio | lista se a atividade pede | contadora |
| Prefeitura para notas de serviço | lista | contadora |
| Notas emitidas pelo escritório? Guia do MEI de terceiros? | registra a decisão | contadora |
| Planilha de notas | envia se for o caso, com o ok | fiscal |
| Pendências de quando era MEI e parcelamento | resume o relatório que a contadora tirou | contadora |
| Declaração anual do MEI | lembra que é devida e quem transmite | contadora (sistema da Receita) |

## 4. Folha

| Tarefa do POP | IA | Quem age |
|---|---|---|
| Cadastro no sistema da folha | ficha | DP |
| Dados iniciais do eSocial e DCTFWeb da competência inicial | lista | contadora transmite |
| Terá pró-labore? Lista do eSocial zerado ou pró-labore fixo | registra a decisão | contadora |
| Particularidades dos funcionários no Notion | lista | DP |
| Documentação física no arquivo e no Drive | lembrete | DP |
| Contratos de serviços de terceiros pelo escritório? | registra a decisão | contadora |

## 5. Contábil

| Tarefa do POP | IA | Quem age |
|---|---|---|
| Planilha de despesas explicada ao cliente | mensagem pronta | contábil |
| Capital social na contabilidade | valor do contrato novo | contábil |
| Pasta do cliente no servidor | lembrete | contábil |

## 6. Controladoria

| Tarefa do POP | IA | Quem age |
|---|---|---|
| Acessórias, SIEG e IRIS | dados prontos (SOC-19 para o Acessórias) | controladoria |
| Revisar o cadastro no Domínio | compara com o cartão CNPJ novo | controladoria |
| Pró-labore, Simples e notas orientados | confere se as mensagens saíram | controladoria |
| Licenciamento cadastrado | confere | controladoria |
| Manual do cliente e apresentação de onboarding | pelo SOC-20 | controladoria |

## 7. Gestão

| Tarefa do POP | IA | Quem age |
|---|---|---|
| Revisão geral | resumo do que está feito e do que falta | gestão |

Em cada seção: **Responsável** · **Recebido em** · **Saída em**.

## Evidência

Quadro da receita (saída do `limite_mei.py`), checklist executado, protocolo
da alteração, novo cartão CNPJ e cadastros atualizados na pasta do cliente.
