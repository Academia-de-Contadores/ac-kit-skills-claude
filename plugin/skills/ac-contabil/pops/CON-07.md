---
codigo: CON-07
titulo: "POP | Lançamento contábil detalhado no Domínio"
departamento: Contábil
skill_executora: ac-dominio-operador
nivel: E2
onda: 2
fonte_notion: e245eecf-f008-8380-8910-81bf11ac86d7
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "No trabalho de cada competência do cliente no Domínio; as baixas são feitas mês a mês"
  aplica_a:
    periodicidade: mensal
    meses: []
    dia_limite: null
    regimes: [simples, presumido, real, imune_isenta]
    condicoes: [contabil_no_dominio]
  entradas:
    - documento: "período a trabalhar (competências)"
      origem: contadora
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: "balancete atual"
      origem: escritorio
      formato: "pdf do balancete do Domínio"
      obrigatorio: true
      muda_resultado: true
    - documento: "comprovantes de pagamento do DAS e do DARF do e-CAC, com valor e data de cada mês"
      origem: contadora
      formato: "modelos/baixas-impostos.exemplo.csv, com o comprovante salvo pela contadora"
      obrigatorio: true
      muda_resultado: true
    - documento: "relatório da folha e do pró-labore"
      origem: escritorio
      formato: "relatórios da folha no Domínio"
      obrigatorio: true
      muda_resultado: true
    - documento: "valor do honorário do cliente"
      origem: escritorio
      formato: "contrato de prestação de serviços"
      obrigatorio: true
      muda_resultado: true
    - documento: "plano de contas do cliente com as contas de honorários e caixa"
      origem: escritorio
      formato: "modelos/plano-contas.exemplo.csv"
      obrigatorio: true
      muda_resultado: true
    - documento: "lançamentos de honorários do período (a pagar e pagamento)"
      origem: escritorio
      formato: "modelos/lancamentos-do-mes.exemplo.csv"
      obrigatorio: true
      muda_resultado: true
  entrevista:
    - "qual o período a trabalhar?"
    - "os impostos foram pagos em dia ou com juros?"
    - "qual o honorário e a data de pagamento de cada mês?"
    - "o plano de contas do cliente usa as mesmas contas do exemplo?"
  pare_se:
    - "comprovante de pagamento não localizado"
    - "valor pago diferente do calculado sem explicação"
    - "mês já fechado ou com lançamento duplicado"
    - "contas de honorários diferentes do plano do cliente"
    - "risco de excluir lançamento em Consulta e Lançamentos"
  fontes:
    - id: "contabil:ctb-022"
      sustenta: "solução 4707 do Domínio (ficha própria): colunas da planilha de importação de lançamentos, código reduzido da conta e marca de início de lote"
    - id: "contabil:ctb-006"
      sustenta: "ITG 2000 (R1), item 6: data, conta devedora, conta credora, histórico e valor em cada lançamento"
      vigencia: "R1 de dezembro de 2014"
    - id: "contabil:ctb-004"
      sustenta: "NBC TG 1001, item 2.11: regime de competência, base do honorário reconhecido no mês e do pagamento lançado na data em que ocorreu"
      vigencia: "exercícios iniciados a partir de 01/01/2023"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/montar_lancamentos.py"
    dados: []
    descricao: "confere os lançamentos de honorários (a pagar no último dia do mês e pagamento) contra o plano do cliente e o período, aponta duplicidade, totaliza por conta e grava os dados da planilha 4707; o valor pago das baixas vem do comprovante, sem conta"
  meio:
    tipo: arquivo_importacao
    caminho: "leiautes/CON-07-lancamentos-planilha.md"
  preparo:
    - item: pasta_escritorio
      para: "ler os comprovantes e o balancete e guardar o quadro de baixas, o arquivo de lançamentos e o pacote em Clientes/<cliente>/<AAAA-MM>/CON-07/"
    - item: cadastro_cliente
      para: "saber regime, honorário e se a contabilidade é feita no Domínio"
    - item: dominio_aberto
      para: "a contadora dar as baixas na Escrita Fiscal e na Folha, importar a planilha dos honorários e tirar o balancete final"
    - item: dado
      para: "valor pago e data de cada imposto e encargo, do comprovante"
      modelo: "modelos/baixas-impostos.exemplo.csv"
    - item: dado
      para: "plano de contas do cliente com os códigos reduzidos"
      modelo: "modelos/plano-contas.exemplo.csv"
    - item: dado
      para: "comprovantes do DAS e do DARF de cada mês"
      como_obter: "a contadora consulta no e-CAC (Consulta Comprovante de Pagamento) e salva na pasta do cliente (sistema da Receita: a IA não entra)"
  entrega: "quadro das baixas por mês (imposto, competência, valor pago com juros, data), arquivo dos lançamentos de honorários no leiaute da planilha 4707 (data do último dia do mês, histórico, débito, crédito, valor e pagamento) com o relatório do gerar_importacao.py, e conferência final contra o balancete; baixas, importação e lançamentos no Domínio são da contadora, depois do ok dela"
  ato_externo: false
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "balancete final conferido e planilha das baixas e dos honorários salvos na pasta do cliente"
  reverificar_em: "2027-05-31"
  casos_de_borda:
    - "imposto pago com atraso e juros"
    - "vários meses de uma vez"
    - "honorário pago em mês diferente"
    - "cliente sem folha"
    - "DAS pago em duplicidade"
  caso_teste: "evaluations/casos/CON-07.md"
  passa_para: "CON-08 (regras de débito e crédito) e CON-05 (balancete do mês)"
  executora: ac-dominio-operador
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, ato_externo, evidencia, reverificar_em, casos_de_borda, caso_teste, passa_para, executora]
---

