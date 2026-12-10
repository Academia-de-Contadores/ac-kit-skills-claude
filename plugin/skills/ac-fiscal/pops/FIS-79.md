---
codigo: FIS-79
titulo: "Modelo | Relatório de planejamento tributário"
departamento: Fiscal
skill_executora: ac-fiscal
nivel: E2
onda: 2
fonte_notion: 1865eecff00882eeb5dd0199a578fabb
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "ao apresentar ao cliente o resultado do planejamento tributário: diagnóstico da situação atual, comparativo entre Simples Nacional e Lucro Presumido e conclusão; o modelo vem preenchido com um caso de exemplo (execução hidráulica, projetos hidráulicos e infoprodutos) e tem espaço para os dados da empresa, da contadora responsável e do escritório"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "dados da empresa: nome, CNPJ, atividade principal, regime atual e contadora responsável"
      origem: escritorio
      formato: "cadastro do cliente (JSON)"
      obrigatorio: true
      muda_resultado: false
    - documento: "frentes de faturamento com valor atual e projeção do próximo ano, por natureza (serviço, mercadoria, infoproduto, projeto)"
      origem: cliente
      formato: "planilha (CSV)"
      obrigatorio: true
      muda_resultado: true
    - documento: "contratos principais de obra e forma de contratação (empreitada total ou parcial)"
      origem: cliente
      formato: "contratos (PDF)"
      obrigatorio: false
      muda_resultado: true
    - documento: "DAS dos últimos 12 meses e anexo ou anexos usados"
      origem: contadora
      formato: "extrato do PGDAS-D ou relatório do Domínio"
      obrigatorio: true
      muda_resultado: true
    - documento: "folha, pró-labore e mão de obra terceirizada"
      origem: sistema
      formato: "relatório do Domínio"
      obrigatorio: false
      muda_resultado: true
    - documento: "margens e despesas por frente"
      origem: cliente
      formato: planilha
      obrigatorio: false
      muda_resultado: true
  entrevista:
    - "quais são as frentes e quanto cada uma fatura?"
    - "o contrato de obra é empreitada total (com todo o material) ou parcial?"
    - "há intenção de crescer ou de incluir materiais?"
    - "a empresa já ultrapassa ou vai ultrapassar o limite da presunção majorada?"
    - "qual o prazo para decidir o regime?"
  pare_se:
    - "faltam receitas segregadas por natureza"
    - "a caracterização da empreitada total depende de contrato que não existe (a contadora decide o enquadramento)"
    - "o cálculo do Simples não usa o RBT12 e o Fator R reais"
    - "as regras de 2026 e 2027 do aviso de legislação (presunção majorada, IRRF sobre dividendos, CBS) não foram refletidas"
    - "alguém pede promessa de economia"
  fontes:
    - id: "contabil:ctb-016"
      sustenta: "Perguntão PJ 2026: presunção do IRPJ de 8% e 32% (cap. 13, p-015 e p-019), IRPJ de 15% com adicional de 10% acima de R$ 20.000,00 por mês (cap. 13, p-023), CSLL de 9% com base de 12% e 32% (cap. 16, p-003 e p-016), PIS e Cofins cumulativos de 0,65% e 3% (cap. 22, p-031)"
      vigencia: "2026"
    - id: "fiscal:FIS-KB-043"
      sustenta: "LC 224/2025: acréscimo de 10% na presunção sobre a receita acima de R$ 5 milhões por ano, no IRPJ desde 01/01/2026 e na CSLL desde 01/04/2026"
      vigencia: "compilada, em vigor"
      observacao: "conferido com references/legislacao-vigente.md da ac-fiscal"
    - id: "fiscal:FIS-KB-045"
      sustenta: "Lei 9.430/1996: apuração trimestral do IRPJ e da CSLL e regras do Lucro Presumido e do Real"
      vigencia: "compilada, em vigor"
    - id: "fiscal:FIS-KB-046"
      sustenta: "Leis 9.718/1998, 10.637/2002 e 10.833/2003: PIS e Cofins cumulativos e não cumulativos"
      vigencia: "compiladas, em vigor"
    - id: "fiscal:FIS-KB-059"
      sustenta: "IN RFB 1.700/2017: regulamento do IRPJ e da CSLL (Lucro Real, Presumido, adições e exclusões)"
    - id: "fiscal:FIS-KB-060"
      sustenta: "IN RFB 2.121/2022: regulamento do PIS e da Cofins"
    - id: "fiscal:FIS-KB-014"
      sustenta: "Lei 15.270/2025: tributação de dividendos e IR mínimo da pessoa física (IRPFM)"
      vigencia: "desde 01/01/2026"
    - id: "fiscal:FIS-KB-001"
      sustenta: "LC 123/2006: regras do Simples Nacional e do MEI que este POP aplica"
      vigencia: "compilada, em vigor"
    - id: "fiscal:FIS-KB-112"
      sustenta: "LC 214/2025: PIS e Cofins deixam de ser cobrados em 01/01/2027 e entra a CBS; art. 509 deixa só a CSLL de 1% na retenção de PJ a PJ nos pagamentos a partir de 01/01/2027"
      vigencia: "01/01/2027"
    - id: "fiscal:FIS-KB-022"
      sustenta: "Lei 9.249/1995, art. 9º, § 2º (redação da LC 224/2025): IRRF de 17,5% sobre juros sobre capital próprio desde 01/01/2026"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/simulador_tributario.py"
    dados:
      - "dados/presumido-real-2026.json"
      - "dados/presumido-real-2027.json"
    descricao: "Lucro Presumido por frente de receita (simulador_tributario.py) comparado com o DAS informado do PGDAS-D ou do Domínio; o Simples não é calculado (tabelas dos Anexos fora da base)"
  meio:
    tipo: modelo
    caminho: "modelos/FIS-79-relatorio-planejamento.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar o relatório de planejamento e a planilha do comparativo em Clientes/<cliente>/<AAAA-MM>/FIS-79/"
    - item: cadastro_cliente
      para: "ler nome, CNPJ, atividade, regime e anexos do cliente"
    - item: dado
      para: "frentes de faturamento por natureza, com receita atual, projeção e forma de contratação"
      modelo: "modelos/FIS-79-frentes.exemplo.csv"
    - item: dado
      para: "DAS dos últimos 12 meses"
      como_obter: "extrato do PGDAS-D baixado pela contadora ou relatório do Simples do Domínio"
  entrega: "relatório de planejamento tributário em PDF no modelo do escritório, com diagnóstico das frentes, comparativo Simples x Presumido por frente e consolidado nos cenários de empreitada total e parcial, premissas, riscos, conclusão e recomendações, para a contadora conferir e assinar; o envio ao cliente só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova o texto e os valores antes de qualquer envio ao cliente"
  evidencia:
    - "PDF do relatório assinado e planilha do comparativo com premissas salvos na pasta do cliente, com a data da análise"
  reverificar_em: "2026-12-31"
  casos_de_borda:
    - "empresa com várias frentes e anexos diferentes"
    - "contrato de obra ambíguo entre empreitada total e parcial"
    - "empresa que passa de R$ 5 milhões no Presumido"
    - "infoprodutos com possível estrutura societária à parte"
    - "receita que muda de natureza no ano seguinte"
  caso_teste: "evaluations/casos/FIS-79.md"
  passa_para: "FIS-10 (se envolver adequação ao Simples 2027), FIS-74, FIS-75 ou FIS-77 (consulta de regras) e a migração de regime pela contadora"
  executora: ac-fiscal
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, gate_humano, evidencia, reverificar_em, casos_de_borda, caso_teste, passa_para]
---

