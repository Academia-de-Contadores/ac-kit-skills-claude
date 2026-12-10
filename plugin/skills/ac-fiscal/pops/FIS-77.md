---
codigo: FIS-77
titulo: "Guia | Simples Nacional"
departamento: Fiscal
skill_executora: ac-fiscal
nivel: E0
onda: 2
fonte_notion: c8a5eecff0088386b963012aa8bf1a11
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "para consultar regras, tabelas e procedimentos do Simples Nacional: opção, limites, vedações, exclusão, anexos, alíquota efetiva, DAS no PGDAS, CST, CSOSN e CFOP, substituição tributária, ISS, fator \"r\", distribuição de lucros, Defis e parcelamento"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: [simples]
    condicoes: []
  entradas:
    - documento: "pergunta ou caso concreto do cliente do Simples (opção, limite, vedação, exclusão, anexo, alíquota efetiva, DAS, Fator R, ST, ISS, distribuição de lucros, parcelamento)"
      origem: cliente
      formato: "mensagem (texto)"
      obrigatorio: true
      muda_resultado: true
    - documento: "CNPJ, CNAE e anexo atual"
      origem: escritorio
      formato: "cadastro do cliente (JSON)"
      obrigatorio: true
      muda_resultado: true
    - documento: "receita bruta acumulada dos últimos 12 meses (RBT12) e do ano"
      origem: sistema
      formato: "relatório do Simples do Domínio"
      obrigatorio: false
      muda_resultado: true
    - documento: "folha dos 12 meses, quando for Fator R"
      origem: sistema
      formato: "relatório do Domínio"
      obrigatorio: false
      muda_resultado: true
    - documento: "ano-base da consulta"
      origem: contadora
      formato: AAAA
      obrigatorio: true
      muda_resultado: true
  entrevista:
    - "qual a dúvida e o ano de referência?"
    - "a empresa está no Simples desde quando e em qual anexo?"
    - "há atividade sujeita a Fator R, ST ou ISS retido?"
    - "a pergunta envolve a mudança de 2027 (IBS e CBS no DAS, Defis no PGDAS-D)?"
  pare_se:
    - "o guia é material de 2024 e há aviso de legislação no topo (opções para 2027, Defis que vai para o PGDAS-D, teto do MEI, dividendos) que precisa ser conferido"
    - "a pergunta é decisão de regime (usar o diagnóstico FIS-10)"
    - "a classificação final de CNAE, anexo, CFOP, CSOSN ou NCM fica com a contadora"
    - "a tese sobre retenção em dividendos no Simples é controversa"
    - "cliente que entra no Simples em 01/01/2027 (de fora do regime, optante só em parte de 2026 ou ex-MEI) sem conferência do módulo Receitas Anteriores à Opção do PGDAS-D (prazos 20/12/2026 e 20/01/2027)"
    - "pergunta sobre alíquota da 6ª faixa, juros e multas na receita bruta ou Anexos de 2027: ler o texto da Res. CGSN 196/2026 antes de responder"
  fontes:
    - id: "fiscal:FIS-KB-001"
      sustenta: "LC 123/2006: regras do Simples Nacional e do MEI que este POP aplica"
      vigencia: "compilada, em vigor"
    - id: "fiscal:FIS-KB-002"
      sustenta: "Resolução CGSN 140/2018: regulamento do Simples Nacional (apuração, declaração, parcelamento)"
      vigencia: multivigente
    - id: "fiscal:FIS-KB-004"
      sustenta: "Perguntão do Simples Nacional e do MEI: interpretação oficial das regras do regime"
      observacao: "o Perguntão do MEI está desatualizado frente à LC 238/2026"
    - id: "fiscal:FIS-KB-151"
      sustenta: "Res. CGSN 196/2026: fim do regime de caixa (receita reconhecida na emissão do documento fiscal em 2027), valores a receber em 31/12/2026 na apuração de 12/2026 (art. 144-C), Defis de 2026 até 31/03/2027 pelo PGDAS-D 2018 (art. 144-F), juros e multas na receita bruta, novos Anexos I a V e Fator r de 28% mantido"
      vigencia: "DOU 24/11/2026; efeitos em 01/01/2027"
    - id: "fiscal:FIS-KB-152"
      sustenta: "roteiro do módulo Receitas Anteriores à Opção do PGDAS-D: quem preenche, prazos de 20/12/2026 e 20/01/2027 e uso dos valores pré-preenchidos sem revisão"
    - id: "softwares:SN-03"
      sustenta: "PGDAS-D nos PA 11/2026 e 12/2026: FS12 em todas as atividades e fim da escolha entre caixa e competência"
    - id: "fiscal:FIS-KB-015"
      sustenta: "CNAE oficial do IBGE (seções, classes e subclasses) para conferir o código e a descrição"
    - id: "fiscal:FIS-KB-023"
      sustenta: "Resolução CGSN 140/2018, Anexos VI e VII: CNAE impeditivos e ambíguos no Simples"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/fator_r.py"
    dados:
      - "dados/simples-fator-r-2026.json"
      - "dados/simples-fator-r-2027.json"
    descricao: "Fator r e anexo III ou V (fator_r.py); alíquota efetiva e DAS não são calculados (tabelas dos Anexos fora da base: LACUNA DE FONTE OFICIAL)"
  meio:
    tipo: modelo
    caminho: "modelos/resposta-consultiva-guia.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar a resposta consultiva em Clientes/<cliente>/<AAAA-MM>/FIS-77/"
    - item: cadastro_cliente
      para: "ler CNAE, anexos e se o cliente tem Fator r"
    - item: dado
      para: "pergunta do cliente como chegou, com ano-base"
      modelo: "modelos/consulta-cliente.exemplo.md"
    - item: dado
      para: "RBT12 e folha de 12 meses, quando a pergunta for de Fator r"
      modelo: "modelos/FIS-32-fechamento.exemplo.json"
      obrigatorio: false
  entrega: "resposta consultiva pronta para a contadora conferir: capítulo do guia aplicável, regra vigente conferida na norma, quadro de cálculo com as premissas (alíquota efetiva, Fator R ou DAS, quando houver) e lista do que ainda falta; o envio ao cliente só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova o texto e os valores antes de qualquer envio ao cliente"
  evidencia:
    - "resposta salva na pasta do cliente com o capítulo do guia, a norma conferida e a data da consulta"
  reverificar_em: "2027-01-20"
  casos_de_borda:
    - "empresa perto do sublimite"
    - "exclusão do Simples com prazo de regularização"
    - "atividade que muda de anexo pelo Fator R"
    - "opção pelo regime regular de IBS e CBS"
    - "virada de 2026 para 2027"
    - "cliente no regime de caixa em 2026 com valores a receber em 31/12/2026"
    - "ex-MEI que entra no Simples em 01/01/2027"
  caso_teste: "evaluations/casos/FIS-77.md"
  passa_para: "FIS-10 (diagnóstico de adequação ao Simples 2027), FIS-32 (Fator R) e FIS-36 ou FIS-37 (apuração mensal)"
  executora: ac-fiscal
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, gate_humano, evidencia, casos_de_borda, caso_teste, passa_para]
---

