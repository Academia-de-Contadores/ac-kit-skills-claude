---
codigo: FIS-74
titulo: "Guia | Lucro Presumido"
departamento: Fiscal
skill_executora: ac-fiscal
nivel: E0
onda: 2
fonte_notion: 36c5eecff0088268b6840152ad2953ef
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "para consultar regras e cálculos do Lucro Presumido: opção pelo regime, presunção e alíquotas do IRPJ e da CSLL, PIS e COFINS cumulativos (isenção, suspensão, alíquota zero, monofásico), ICMS e ICMS ST, MVA e Difal, ISS, CST, CFOP, NCM e CEST, emissão do DARF no Sicalc, distribuição de lucros e retenções (IRRF, PIS/COFINS/CSLL e INSS)"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: [presumido]
    condicoes: []
  entradas:
    - documento: "pergunta ou caso concreto do cliente (opção pelo regime, apuração de IRPJ e CSLL, PIS e Cofins, ICMS, ISS, retenções, distribuição de lucros)"
      origem: cliente
      formato: "mensagem (texto)"
      obrigatorio: true
      muda_resultado: true
    - documento: "regime atual e atividade da empresa (CNAE)"
      origem: escritorio
      formato: "cadastro do cliente (JSON)"
      obrigatorio: true
      muda_resultado: true
    - documento: "receita bruta do ano e do trimestre, quando o caso envolver cálculo"
      origem: cliente
      formato: "planilha ou relatório"
      obrigatorio: false
      muda_resultado: true
    - documento: "notas e produtos envolvidos (NCM, CEST), quando o caso for de ICMS ou PIS e Cofins"
      origem: cliente
      formato: "XML ou relatório"
      obrigatorio: false
      muda_resultado: true
    - documento: "ano-base da consulta"
      origem: contadora
      formato: AAAA
      obrigatorio: true
      muda_resultado: true
  entrevista:
    - "qual a dúvida exata e o ano da apuração?"
    - "a empresa é comércio, indústria ou serviço?"
    - "a receita ultrapassou o limite da presunção majorada no ano?"
    - "o caso envolve retenção, ST ou distribuição de lucros?"
  pare_se:
    - "o guia é material de 2024 e as regras mudaram (conferir o aviso de legislação no topo: presunção majorada, IRRF sobre lucros, CBS em 2027)"
    - "a pergunta é de classificação final (NCM, CFOP, CST), que fica com a contadora"
    - "o DIFAL ou alíquota do estado não foi conferido na legislação estadual atual"
    - "faltam dados para qualquer cálculo"
    - "a pergunta é de retenção de PIS, Cofins e CSLL em pagamento a partir de 01/01/2027 (só CSLL de 1%) ou de nota de 2026 paga em 2027"
    - "a pergunta envolve lucros de 2025 aprovados depois de 31/12/2025 (liminar do STF até 31/01/2026, referendo sem resultado confirmado)"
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
    - id: "fiscal:FIS-KB-112"
      sustenta: "LC 214/2025: PIS e Cofins deixam de ser cobrados em 01/01/2027 e entra a CBS; art. 509 deixa só a CSLL de 1% na retenção de PJ a PJ nos pagamentos a partir de 01/01/2027"
      vigencia: "01/01/2027"
    - id: "comum:FED-58"
      sustenta: "STF, liminar nas ADIs 7912 e 7914: prazo para aprovar a distribuição dos lucros de 2025 sem o IRRF novo prorrogado para 31/01/2026 (referendo sem resultado confirmado)"
      vigencia: "26/12/2025"
    - id: "fiscal:FIS-KB-022"
      sustenta: "Lei 9.249/1995, art. 9º, § 2º (redação da LC 224/2025): IRRF de 17,5% sobre juros sobre capital próprio desde 01/01/2026"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/simulador_tributario.py"
    dados:
      - "dados/presumido-real-2026.json"
      - "dados/presumido-real-2027.json"
    descricao: "IRPJ, adicional, CSLL, PIS e Cofins do Lucro Presumido com a presunção majorada da LC 224/2025 (simulador_tributario.py, só 2026); ISS e ICMS só com alíquota conferida"
  meio:
    tipo: modelo
    caminho: "modelos/resposta-consultiva-guia.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar a resposta consultiva e o quadro de cálculo em Clientes/<cliente>/<AAAA-MM>/FIS-74/"
    - item: cadastro_cliente
      para: "ler regime, CNAE e atividade do cliente"
    - item: dado
      para: "pergunta do cliente como chegou, com ano-base e dados já enviados"
      modelo: "modelos/consulta-cliente.exemplo.md"
    - item: dado
      para: "receitas do período para a simulação, quando houver cálculo"
      modelo: "modelos/simulacao-presumido.exemplo.json"
      obrigatorio: false
  entrega: "resposta consultiva pronta para a contadora conferir: o capítulo do guia aplicável ao caso, a regra vigente conferida, um quadro do cálculo com as premissas e os campos que a contadora precisa validar; o envio ao cliente só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova o texto e os valores antes de qualquer envio ao cliente"
  evidencia:
    - "resposta salva na pasta do cliente com o capítulo do guia usado, a norma conferida e a data da consulta"
  reverificar_em: "2026-12-31"
  casos_de_borda:
    - "empresa que passa de R$ 5 milhões de receita no ano (presunção majorada)"
    - "distribuição de lucros acima de R$ 50 mil por mês a um sócio"
    - "produto com PIS e Cofins monofásico"
    - "empresa com atividade mista (comércio e serviço)"
    - "virada para CBS em 2027"
  caso_teste: "evaluations/casos/FIS-74.md"
  passa_para: "FIS-75 (guia ao cliente prestador de serviços), FIS-33 (guias de PIS, Cofins e CSLL) e FIS-47 ou FIS-50 (EFD)"
  executora: ac-fiscal
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, gate_humano, evidencia, reverificar_em, casos_de_borda, caso_teste, passa_para]
---