# FIS-79 · Modelo | Relatório de planejamento tributário

> **Atualização de legislação (30/11/2026)**
>
> Incluir no relatório de planejamento: LC 224/2025 (presunção +10% acima de R$ 5 milhões no Lucro Presumido; IRPJ 01/01/2026, CSLL 01/04/2026), Lei 15.270/2025 (IRRF de 10% sobre dividendos acima de R$ 50 mil/mês e IRPFM) e, para 2027, CBS no lugar de PIS/Cofins (referência de 11,3% do TCU, pendente do Senado) e a opção do Simples pelo regime regular de IBS/CBS.
>
> - Incluir também no relatório: **JCP (atualizado em 10/12/2026):** o IRRF sobre juros sobre capital próprio é de **17,5%** desde 01/01/2026 (Lei 9.249/1995, art. 9º, § 2º, com a LC 224/2025; `fiscal:FIS-KB-022`). O simulador_tributario.py calcula com `jcp`.
> - **Tabela de 2027 (10/12/2026):** o simulador_tributario.py usa `dados/presumido-real-2027.json` para períodos de 2027: calcula IRPJ e CSLL, deixa CBS e IBS fora da conta (LACUNA DE FONTE OFICIAL até a resolução do Senado) e suspende a comparação com o Simples.
>
> Base: `references/legislacao-vigente.md` desta skill.