# FIS-77 · Guia | Simples Nacional

> **Atualização de legislação (30/11/2026)**
>
> - **Opção para 2027 (Res. CGSN 194/2026):** opção pelo Simples até 15/10/2026; opção pelo regime regular de IBS/CBS (1º semestre de 2027) até 30/10/2026; **cancelamento de 03/11 a 20/12/2026**; nova janela para o 2º semestre de 2027 de **01/03 a 31/03/2027**.
> - **Res. CGSN 190/2026 (a partir de 01/01/2027):** IBS e CBS dentro do DAS (ou fora, para quem optou pelo regime regular); **a Defis deixa de existir** e vai para o PGDAS-D (uma vez por ano, de janeiro a março) a partir do ano-calendário 2027; sublimite de R$ 3,6 milhões vale também para o IBS.
> - **Res. CGSN 196/2026 (DOU 24/11/2026, atualizado em 10/12/2026):** a **Defis do ano-calendário 2026 ainda é entregue até 31/03/2027**, pelo PGDAS-D 2018 (art. 144-F). O regime de caixa acaba: em 2027 a receita entra pela emissão do documento fiscal, e quem estava no caixa inclui na apuração de **12/2026** os valores não recebidos até 31/12/2026, inclusive parcelas a vencer (art. 144-C). Juros e multas cobrados na operação compõem a receita bruta; novos Anexos I a V desde 01/01/2027 (`fiscal:FIS-KB-151`). O capítulo 8 abaixo vale só até 2026.
> - **Módulo Receitas Anteriores à Opção (PGDAS-D):** quem entra no Simples em 01/01/2027 e em 2026 não era optante, foi só parte do ano ou saiu do Simei confere a receita e a folha pré-preenchidas até **20/12/2026** (dez/2025 a nov/2026) e até **20/01/2027** (dez/2026). Sem revisão valem os valores pré-preenchidos, que também dão a alíquota efetiva das notas (`fiscal:FIS-KB-152`).
> - **MEI (LC 238/2026):** teto de R$ 110 mil em 2027 e R$ 140 mil em 2028, até 2 empregados.
> - **Fator R:** igual ou superior a 28%, mantido nos Anexos de 2027 (Res. CGSN 196/2026).
> - **Dividendos (Lei 15.270/2025):** a Receita entende que a retenção de 10% acima de R$ 50 mil/mês vale também para o Simples; há tese contrária. Conferir antes de orientar o cliente.
> - **NFS-e:** desde 01/11/2026 o Simples emite só pelo Emissor Nacional.
>
> Base: `references/legislacao-vigente.md` desta skill.