# FIS-74 · Guia | Lucro Presumido

> **Atualização de legislação (30/11/2026)**
>
> - **LC 224/2025:** acréscimo de 10% nos percentuais de presunção sobre a receita que passar de **R$ 5 milhões no ano** (limite proporcional por trimestre). IRPJ desde **01/01/2026** e CSLL desde **01/04/2026**. Ex.: serviços 32% para 35,2%; comércio IRPJ 8% para 8,8%; CSLL comércio 12% para 13,2%.
> - **Lei 15.270/2025:** desde 01/01/2026, **IRRF de 10%** sobre lucros e dividendos quando a mesma empresa paga mais de **R$ 50 mil no mês** à mesma pessoa física (sobre o total); imposto mínimo (IRPFM) para renda acima de R$ 600 mil/ano. Lucros de até 2025 com distribuição aprovada até **31/01/2026** ficam fora (prazo prorrogado de 31/12/2025 por liminar do STF nas ADIs 7912 e 7914, `comum:FED-58`; o referendo do Plenário não tinha resultado confirmado em 10/12/2026: conferir antes de orientar). O capítulo 15 abaixo ("isenta") foi ajustado.
> - **PIS e Cofins** são substituídos pela **CBS a partir de 01/01/2027**: os capítulos 5, 13 e 17 valem até dezembro/2026.
> - O DIFAL citado como "em 2024" deve ser conferido na legislação estadual atual.
> - **Retenção de PIS, Cofins e CSLL (10/12/2026):** nos pagamentos a partir de **01/01/2027** acaba a retenção de PIS e Cofins e fica só a CSLL de 1%; o IRRF continua. Vale a data do pagamento: nota de 2026 paga em 2027 só retém CSLL. PIS e Cofins retidos até 31/12/2026 são recolhidos até o último dia útil do 2º decêndio de janeiro/2027 (LC 214/2025, art. 509; `fiscal:FIS-KB-112`). O capítulo 17 abaixo foi ajustado.
> - **JCP (atualizado em 10/12/2026):** o IRRF sobre juros sobre capital próprio é de **17,5%** desde 01/01/2026 (Lei 9.249/1995, art. 9º, § 2º, com a LC 224/2025; `fiscal:FIS-KB-022`). O simulador_tributario.py calcula com `jcp`.
> - **Tabela de 2027 (10/12/2026):** o simulador_tributario.py usa `dados/presumido-real-2027.json` para períodos de 2027: calcula IRPJ e CSLL, deixa CBS e IBS fora da conta (LACUNA DE FONTE OFICIAL até a resolução do Senado) e suspende a comparação com o Simples.
>
> Base: `references/legislacao-vigente.md` desta skill.