> **Como a IA ajuda neste POP:** a IA separa as receitas por frente, roda o simulador_tributario.py no Lucro Presumido (empreitada total e parcial quando couber) e compara com o DAS real informado; preenche o relatório com diagnóstico, premissas, riscos e conclusão marcada como ESTIMATIVA. O enquadramento da empreitada e a recomendação final ficam com a contadora; nada de promessa de economia.

## Passo a passo (texto do POP da Day)

> **Objetivo:** analisar a estrutura tributária atual da empresa, identificar riscos, oportunidades de economia fiscal e pontos de ajuste e apresentar os cenários legais possíveis para reduzir a carga tributária, com conformidade fiscal e sustentabilidade do negócio.

### Informações do processo

- **Processo:** Relatório de planejamento tributário para o cliente (modelo)
- **Departamento:** Fiscal
- **Tipo:** Modelo de documento · **Recorrência:** Por demanda
- **Quando usar:** ao apresentar ao cliente o resultado do planejamento tributário: diagnóstico da situação atual, comparativo entre Simples Nacional e Lucro Presumido e conclusão; o modelo vem preenchido com um caso de exemplo (execução hidráulica, projetos hidráulicos e infoprodutos) e tem espaço para os dados da empresa, da contadora responsável e do escritório
- **Sistemas e portais:** o modelo não cita sistemas
- **Fonte:** DOC - MODELO DE RELATÓRIO DE PLANEJAMENTO TRIBUTÁRIO.docx · Contabilidade Estruturada, Aula 15 (Fiscal parte 4)

---

### Modelo

*(logo do escritório)*

#### PLANEJAMENTO TRIBUTÁRIO

**Empresa:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**CNPJ:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Atividade principal:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Regime atual:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Contadora Responsável:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Data:** \_\_/\_\_/\_\_\_\_

Este relatório tem caráter consultivo e estratégico, elaborado com base nas informações fornecidas pela empresa até a presente data.

#### OBJETIVO DO PLANEJAMENTO

O presente relatório tem como objetivo **analisar a estrutura tributária atual da empresa**, identificar **riscos, oportunidades de economia fiscal e pontos de ajuste**, bem como **apresentar cenários legais possíveis** visando **redução de carga tributária, conformidade fiscal e sustentabilidade do negócio**.

#### DIAGNÓSTICO DA SITUAÇÃO ATUAL

Com base nas informações prestadas pela administração, foi realizada análise preliminar da **estrutura operacional, das frentes de faturamento e da forma de emissão fiscal atualmente adotada pela empresa**, com o objetivo de identificar riscos, pontos de atenção e oportunidades de reorganização tributária.