> **Como a IA ajuda neste POP:** a IA acha o capítulo do guia, confere a regra na LC 123 e na Resolução CGSN 140, calcula o Fator r com o fator_r.py quando a pergunta pede e preenche a resposta consultiva. Alíquota efetiva e DAS não são calculados (tabelas dos Anexos fora da base); decisão de regime vai para o FIS-10; o envio só com o ok da contadora.

## Passo a passo (texto do POP da Day)

> **Objetivo:** consultar num só material as regras e os procedimentos do Simples Nacional usados no dia a dia do Fiscal, da opção pelo regime à apuração do DAS, à Defis e ao parcelamento.

### Informações do processo

- **Processo:** Guia completo do Simples Nacional (material de consulta)
- **Departamento:** Fiscal
- **Tipo:** Guia (manual ou guia) · **Recorrência:** Por demanda (consulta)
- **Quando usar:** para consultar regras, tabelas e procedimentos do Simples Nacional: opção, limites, vedações, exclusão, anexos, alíquota efetiva, DAS no PGDAS, CST, CSOSN e CFOP, substituição tributária, ISS, fator "r", distribuição de lucros, Defis e parcelamento
- **Sistemas e portais:** Portal do Simples Nacional, e-CAC, PGDAS, DTE-SN e portais da SEFAZ e das prefeituras (busca de XML)
- **Fonte:** PDF - GUIA COMPLETO SIMPLES NACIONAL.pdf · Contabilidade Estruturada, Aula 03 (Manuais fiscais e tributários)

### O que tem no guia

O guia da Soluconte tem 154 páginas e 32 capítulos. Abaixo estão o sumário do próprio guia, capítulo por capítulo, e uma ou duas frases de cada um, com as palavras do guia.

> O conteúdo completo está na versão em PDF.

---

### 1. Simples Nacional

**Seções:** Qual é a abrangência da LC 123? · Competência regulamentadora

O Simples Nacional é o nome abreviado do "Regime Especial Unificado de Arrecadação de Tributos e Contribuições devidos pelas Microempresas e Empresas de Pequeno Porte". Trata-se de um regime tributário diferenciado, simplificado e favorecido, previsto pela Lei Complementar nº 123, de 2006, aplicável às microempresas e às empresas de pequeno porte desde 01/07/2007.

---

### 2. Tributos abrangidos pelo recolhimento unificado do Simples Nacional

O Simples Nacional implica o recolhimento mensal, mediante documento único de arrecadação, de IRPJ, IPI, CSLL, COFINS, PIS/Pasep, CPP, ICMS e ISS. O recolhimento pelo Simples Nacional não exclui a incidência de outros tributos, como IOF, II, IE e ITR, que devem ser recolhidos separadamente.

---

### 3. Como acessar o Simples Nacional

O acesso aos serviços do Simples Nacional pode ser feito de duas maneiras: usando um código de acesso ou um certificado digital. Também é possível fazer uma procuração RFB para que outra pessoa, que possua certificado digital, realize os serviços do Portal do Simples em nome da empresa.

---

### 4. O que é DTE-SN?

O Domicílio Tributário Eletrônico do Simples Nacional (DTE-SN) é a ferramenta do Portal do Simples Nacional pela qual as ME e EPP recebem intimações, notificações e avisos dos órgãos federais, estaduais e municipais. O DTE-SN não é uma escolha facultativa do contribuinte, mas uma obrigação decorrente da adesão ao Simples Nacional.

---

### 5. Limite de Receita Bruta

