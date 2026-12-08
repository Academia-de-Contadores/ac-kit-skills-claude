---
codigo: CON-02
titulo: "POP | Encerramento contábil (zeramento)"
departamento: Contábil
skill_executora: ac-dominio-operador
nivel: D
onda: 4
fonte_notion: 9015eecf-f008-82c3-b3d1-8182f4fc5731
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "No encerramento de cada período do cliente, depois de liberado o balancete"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: [simples, presumido, real, imune_isenta]
    condicoes: [contabil_no_dominio]
  entradas:
    - documento: "balancete do período conferido e liberado pela gestora"
      origem: escritorio
      formato: "pdf do balancete do Domínio"
      obrigatorio: true
      muda_resultado: true
    - documento: "periodicidade do cliente (mensal, trimestral ou anual) e a data de zeramento correspondente"
      origem: contadora
      formato: "modelos/zeramento-dados.exemplo.md"
      obrigatorio: true
      muda_resultado: true
    - documento: "regime e forma de apuração do IRPJ e da CSLL, definidos pela contadora"
      origem: contadora
      formato: "modelos/zeramento-dados.exemplo.md"
      obrigatorio: true
      muda_resultado: true
    - documento: "confirmação de que os lançamentos do período estão finalizados"
      origem: contadora
      formato: texto
      obrigatorio: true
      muda_resultado: false
    - documento: "histórico de zeramento do Domínio"
      origem: contadora
      formato: texto
      obrigatorio: true
      muda_resultado: false
    - documento: "informação se o cliente entrega ECD e ECF"
      origem: escritorio
      formato: "cadastro do cliente"
      obrigatorio: true
      muda_resultado: true
    - documento: "balancete depois do zeramento"
      origem: escritorio
      formato: "pdf do balancete do Domínio"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "qual a periodicidade do cliente?"
    - "ele é obrigado à ECD e à ECF?"
    - "a apuração do IRPJ e da CSLL é trimestral ou anual?"
    - "já houve zeramento neste período?"
  pare_se:
    - "balancete não liberado"
    - "lançamentos pendentes"
    - "zeramento já feito no período sem estorno"
    - "periodicidade do zeramento diferente da apuração do IRPJ e da CSLL em cliente com ECD e ECF"
    - "data fora do fim do período"
  fontes:
    - id: "contabil:ctb-012"
      sustenta: "Manual da ECD, leiaute 9: o zeramento é o lançamento de encerramento das contas de resultado (registro I200 com indicador E), e o validador confere, por data de apuração, que ele bate com o saldo antes do encerramento (registros I350 e I355)"
      vigencia: "leiaute 9, manual de jan/2026"
    - id: "contabil:ctb-014"
      sustenta: "Manual da ECF, leiaute 12: a ECF recupera da ECD os saldos das contas de resultado antes do encerramento por data de apuração (registro C350) e trabalha por período de apuração trimestral ou anual (registro K030), base da tabela de periodicidade do POP"
      vigencia: "leiaute 12, manual de 20/05/2026"
    - id: "contabil:ctb-021"
      sustenta: "solução 7584 do Domínio (ficha própria): lançamentos de contas de resultado importados pedem ajuste do zeramento com a origem Zeramento"
    - id: "contabil:ctb-006"
      sustenta: "ITG 2000 (R1), itens 31 a 36: zeramento feito por engano se corrige por estorno, com histórico que diga o motivo, a data e o lançamento de origem"
      vigencia: "R1 de dezembro de 2014"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica: os números do roteiro são lidos do balancete liberado; a IA não calcula o resultado"
  meio:
    tipo: arquivo_importacao
    caminho: "leiautes/CON-02-zeramento.md"
  preparo:
    - item: pasta_escritorio
      para: "ler os balancetes e guardar o roteiro e o pacote em Clientes/<cliente>/<AAAA-MM>/CON-02/"
    - item: cadastro_cliente
      para: "saber o regime, se o cliente entrega ECD e ECF e a periodicidade do zeramento"
    - item: dominio_aberto
      para: "a contadora rodar Utilitários > Zeramento na empresa e na data certas e tirar o balancete depois"
    - item: dado
      para: "periodicidade, apuração do IRPJ e da CSLL, data e histórico do zeramento"
      modelo: "modelos/zeramento-dados.exemplo.md"
    - item: dado
      para: "balancete do período liberado pela gestora, antes do zeramento"
      como_obter: "a contadora tira em Relatórios > Balancete no Domínio e salva em PDF na pasta do cliente"
  entrega: "roteiro de zeramento com os números lidos do balancete, sem conta feita pela IA: saldos das contas de resultado antes do zeramento, resultado do período que o balancete mostra, data a informar, histórico a selecionar e conferência do que deve ficar zerado; a execução no Domínio é da contadora, depois do ok dela"
  ato_externo: false
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "balancete depois do zeramento com as contas de resultado zeradas e o resultado no patrimônio líquido, mais print do aviso de zeramento concluído"
  reverificar_em: "2027-05-31"
  casos_de_borda:
    - "cliente que muda de regime no meio do ano"
    - "empresa aberta no ano"
    - "zeramento feito por engano"
    - "cliente do Simples sem obrigação de ECD"
    - "mês com estorno depois do fechamento"
  caso_teste: "evaluations/casos/CON-02.md"
  passa_para: "CON-03 (ECD) no fim do exercício"
  executora: ac-dominio-operador
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, meio, preparo, entrega, evidencia, reverificar_em, casos_de_borda, caso_teste, passa_para]
---