**1. Estrutura de Atividades da Empresa**

A empresa atualmente atua em **três frentes principais de negócio**, com características operacionais e tributárias distintas:

**1.1 Execução Hidráulica Residencial**

A empresa presta serviços de **execução hidráulica de casas**, envolvendo:

- Mão de obra especializada (encanadores)
- Gestão da execução das obras
- Contratos fechados por unidade (casa)

Atualmente, essa frente opera majoritariamente **com prestação de serviços**, sem fornecimento de materiais, gerando faturamento aproximado de **R\$ 500.000,00 anuais**.

A partir do próximo exercício, observa-se a **intenção de inclusão de materiais no orçamento**, caracterizando a venda de um **combo de mão de obra + material**, o que pode elevar o faturamento dessa frente para aproximadamente **R\$ 1.000.000,00 anuais**.

Ressalta-se que:

- Não há intenção estratégica de escalar essa atividade
- A empresa atende atualmente apenas dois clientes nessa frente
- Toda a mão de obra é **terceirizada via pessoas jurídicas**
- A operação possui **baixo volume, porém ticket médio elevado**

**Ponto de atenção:** A inclusão de materiais altera substancialmente a **natureza da operação**, podendo gerar impactos relevantes na **classificação da atividade, incidência tributária, obrigações acessórias e margens**, especialmente sob a ótica da reforma tributária.

**1.2 Projetos Hidráulicos Residenciais**

A segunda frente refere-se à **elaboração de projetos hidráulicos para residências**, caracterizada como prestação de serviços técnicos especializados.

- Faturamento atual aproximado: **R\$ 500.000,00 anuais**
- Projeção para o próximo ano: **R\$ 700.000,00**
- Operação também estruturada com **mão de obra terceirizada (PJ)**, contratada por projeto
- Ausência de intenção de expansão significativa além do patamar projetado

**Característica relevante:** Trata-se de uma atividade com **perfil técnico, previsível e estável**, com menor risco operacional, porém que exige atenção quanto ao correto enquadramento fiscal e à segregação adequada das receitas em relação às demais frentes.

**1.3 Infoprodutos**

A empresa está retomando a operação de **venda de infoprodutos**, com planejamento inicial de faturamento anual em torno de **R\$ 500.000,00**, podendo atingir **até R\$ 1.000.000,00**, a depender de estratégias comerciais específicas (como participação em campanhas sazonais, a exemplo da Black Friday).

Diferentemente das demais frentes:

- Não há dependência direta de mão de obra operacional
- Possui alto potencial de escalabilidade
- Apresenta **natureza digital**, com impactos tributários próprios
- Pode demandar **estrutura societária e fiscal distinta**, a depender do crescimento

**Ponto estratégico:** Essa é a frente com **maior potencial de crescimento e otimização tributária**, desde que adequadamente segregada e planejada.

**Diagnóstico Consolidado**

Com base na análise realizada, conclui-se que:

- A empresa possui **múltiplas frentes com naturezas tributárias distintas**, atualmente concentradas sob uma mesma estrutura
- Há **mudança relevante no perfil da operação** (inclusão de materiais e crescimento de infoprodutos)
- A forma de emissão fiscal está em processo de amadurecimento, saindo de um modelo pouco estruturado para um modelo mais aderente à legislação
- Existe **potencial significativo de reorganização tributária**, tanto para mitigação de riscos quanto para otimização de carga tributária futura
- A ausência de segregação adequada pode gerar **ineficiências fiscais, aumento de risco e perda de margem**, especialmente no cenário pós-reforma

#### COMPARATIVO FISCAL

Considerando o cenário projetado para o próximo exercício, no qual a empresa apresentará receita anual estimada de R\$ 1.000.000,00, sendo:

- R\$ 500.000,00 provenientes de prestação de serviços
- R\$ 500.000,00 provenientes de operações com fornecimento de materiais (comércio)