Para ser uma ME ou EPP, o contribuinte precisa cumprir dois tipos de requisitos: quanto à natureza jurídica (sociedade empresária, sociedade simples, empresa individual de responsabilidade limitada ou empresário individual) e quanto à receita bruta, observando o limite máximo anual estabelecido em lei.

---

### 6. Procedimento para opção pelo Simples Nacional

**Seções:** Prazo para a empresa formalizar a opção pelo Simples Nacional · Empresas ativas · Empresas em início de atividade · Solicitação de cancelamento de opção · Empresa já optante pelo Simples Nacional, precisa solicitar anualmente a opção?

A empresa deve estar enquadrada na definição de microempresa ou de empresa de pequeno porte, conforme a Lei Complementar nº 123/2006, e cumprir os requisitos previstos na legislação, como não ter débitos tributários e não estar impedida de optar pelo regime.

---

### 7. Receita de enquadramentos no Simples Nacional

**Seções:** RBA (Receita Bruta Acumulada) · RBT (Receita Bruta Tributada) · Receita Bruta Proporcional · Adicional de 20% no Simples Nacional · O limite de receita bruta anual, para fins de opção e permanência no Simples Nacional · Para fins de opção · Para fins de permanência · Limite de vendas e serviços para o exterior

A RBA representa a soma total das receitas ao longo do ano, de janeiro até o mês de apuração, e é fundamental para determinar se a empresa superou os limites estabelecidos: R\$ 4.800.000,00 no âmbito federal e R\$ 3.600.000,00 nas esferas estadual e municipal.

---

### 8. Regime de Caixa x Regime de Competência

**Seções:** Posso alterar do regime de caixa para o de competência no decorrer do ano?

As ME e as EPP podem optar, anualmente, pelo regime de reconhecimento de suas receitas, adotando o regime de caixa (receita recebida) ou o regime de competência (receita auferida). A opção é irretratável para o ano-calendário a que se refere. (Vale até o ano-calendário 2026: a partir de 2027 o regime de caixa acaba e a receita é reconhecida na emissão do documento fiscal; os valores a receber em 31/12/2026 entram na apuração de 12/2026, Res. CGSN 196/2026; atualizado em 10/12/2026.)

---

### 9. Análise dos Sócios

A natureza empresária da empresa é um assunto do departamento de registro, porém serve para saber como proceder em relação ao sócio dentro do fiscal e do contábil. O capítulo apresenta os tipos de sociedade, começando pela sociedade limitada (LTDA) e pela sociedade simples.

---

### 10. Vedações ao ingresso no Simples Nacional

São 26 vedações, elencadas no artigo 15 da Resolução CGSN 140. O guia destaca as mais importantes, por serem as que mais aparecem no dia a dia do contador.

---

### 11. Exclusão do Simples Nacional

**Seções:** Motivos de exclusão do Simples Nacional

A empresa pode ser excluída do Simples Nacional. Geralmente, a exclusão acontece quando há débitos ou pendências cadastrais da empresa, com a Receita Federal ou com os Estados e Municípios, e normalmente no final do ano, com prazo de regularização; há também exclusões de ofício, que em alguns casos impedem nova opção por 3 a 10 anos.

---

### 12. Anexos impeditivos do Simples Nacional

Os CNAEs impeditivos para o Simples Nacional são aqueles que, pela natureza da atividade, não são permitidos a optar por esse regime tributário. A lista é extensa e está na legislação específica do regime.

---

### 13. Classificação das atividades por anexos no Simples Nacional

**Seções:** Classificação Anexo I · Classificação Anexo II · Classificação Anexo III · Solução de consulta sobre o anexo · Classificação Anexo IV · Retenção de INSS · Classificação Anexo V

No Simples Nacional, as atividades comerciais e de serviços são categorizadas em diferentes anexos da Resolução CGSN nº 140, de 22 de maio de 2018, uma distinção feita para promover a equidade tributária e refletir as diferentes margens de lucratividade das atividades.

---

### 14. Procedimento de busca de XML

**Seções:** XML – NF-e/NFC-e · XML – NFS-e/NFSA-e

O processo de busca por arquivos XML tem evoluído com a automação de diversos softwares; no entanto, é fundamental compreender onde esses programas realizam a busca e como executá-la manualmente quando necessário. Para NF-e e NFC-e, o caminho é o portal da SEFAZ de cada estado.

---

### 15. Cálculo de alíquota efetiva