# CON-02 · POP | Encerramento contábil (zeramento)

> **Como a IA ajuda neste POP:** o zeramento não tem arquivo de importação: o leiaute `leiautes/CON-02-zeramento.md` da ac-dominio-operador está marcado com LACUNA DE FONTE e o gerador recusa. A IA lê o balancete liberado, monta o roteiro com data, histórico e saldos das contas de resultado e confere o balancete depois. Quem roda Utilitários > Zeramento no Domínio é a contadora.

## Passo a passo (texto do POP da Day)

> **Objetivo:** fazer o zeramento contábil (encerramento do exercício) no Domínio, na data da periodicidade do cliente, depois que os lançamentos estiverem finalizados e o balancete liberado.

**Processo:** Encerramento contábil: zeramento das contas no Domínio
**Departamento:** Contábil
**Tipo:** POP (passo a passo) · **Recorrência:** conforme a periodicidade do cliente (mensal, trimestral ou anual)
**Quando usar:** no encerramento de cada período do cliente, depois de liberado o balancete
**Sistemas e portais:** Domínio
**Fonte:** DOC - ENCERRAMENTO CONTÁBIL.docx · Contabilidade Estruturada, Aula 11 (Contábil)

### Orientações de uso

1. Quando os lançamentos contábeis estiverem finalizados e a gestora já tiver conferido e liberado o balancete, você pode dar sequência no zeramento.

---

### Passo a passo

1. No sistema Domínio, acessar o menu **Utilitários** → **Zeramento**.
2. No campo **Data**, informar a data do zeramento conforme a periodicidade do cliente. Exemplos:
   - **Mensal:** 31/01/2023
   - **Trimestral:** 31/03/2023, 30/06/2023, 30/09/2023 ou 31/12/2023
   - **Anual:** 31/12/2023
3. No campo **Histórico**, selecionar o histórico do zeramento (encerramento do exercício).
4. Clicar em **OK**. O sistema vai dar um aviso pedindo para começar o zeramento: clicar em **SIM**.

---

### Pontos de atenção

- Se o cliente é obrigado à entrega do SPED ECD e ECF, é de extrema importância que o zeramento contábil seja feito conforme a periodicidade de apuração do IRPJ e da CSLL:

| Apuração do IRPJ e da CSLL | Zeramento |
|---|---|
| Trimestral (Lucro Real ou Presumido) | Trimestral |
| Anual (Lucro Real com estimativa ou balanço de redução e suspensão) | Anual ou mensal |

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · Aula 11 (Contábil)