faz-se necessário, antes da apuração dos tributos, analisar a natureza jurídica da receita de serviços, especialmente no que se refere à caracterização dos contratos firmados.

Isso porque, no regime do Lucro Presumido, a base de cálculo do IRPJ e da CSLL varia de acordo com o enquadramento da atividade, podendo resultar em diferenças relevantes de carga tributária.

**Enquadramento Legal Aplicável**

No âmbito da construção civil e serviços correlatos, a legislação e o entendimento consolidado da Receita Federal distinguem:

**Contrato de Empreitada Total**

Caracteriza-se quando:

- O contratado **assume a execução integral da obra ou serviço**
- Há **fornecimento de todos os materiais indispensáveis à execução**
- O resultado é entregue de forma completa ao contratante

**Base de presunção aplicável:**

- **IRPJ:** 8% sobre a receita bruta
- **CSLL:** 12% sobre a receita bruta

Este enquadramento é **mais favorável do ponto de vista tributário**, porém **exige comprovação material e documental**, especialmente:

- Contrato bem redigido
- Discriminação clara do fornecimento integral dos insumos
- Coerência entre operação, faturamento e notas fiscais

**Análise Comparativa de Carga Tributária**

| Receitas - segregação | Faturamento acumulado | Simples Nacional | Lucro Presumido | Diferença tributária |
| --- | --- | --- | --- | --- |
| Obra prestação de serviços | R\$ 500.000,00 | R\$ 46.900,00 | R\$ 54.650,00 | -R\$ 7.750,00 |
| Materiais - revenda de mercadorias | R\$ 500.000,00 | R\$ 42.400,00 | R\$ 29.650,00 | R\$ 12.750,00 |
| **Totais** |  | **R\$ 89.300,00** | **R\$ 84.300,00** | **R\$ 5.000,00** |

**Simples Nacional x Lucro Presumido**

*(Considerando Empreitada Total)*

Considerando o cenário projetado de **segregação das receitas**, com enquadramento da atividade de execução hidráulica como **empreitada total**, foi realizado o comparativo da carga tributária entre os regimes do **Simples Nacional** e do **Lucro Presumido**.

Com base nas premissas adotadas, apurou-se o seguinte resultado consolidado:

- **Carga tributária estimada no Simples Nacional: R\$ 89.300,00**
- **Carga tributária estimada no Lucro Presumido: R\$ 84.300,00**
- **Diferença tributária apurada: R\$ 5.000,00 a menor no Lucro Presumido**

**Interpretação Técnica do Resultado**

Os números indicam que, **mantidas as condições de enquadramento como empreitada total**, o regime do **Lucro Presumido apresenta uma economia tributária aproximada de R\$ 5.000,00** em relação ao Simples Nacional, no período analisado.

Essa vantagem decorre principalmente:

- Da aplicação das **bases de presunção reduzidas** para IRPJ (8%) e CSLL (12%)
- Da correta caracterização da atividade como **empreitada com fornecimento integral de materiais**
- Da segregação adequada das receitas entre serviços e operações com material

**Outros Serviços / Empreitada Parcial / Subempreitada**

Enquadram-se nesta categoria os casos em que:

- Há **prestação de serviços sem fornecimento integral de materiais**
- O fornecimento de insumos é **parcial**
- O serviço caracteriza-se como mão de obra, gestão ou execução específica
- Atua como subempreiteiro ou prestador técnico

**Base de presunção aplicável:**

- **IRPJ:** 32% sobre a receita bruta
- **CSLL:** 32% sobre a receita bruta

Esse é o **enquadramento padrão da Receita Federal** quando não há comprovação inequívoca da empreitada total.

**Simples Nacional x Lucro Presumido**