# CON-07 · POP | Lançamento contábil detalhado no Domínio

> **Como a IA ajuda neste POP:** monta o quadro das baixas com o valor pago e a data de cada comprovante que a contadora salvou do e-CAC, e os lançamentos de honorários pela planilha de importação: `scripts/montar_lancamentos.py` confere contra o plano do cliente e o `gerar_importacao.py` da ac-dominio-operador grava o arquivo no leiaute `leiautes/CON-07-lancamentos-planilha.md`. As baixas ficam nas telas da Escrita Fiscal e da Folha (não pela planilha, para não duplicar). Importar e gravar no Domínio é da contadora.

## Passo a passo (texto do POP da Day)

> **Objetivo:** conferir o balancete, integrar e regerar as notas, dar baixa nos impostos e na folha com os dados do e-CAC e lançar os honorários no Domínio, terminando com um balancete para conferir os valores e as contas.

**Processo:** Lançamento contábil detalhado: balancete, integração das notas, baixa dos impostos e da folha e lançamento dos honorários
**Departamento:** Contábil
**Tipo:** POP (passo a passo) · **Recorrência:** Mensal
**Quando usar:** no trabalho de cada competência do cliente no Domínio; as baixas são feitas mês a mês
**Sistemas e portais:** Domínio (Contabilidade, Escrita Fiscal e Folha), Domínio Web, e-CAC (Receita Federal) e certificado digital do escritório, com procuração
**Fonte:** PDF - POP LANÇAMNTO CONTÁBIL DETALHADO.pdf · Contabilidade Estruturada, Aula 11 (Contábil)

### Orientações de uso

1. Entrar no Domínio Web e no sistema Domínio com o usuário e a senha do escritório (••••••).

---

### 1. Balancete (Contabilidade)

1. Acessar **Contabilidade** → **Relatórios** → **Balancete**.
2. Colocar a data da competência que está sendo trabalhada (no exemplo, 01/01/2025 a 31/05/2025).
3. Marcar as opções **Destacar contas sintéticas**, **Destacar linhas** e **Emitir resumo no final**.
4. Clicar em **OK**.

> O **balancete** é o resumo de todas as contas de despesas e lucros da empresa no período selecionado. O **razão** é o resumo de uma conta específica selecionada. Essas são as formas de ter uma "visão" ampla de tudo o que está sendo lançado na contabilidade do cliente.

---

### 2. Integração e regeração das notas (Escrita Fiscal)