> **Como a IA ajuda neste POP:** a IA acha o capítulo do guia que responde, confere a regra vigente nas fontes (presunção majorada, CBS em 2027), roda o simulador_tributario.py quando há cálculo e preenche a resposta consultiva com premissas e campos a validar. Classificação final (NCM, CFOP, CST) fica com a contadora; o envio só com o ok dela.

## Passo a passo (texto do POP da Day)

> **Objetivo:** consultar num só material as regras e os procedimentos do Lucro Presumido usados no dia a dia do Fiscal, da opção pelo regime ao cálculo do IRPJ, da CSLL, do PIS e da COFINS, ao ICMS, ao ISS, à emissão do DARF e às retenções.

### Informações do processo

- **Processo:** Guia completo do Lucro Presumido (material de consulta)
- **Departamento:** Fiscal
- **Tipo:** Guia (manual ou guia) · **Recorrência:** Por demanda (consulta)
- **Quando usar:** para consultar regras e cálculos do Lucro Presumido: opção pelo regime, presunção e alíquotas do IRPJ e da CSLL, PIS e COFINS cumulativos (isenção, suspensão, alíquota zero, monofásico), ICMS e ICMS ST, MVA e Difal, ISS, CST, CFOP, NCM e CEST, emissão do DARF no Sicalc, distribuição de lucros e retenções (IRRF, PIS/COFINS/CSLL e INSS)
- **Sistemas e portais:** Sicalc (Receita Federal), portal do Siscomex (consulta de NCM) e site de consulta do CEST
- **Fonte:** PDF - GUIA COMPLETO LUCRO PRESUMIDO.pdf · Contabilidade Estruturada, Aula 03 (Manuais fiscais e tributários)

### O que tem no guia

O guia da Soluconte tem 171 páginas e 19 capítulos. Abaixo estão o sumário do próprio guia, capítulo por capítulo, e uma ou duas frases de cada um, com as palavras do guia.

> O conteúdo completo está na versão em PDF.

---

### 1. Lucro Presumido

**Seções:** Evolução histórica · Opção pelo Lucro Presumido (critérios de elegibilidade, vantagens, desvantagens)

O regime de Lucro Presumido foi criado com o intuito de oferecer uma opção menos onerosa e complicada em comparação ao Lucro Real, especialmente útil para empresas de médio porte que poderiam não ter recursos para manter uma contabilidade complexa. A opção é indicada para empresas que possuem uma previsibilidade de margem de lucro e cujas operações não demandem uma contabilidade complexa como aquela requerida pelo Lucro Real.

---

### 2. Principais tributos

No regime de Lucro Presumido, as empresas estão sujeitas a uma série de tributos federais, além de tributos estaduais como o ICMS. O guia detalha os principais tributos e as respectivas legislações que regulam cada um.

---

### 3. Imposto de Renda Pessoa Jurídica (IRPJ)

**Seções:** Cálculo do IRPJ (exemplo 1: empresa de comércio · exemplo 2: empresa de serviços · exemplo 3: empresa de serviços com receita elevada · observações adicionais) · Período de apuração, quando optar? (detalhes dos períodos de apuração)

A presunção do lucro é feita através do faturamento, com percentuais de presunção que variam de 1,6% a 32%, dependendo da atividade. A alíquota é de 15% sobre o lucro presumido, mais um adicional de 10% sobre a parcela do lucro que exceder R\$ 20.000,00 por mês.

---

### 4. Contribuição Social sobre o Lucro Líquido (CSLL)