**Seções:** Alíquota efetiva para o primeiro mês de faturamento · Alíquota efetiva para os próximos 11 meses · O que não compõe base de cálculo · Gorjetas para base de cálculo

A alíquota efetiva do Simples Nacional é calculada com base na receita bruta acumulada nos últimos 12 meses e varia de acordo com a faixa de faturamento e o anexo em que a empresa se enquadra. Não é um valor fixo, mas um percentual que aumenta progressivamente com a receita.

---

### 16. Análise de cálculo do DAS

**Seções:** Análise para empresas de ISS · Retificação de declaração e diferença a pagar

Para calcular o DAS ou qualquer imposto, o primeiro passo é buscar os XMLs das notas, de entrada e de saída. Mesmo sem aproveitamento do imposto de entrada no Simples Nacional, há CFOPs que precisam ser buscados para o cálculo correto, como os de devolução de venda, evitando que os clientes paguem impostos desnecessariamente.

---

### 17. Confecção do DAS dentro do PGDAS

**Seções:** Vendas em geral · Vendas para o exterior · Serviços em geral · Para empresas do anexo V · Com retenção · Para transporte interestadual · Engenharia anexo IV · Empresas com filiais · Prazo para pagamento do DAS

O documento de arrecadação do Simples Nacional (DAS) é confeccionado no site da Receita Federal, no e-CAC, com acesso por [gov.br](http://gov.br) ou certificado digital. É possível acessar o portal como procurador, com o certificado do escritório de contabilidade, desde que as procurações necessárias estejam feitas.

---

### 18. Obrigatoriedade do Pró-Labore

Embora o pró-labore não seja uma responsabilidade direta do Departamento Fiscal, é crucial para as empresas do Simples Nacional compreenderem sua importância: quando há distribuição de lucros sem o pagamento de pró-labore, a Receita Federal pode interpretar parte desses lucros como remuneração pelo trabalho dos sócios, com cobrança retroativa de IR e INSS.

---

### 19. Código de Situação Tributária (CST)

**Seções:** Classificar a operação · Facilitar a fiscalização · Agilizar o processo de emissão de documentos fiscais · Entendendo o CST ICMS · Tabela CST A · Tabela CST B

O CST, sigla para Código de Situação Tributária, é um código numérico utilizado para identificar a situação tributária de uma operação com mercadorias ou serviços. Ele é obrigatório em diversos documentos fiscais, como a Nota Fiscal Eletrônica (NF-e).

---

### 20. Entendendo o CST IPI

**Seções:** Tabela CST IPI

O IPI é um tributo federal aplicado sobre produtos industrializados, nacionais ou estrangeiros. Diferente do CST do ICMS, o CST do IPI tem apenas dois números.

---

### 21. Entendendo o CST PIS/COFINS

**Seções:** Tabela CST PIS e COFINS

O CST PIS e COFINS é um código numérico de 2 dígitos que identifica a situação tributária de uma operação com mercadorias ou serviços em relação ao PIS e à COFINS.

---

### 22. Entendendo o CSOSN do Simples Nacional

**Seções:** Tabela CSOSN · Anexo II-A - Código de Situação da Operação no Simples Nacional – CSOSN

O CSOSN, sigla para Código de Situação da Operação do Simples Nacional, é um código numérico de 3 dígitos que identifica a situação tributária de uma operação com mercadorias ou serviços em relação ao ICMS no regime do Simples Nacional.

---

### 23. CFOP

**Seções:** Entendendo o CFOP

CFOP significa "Código Fiscal de Operações e Prestações": é um código numérico que identifica a natureza das operações de venda, compra, transferência, transporte, entre outras, usado principalmente na emissão de notas fiscais e no registro das operações nos livros fiscais.

---

### 24. Alíquotas internas e interestaduais

**Seções:** Alíquotas interestaduais · Alíquotas internas · Mudanças em janeiro de 2024 · Mudanças em fevereiro de 2024 · Mudanças em março de 2024 · Mudanças em abril de 2024

As alíquotas interestaduais do ICMS são de 7%, 12% e 4% e variam de acordo com o Estado onde as mercadorias são compradas ou vendidas e se são importadas ou não. A alíquota interna é a aplicada sobre as operações realizadas dentro do mesmo estado, determinada pela legislação estadual.

---

### 25. Redução de base de cálculo

A redução da base de cálculo do ICMS é uma medida adotada pelos governos estaduais para diminuir o valor sobre o qual incide o imposto em determinadas operações ou produtos, por exemplo para estimular setores da economia ou tornar produtos da cesta básica mais acessíveis.

---

### 26. Substituição tributária "ST" para empresas no Simples Nacional

**Seções:** A CF 88 permite o pagamento antecipado do ICMS? · Como identificamos se uma mercadoria é ou não uma mercadoria de Substituição Tributária? · De que forma se dá a tributação do ICMS de empresa optante pelo Simples Nacional que seja a substituta tributária? · O que é produto monofásico? · Como funciona no Simples Nacional · Exemplos de produtos monofásicos · Apuração de produtos monofásicos

A substituição tributária no Simples Nacional é um regime especial de tributação do ICMS, que simplifica a cobrança do imposto e facilita o cumprimento das obrigações fiscais pelas empresas optantes. As ME e EPP que comercializam produtos sujeitos à substituição devem separar a receita da venda desses produtos.

---

### 27. ISS

**Seções:** Onde é devido o ISS · Exceção à regra · Retenção de ISS · Tabela Lei Complementar 116 · Alíquota do ISS · ISS Construção Civil · Entendendo a base de cálculo · ISS locação de bens móveis · ISS para o exterior · Transporte interestadual · ISS agência de turismo · ISS empresas de intermediação · ISS de publicidade em outdoors e afins

Para saber se uma transação está sujeita ao ICMS ou ao ISS, pergunta-se se ela implica a obrigação de realizar uma ação ou de fornecer algo: realizar uma ação é serviço, e é devido o ISS; entregar algo é comercialização, e é devido o ICMS. Diferente do ICMS, que é um imposto estadual, o ISS é um imposto municipal.

---

### 28. CPOM

**Seções:** Decisão do STF

O CEPOM (Cadastro de Prestadores de Outros Municípios), também conhecido como CPOM, é uma legislação que exige que empresas de outras cidades abram um cadastro prévio para comprovar sua condição de pessoa jurídica. O cadastro pode ter outros nomes, como CENE, RANFS, DSR, DANFS-E e DANFOM, conforme o município.

---

### 29. Fator "r"

**Seções:** Calculando o fator "r" · Como conferir a folha de pagamento no PGDAS · Para empresas em funcionamento · Para empresas em início de funcionamento

Desde 2018, as ME e EPP com receitas de serviços sujeitos ao fator "r" devem calcular a razão entre a folha de salários dos 12 meses anteriores (FS12) e a receita bruta acumulada dos 12 meses anteriores (RBT12) para definir o anexo de tributação: com fator "r" igual ou superior a 0,28, Anexo III; inferior a 0,28, Anexo V.

---

### 30. Distribuição de lucros para empresas do Simples Nacional

Para as empresas do Simples Nacional, fica facultado o fechamento da contabilidade, podendo ter somente o livro caixa. O guia recomenda que a contabilidade seja feita, mas, mesmo com somente o livro caixa, é possível distribuir lucros.

---

### 31. Defis

**Seções:** Prazos de entrega · Empresa inativa precisa efetuar a declaração mensalmente no PGDAS-D e apresentar Defis? · Multa pelo atraso DEFIS

A Defis é a declaração anual do Simples Nacional, com as informações do ano-calendário: reúne informações fiscais, contábeis e do departamento pessoal da empresa, com prazo normal até 31/03 do ano seguinte. É feita no site da Receita Federal, na área do Simples Nacional.

---

### 32. Parcelamento de débitos no Simples Nacional

**Seções:** A qual ente devo solicitar o parcelamento? · Quando posso solicitar o parcelamento convencional? · Como solicitar o parcelamento? · Em quantas parcelas posso parcelar os débitos do Simples Nacional na RFB? Existe um valor mínimo para cada parcela? · Desistência do parcelamento · Reparcelamento ou parcelamentos simultâneos · Parcelamento rescindido

Desde a Lei Complementar nº 139, de 2011, existe a possibilidade de parcelamento de débitos relativos ao Simples Nacional. As diretrizes estão nos artigos 46 e seguintes da Resolução CGSN nº 140, de 2018; na Receita Federal, o tema é regulamentado pela Instrução Normativa RFB nº 1.508, de 2014.

---

### Pontos de atenção

- O próprio guia lembra que a legislação pode sofrer alterações e recomenda consultar sempre as fontes mais atuais.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · dados reais tarjados no PDF · Aula 03 (Manuais fiscais e tributários) · material de 2024; conferir valores atuais