1. No módulo **Escrita Fiscal**, acessar **Movimentos** → **Integração Contábil**.
2. Colocar a competência que está sendo trabalhada e clicar em **Gerar**.
3. Depois de gerar, acessar **Utilitários** → **Regerar** → **Lançamentos Contábeis**.
4. Colocar o período trabalhado e marcar, em **Lançamentos**, as opções **Entradas**, **Saídas** e **Serviços**.
5. Clicar em **Regerar** e depois em **Gravar**.

---

### 3. Baixa dos impostos (Escrita Fiscal e e-CAC)

Ainda na Escrita Fiscal, fazer os pagamentos das contas que entraram na integração. A baixa é feita mês a mês.

1. Acessar **Movimentos** → **Pagamento de Impostos** → **Calculados pelo Sistema**.
2. Clicar na sigla do imposto (no exemplo, **SIMPLES**) e depois em **Pagar**.
3. Confirmar no e-CAC o valor e a data corretos do pagamento:
   1. Entrar no e-CAC com o certificado digital do escritório (no documento, o da Soluconte); como há procuração, só muda o perfil de acesso.
   2. Acessar **Pagamentos e Parcelamentos** → **Consulta Comprovante de Pagamento - DARF, DAS, DAE e DJE**.
   3. Em **Tipo de Documento**, colocar **DAS** (referente ao Simples Nacional que está sendo atualizado) e, logo abaixo, o mês que está sendo trabalhado.
4. Na tela **Baixa Impostos** do Domínio, preencher **Pagamento** (data) e **Valor pago** com o que foi pago, mesmo que seja com juros de atraso.
5. Clicar em **Gerar** e depois em **Gravar**.
6. Fazer o mesmo em todos os meses e, ao finalizar, voltar ao Domínio.

---

### 4. Integração e baixas da folha (Folha)

No módulo **Folha**, fazer o mesmo passo a passo, porém com o INSS e o pró-labore.

1. Acessar **Processos** → **Integração Contábil**.
2. Colocar a data da competência que está sendo trabalhada e clicar em **Gerar**.
3. Depois de gerar o período, acessar **Processos** → **Pagamentos** para fazer as baixas de pagamento.
4. Na aba **Encargos** (no exemplo, **INSS Mensal**), fazer o mesmo caminho pelo e-CAC, trocando a opção **DAS** por **DARF**, e atualizar os valores e a data de pagamento.
5. Na aba **Folha** (no exemplo, **Empregador Mensal**), dar baixa nos valores no último dia do mês.
6. Conferir que todos os meses ficaram com as informações corretas antes de passar aos honorários.

---

### 5. Lançamento dos honorários (Contabilidade)

1. Voltar para a **Contabilidade** e acessar **Movimentos** → **Consulta e Lançamentos**.
2. Sempre clicar em **Novo**.
3. Lançar o valor **a pagar**, com a data do último dia do mês, e gravar.
4. Lançar o **pagamento** e gravar.

| Lançamento | Débito | Crédito | Valor | Exemplo de descrição |
|---|---|---|---|---|
| A pagar | conta 361 | conta 510 | valor que o cliente paga de honorário | VALOR REFERENTE A HONORARIO CONTABIL 01/2024 |
| Pagamento | conta 510 | conta 5 | valor que o cliente paga de honorário | PAGAMENTO REFERENTE A HONORARIO CONTABIL 01/2024 |

Lançar sempre o valor a pagar e depois o valor pago, para um abater o outro. Fica assim (exemplo da tela, sem o valor):

| Data | Histórico | Débito | Crédito |
|---|---|---|---|
| 31/01/2025 | VALOR REFERENTE HONORARIO CONTABIL 01/2025 | 361 | 510 |
| 15/02/2025 | PAGAMENTO REFERENTE HONORARIO CONTABIL 01/2025 | 510 | 5 |

### Pontos de atenção

- Sempre colocar as datas e os valores corretos, mesmo que seja com juros de atraso.
- Em **Consulta e Lançamentos** aparecem todos os lançamentos feitos dentro do Domínio: cuidado para não excluir nada.
- A data do lançamento a pagar dos honorários é sempre o último dia do mês.

> **Critério de conclusão:** depois de todo o passo a passo, tirar um balancete para conferir se todos os valores estão corretos e nas contas certas.

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · dados reais e senhas tarjados no PDF · Aula 11 (Contábil)