**Seções:** Cálculo da CSLL (exemplo 1: empresa de comércio · exemplo 2: empresa de serviços, consultoria · exemplo 3: empresa de serviços, agência de publicidade · observações adicionais) · Período de apuração, quando optar? (detalhes dos períodos de apuração) · Tabela consultiva do IRPJ e CSLL

Percentual de presunção geralmente de 12% para a maioria das atividades e alíquota de 9% sobre o lucro presumido. No regime de Lucro Presumido, o período de apuração tanto do IRPJ quanto da CSLL é trimestral.

---

### 5. Programa de Integração Social (PIS) e Contribuição para o Financiamento da Seguridade Social (COFINS)

**Seções:** O que é cumulativo e não cumulativo? · PIS e COFINS são tributos diretos ou indiretos? · Incidência de PIS e COFINS · Alíquota do PIS e COFINS · Cálculo do PIS e COFINS (exemplos de empresa de comércio, de serviços e industrial; observações adicionais) · O que pode ser considerado base de cálculo? · Exclusão da base de cálculo · Cumulatividade no Lucro Presumido · Isenção · Não incidência e imunidade · Suspensão (Tabela 4.3.16, operações com suspensão, CST 09, atualizada em 03/03/2023) · Alíquota zero (Tabela 4.3.10, incidência monofásica e por pauta, CST 02 e 04) · Substituição tributária de PIS e COFINS · PIS e COFINS monofásico · Exclusão do ICMS da base de cálculo do PIS e da COFINS

PIS e COFINS podem ser cumulativos ou não cumulativos; no regime cumulativo o PIS terá uma alíquota de 0,65% e o COFINS uma alíquota de 3%. No Lucro Presumido, essas contribuições são calculadas pelo regime cumulativo, o que significa que os créditos de PIS/COFINS não são aproveitáveis nas compras.

---

### 6. Imposto sobre Circulação de Mercadorias e Serviços (ICMS)

**Seções:** ICMS interno · ICMS interestadual · Redução de base de cálculo (alíquota efetiva, redução "Em", redução "Para") · ICMS ST para empresas do Lucro Presumido (definições importantes, quem está obrigado?) · Segmento de mercadorias sujeitas a ST · Substituição tributária: operação antecedente e diferimento do ICMS · Substituição tributária concomitante · Substituição tributária subsequente e base de cálculo · Margem de Valor Agregado (MVA) e MVA ajustado · Diferencial de alíquotas (Difal) em 2024

O ICMS incide sobre a circulação de mercadorias, serviços de transporte interestadual e intermunicipal, e comunicação, com alíquotas que variam de acordo com o estado e o tipo de mercadoria ou serviço (Lei Complementar nº 87/1996, Lei Kandir, e legislação estadual correspondente). A alíquota interna de ICMS é a taxa aplicada sobre operações realizadas dentro do mesmo estado.

---

### 7. Imposto Sobre Serviços (ISS)

**Seções:** Onde é devido o ISS · Exceção à regra · Retenção de ISS · Tabela Lei Complementar 116 · Alíquota do ISS · ISS construção civil (entendendo a base de cálculo)

Tributo municipal que incide sobre a prestação de serviços, não fazendo parte do regime do Lucro Presumido, mas necessário para empresas prestadoras de serviços (Lei Complementar nº 116/2003). Para saber se uma transação está sujeita ao ICMS ou ao ISS, pergunta-se se ela implica a obrigação de realizar alguma ação (serviço, ISS) ou de fornecer algo (comercialização, ICMS).

---

### 8. Código de Situação Tributária (CST)

**Seções:** Classificar a operação · Facilitar a fiscalização · Agilizar o processo de emissão de documentos fiscais · Tabela CST (Tabela A, origem da mercadoria ou serviço; Tabela B, tributação pelo ICMS) · Entendendo o CST IPI (tabela CST IPI) · Entendendo o PIS/COFINS (tabela CST PIS/COFINS)