| Receitas - segregação | Faturamento acumulado | Simples Nacional | Lucro Presumido | Diferença tributária |
| --- | --- | --- | --- | --- |
| Obra prestação de serviços | R\$ 500.000,00 | R\$ 46.900,00 | R\$ 73.650,00 | -R\$ 26.750,00 |
| Materiais - revenda de mercadorias | R\$ 500.000,00 | R\$ 42.400,00 | R\$ 29.650,00 | R\$ 12.750,00 |
| **Totais** |  | **R\$ 89.300,00** | **R\$ 103.300,00** | **-R\$ 14.000,00** |

*(Considerando Empreitada Parcial)*

Considerando o cenário de **segregação das receitas**, com enquadramento da atividade de execução hidráulica como **empreitada parcial / prestação de serviços**, foi realizado o comparativo da carga tributária entre os regimes do **Simples Nacional** e do **Lucro Presumido**.

Com base nas premissas adotadas, apurou-se o seguinte resultado consolidado:

- **Carga tributária estimada no Simples Nacional: R\$ 89.300,00**
- **Carga tributária estimada no Lucro Presumido: R\$ 103.300,00**
- **Diferença tributária apurada: R\$ 14.000,00 a maior no Lucro Presumido**

**Interpretação Técnica do Resultado**

Os números demonstram que, **no cenário de empreitada parcial**, o regime do **Lucro Presumido torna-se mais oneroso**, apresentando um custo tributário aproximadamente **R\$ 14.000,00 superior** ao Simples Nacional no período analisado.

Esse aumento decorre principalmente:

- Da aplicação da **base de presunção de 32%** para IRPJ e CSLL
- Da caracterização da atividade como **prestação de serviços**, sem fornecimento integral de materiais
- Da consequente elevação da base tributável no Lucro Presumido

#### ANÁLISE GERAL DOS FATURAMENTOS SOMADOS

Com base nas projeções de faturamento e na segregação das receitas por natureza da atividade, foi realizada a análise comparativa da carga tributária entre os regimes do **Simples Nacional** e do **Lucro Presumido**, considerando as seguintes frentes de atuação da empresa:

- Obras de construção civil
- Revenda de materiais
- Projetos hidráulicos
- Venda de infoprodutos

| Receitas - segregação | Faturamento acumulado | Simples Nacional | Lucro Presumido | Dif. tributária |
| --- | --- | --- | --- | --- |
| Obras | R\$ 500.000,00 | R\$ 46.900,00 | R\$ 54.650,00 | -R\$ 7.750,00 |
| Revenda de materiais | R\$ 500.000,00 | R\$ 42.400,00 | R\$ 29.650,00 | R\$ 12.750,00 |
| Projetos hidráulicos | R\$ 700.000,00 | R\$ 72.800,00 | R\$ 112.710,00 | -R\$ 39.910,00 |
| Infoprodutos | R\$ 500.000,00 | R\$ 52.150,00 | R\$ 11.400,00 | R\$ 40.750,00 |
| **Totais** |  | **R\$ 214.250,00** | **R\$ 208.410,00** | **R\$ 5.840,00** |

**Análise por Natureza de Receita**

**Obras de Construção Civil**

No caso das obras, observa-se que o Simples Nacional apresenta menor carga tributária em relação ao Lucro Presumido, gerando uma diferença negativa de R\$ 7.750,00 quando comparado ao regime presumido.

Esse resultado decorre da forma como a atividade é tributada no Simples, especialmente quando não há completa otimização via enquadramento como empreitada total ou quando há limitação prática na estruturação contratual.

**Revenda de Materiais**

Para a atividade de revenda de mercadorias, o Lucro Presumido mostra-se significativamente mais vantajoso, com economia tributária estimada em R\$ 12.750,00 frente ao Simples Nacional.

Esse comportamento é esperado, uma vez que:

- O Lucro Presumido aplica presunção reduzida para comércio
- O Simples Nacional, mesmo no Anexo I, tende a apresentar alíquotas efetivas mais elevadas conforme o faturamento cresce

**Projetos Hidráulicos**

A atividade de projetos hidráulicos, caracterizada como prestação de serviços técnicos, apresenta o maior impacto negativo no Lucro Presumido, com diferença de R\$ 39.910,00 a maior em relação ao Simples Nacional.

Isso ocorre porque:

- No Lucro Presumido, aplica-se base de presunção de 32% para IRPJ e CSLL
- Soma-se a isso a incidência integral de PIS e COFINS
- No Simples Nacional, apesar da alíquota elevada (Anexo IV), ainda assim o regime se mostra mais eficiente para esse tipo específico de serviço

**Infoprodutos**

Já na venda de infoprodutos, o cenário se inverte de forma expressiva.

O Lucro Presumido apresenta economia tributária de R\$ 40.750,00, tornando-se muito mais vantajoso que o Simples Nacional. Esse resultado está associado:

- À natureza da receita (cessão/licenciamento de conteúdo digital)
- À presunção reduzida aplicada
- À ausência de encargos típicos da folha de pagamento
- À melhor eficiência do regime presumido para receitas escaláveis

**Análise Consolidada do Resultado**

Ao consolidar todas as frentes de faturamento, verifica-se que:

- Carga tributária total no Simples Nacional: R\$ 214.250,00
- Carga tributária total no Lucro Presumido: R\$ 208.410,00
- Economia tributária global no Lucro Presumido: R\$ 5.840,00

Embora o Lucro Presumido apresente vantagem financeira global, observa-se que essa economia é marginal, sendo fortemente influenciada pela composição das receitas.

**Conclusão Técnica e Estratégica**

Após a análise detalhada das atividades exercidas pela empresa, da segregação das receitas por natureza (revenda de mercadorias, obras de construção civil, projetos hidráulicos e venda de infoprodutos) e da simulação comparativa entre os regimes do Simples Nacional e do Lucro Presumido, conclui-se que a decisão pelo regime tributário não deve ser pautada exclusivamente pela economia global apurada, mas sim por uma avaliação estratégica, jurídica e operacional do negócio.

Embora o comparativo consolidado indique diferença tributária relativamente pequena entre os regimes, observa-se que:

- **O Lucro Presumido apresenta vantagens relevantes em atividades específicas, como:**
  - Revenda de mercadorias
  - Venda de infoprodutos
- **Por outro lado, o Simples Nacional mostra-se mais favorável para:**
  - Projetos hidráulicos
  - Determinadas operações de serviços, especialmente quando não caracterizadas como empreitada total

Adicionalmente, o Lucro Presumido exige:

- Maior rigor documental
- Correta caracterização contratual das atividades
- Segregação efetiva das receitas
- Maior disciplina na emissão de notas fiscais e controles contábeis

Diante do cenário de crescimento moderado, diversificação de atividades e necessidade de maior organização fiscal, recomenda-se que qualquer migração de regime seja acompanhada de:

- Revisão contratual das operações de obra
- Padronização dos modelos de faturamento
- Ajustes cadastrais e fiscais
- Monitoramento contínuo **da margem e da carga tributária efetiva**

#### CONSIDERAÇÕES FINAIS E AGRADECIMENTO

Agradecemos a confiança depositada para a realização deste planejamento tributário.

Este relatório foi elaborado com base nas informações fornecidas até a presente data e tem como objetivo oferecer clareza, segurança e direcionamento estratégico, sempre respeitando a legislação vigente.

Permanecemos à disposição para encerramento de dúvidas, ajustes no planejamento, acompanhamento da implementação das recomendações ou revisões futuras que se façam necessárias.

Conte conosco para apoiar sua empresa na tomada de decisões fiscais mais seguras, estratégicas e alinhadas ao crescimento sustentável do negócio.

Atenciosamente,

**Nome Contadora**

*Nome Escritório*

---

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · Aula 15 (Fiscal parte 4)