O CST, sigla para Código de Situação Tributária, é um código numérico de 3 dígitos utilizado para identificar a situação tributária de uma operação com mercadorias ou serviços em relação ao ICMS, PIS, COFINS e IPI. Ele é obrigatório em diversos documentos fiscais, como a Nota Fiscal.

---

### 9. CFOP

**Seções:** Entendendo o CFOP

CFOP significa "Código Fiscal de Operações e Prestações" e é um código numérico utilizado no Brasil para identificar a natureza das operações de venda, compra, transferência, transporte, entre outras, realizadas por empresas. O CFOP é composto por quatro dígitos.

---

### 10. NCM

Significa Nomenclatura Comum do Mercosul: é um sistema de classificação de produtos utilizado pelos países do Mercosul, composto por 8 dígitos que identificam a natureza da mercadoria e facilitam sua tributação e controle aduaneiro. A consulta pode ser feita no portal do Siscomex, para o cadastramento de produtos ou para entender a tributação de cada produto a ser comercializado.

---

### 11. CEST

Sigla para Código Especificador da Substituição Tributária, é um código de sete dígitos criado para identificar produtos que estão sujeitos ao regime de Substituição Tributária (ST) no Brasil. A base legal é o Convênio ICMS 92/2015, e o guia indica um site de consulta em que se digita o NCM para verificar o CEST da mercadoria.

---

### 12. Cumulativo regime caixa vs regime competência

**Seções:** Introdução · Regime de caixa (definição, vantagens, desvantagens, exemplo prático de vantagem) · Regime de competência (definição, vantagens, desvantagens, exemplo prático de vantagem)

Na contabilidade, dois métodos principais são usados para reconhecer receitas e despesas: o regime de caixa e o regime de competência. No regime de caixa, as receitas e despesas são reconhecidas apenas quando o dinheiro efetivamente entra ou sai da empresa; o regime de caixa engloba apenas os impostos federais, sendo os impostos estaduais e municipais do regime de competência.

---

### 13. Diferenciação de regime cumulativo e não cumulativo

**Seções:** Regime cumulativo · Regime não cumulativo · Diferença entre os regimes

No regime cumulativo, as alíquotas de PIS e COFINS são fixas (PIS 0,65%; COFINS 3,0%) e incidem sobre o faturamento total da empresa, sem possibilidade de descontar créditos; aplica-se às empresas do Lucro Presumido. O regime não cumulativo (PIS 1,65%; COFINS 7,6%) permite que as empresas descontem créditos de PIS e COFINS pagos sobre custos, despesas e encargos vinculados à receita tributável; aplica-se às empresas do Lucro Real.

---

### 14. Emissão do DARF

**Seções:** Passo 1: acesso ao Sicalc · Passo 2: seleção do tipo de tributo · Passo 3: preenchimento dos dados do DARF · Passo 4: cálculo de acréscimos (se necessário) · Passo 5: emissão do DARF · Passo 6: pagamento do DARF · Observações importantes

Passo a passo, com prints das telas, para emitir os DARFs de IRPJ, CSLL, PIS e COFINS para empresas optantes pelo Lucro Presumido no Sicalc (Sistema de Cálculo de Acréscimos Legais), da Receita Federal. O período de apuração informado é trimestral para o Lucro Presumido, e, se o pagamento estiver atrasado, o Sicalc pode calcular automaticamente multas e juros.

---

### 15. Distribuição de lucros

**Seções:** Distribuição de lucros para empresas do Lucro Presumido · Lucro presumido líquido · Lucro contábil · Obrigatoriedade de entregar a ECD · Cálculo (exemplo de cálculo) · Distribuição de lucros acima da presunção · Distribuição acima do limite

Empresas que optam pelo regime de Lucro Presumido têm a possibilidade de distribuir lucros aos seus sócios ou acionistas de forma isenta de tributação até R$ 50 mil por mês por sócio pessoa física (acima disso, IRRF de 10% sobre o total desde 01/01/2026, Lei 15.270/2025; atualizado em 30/11/2026); a isenção é condicionada à adequada escrituração contábil que comprove os valores dos lucros ou dividendos distribuídos.

---

### 16. IRRF (Imposto de Renda Retido na Fonte) – PJ x PJ

**Seções:** Principais aspectos do IRRF · Legislação relevante · Cálculo do IRRF (dados, regulamentação, cálculo, resultado, contexto da operação) · Códigos de IRRF mais utilizados · Como emitir o DARF de IRRF?

O IRRF é um imposto federal brasileiro que incide sobre diversas fontes de renda, como salários, aluguéis, proventos de qualquer natureza e pagamentos realizados a pessoas físicas e jurídicas. A retenção do imposto é realizada pelo pagador do rendimento, no momento do pagamento ou crédito aos beneficiários.

---

### 17. Retenção de PIS, COFINS e CSLL no Lucro Presumido

**Seções:** Alíquotas de retenção · Obrigatoriedade de retenção · Procedimento para retenção · Exceções à regra de retenção

Essa retenção é obrigatória em determinadas operações, principalmente na prestação de serviços por pessoas jurídicas a outras pessoas jurídicas de direito privado. A alíquota total para retenção nas operações abrangidas é de 4,65% (PIS 0,65%, COFINS 3,0% e CSLL 1,0%) nos pagamentos até 31/12/2026; nos pagamentos a partir de 01/01/2027, só a CSLL de 1,0% (LC 214/2025, art. 509; atualizado em 10/12/2026).

---

### 18. Retenção de INSS para empresas do Lucro Presumido no comércio

**Seções:** Alíquotas de retenção de INSS · Obrigatoriedade de retenção (não se aplica, fica dispensada, base de cálculo) · Procedimento para retenção · Responsabilidade pela retenção

Para empresas do Lucro Presumido no comércio, a retenção de INSS é geralmente aplicada sobre o valor bruto da nota fiscal ou fatura de serviços que envolvam cessão de mão de obra ou empreitada. A alíquota padrão de retenção do INSS é de 11%, aplicável sobre o valor total da mão de obra inclusa na nota fiscal.

---

### 19. Parametrização: tributações PIS/COFINS

**Seções:** Produtos de perfumaria, de toucador ou de higiene pessoal · refrigerantes · cervejas · águas minerais · G.L.P. (gás de cozinha) e combustíveis · álcool não combustível · medicamentos · soja · cigarros · feijão, arroz e farinha de mandioca · produtos hortícolas, frutas e ovos · farinhas, grumos, sêmolas, grãos esmagados ou em flocos, de milho · leite, bebidas e compostos lácteos e fórmulas infantis · queijo · farinha de trigo · pré-mistura para fabricação de pão comum e pão comum · carnes e miudezas da espécie bovina · produtos da cesta básica · massas alimentícias · carnes e miudezas das espécies aves e suínos · adubos e fertilizantes, exceto de uso veterinário · defensivos agropecuários · sementes

Para cada grupo de produtos, o guia traz a forma de tributação, o CST de entrada e de saída, o código de receita, a base legal e os NCMs.

---

### Pontos de atenção

- Para empresas que iniciam as atividades dentro do ano-calendário, o limite de receita bruta é de R\$ 6,5 milhões por mês de atividade, pelo critério de proporcionalidade ao limite anual de R\$ 78 milhões.
- No pagamento do IRPJ e da CSLL em quotas, cada parcela deve atingir o valor mínimo de R\$ 1.000,00.
- A empresa que não fizer a escrituração pelo livro caixa fica obrigada a manter contabilidade formal e a transmitir a ECD; o guia recomenda fazer sempre a contabilidade completa dos clientes, apurando o lucro contábil e não somente o presumido.
- No ICMS ST, é essencial consultar os decretos estaduais que regulamentam cada matéria no estado de atuação (no Distrito Federal, o Decreto nº 18.955).
- Antes de emitir o DARF, conferir todas as informações, ficar atento aos prazos de vencimento de cada tributo e guardar a cópia do DARF pago e o comprovante de pagamento.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · Aula 03 (Manuais fiscais e tributários) · material de 2024; conferir valores atuais
