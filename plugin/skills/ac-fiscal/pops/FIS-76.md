---
codigo: FIS-76
titulo: "Guia | Lucro Real"
departamento: Fiscal
skill_executora: ac-fiscal
nivel: E0
onda: 2
fonte_notion: baf5eecff00883a2a89781d3aacb63d7
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "para consultar conceitos e regras do Lucro Real: obrigatoriedade, periodicidade de apuração, estimativa mensal e balancete de suspensão ou redução, adições, exclusões e compensação de prejuízos fiscais, alíquotas do IRPJ e da CSLL, LALUR e LACS, PIS e COFINS não cumulativos e a parametrização de PIS/COFINS por NCM"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: [real]
    condicoes: []
  entradas:
    - documento: "pergunta ou caso concreto do cliente do Lucro Real (obrigatoriedade, estimativa, balancete de suspensão, adições, exclusões, prejuízo fiscal, PIS e Cofins não cumulativos)"
      origem: cliente
      formato: "mensagem (texto)"
      obrigatorio: true
      muda_resultado: true
    - documento: "balancete e DRE do período"
      origem: sistema
      formato: "balancete e DRE do Domínio"
      obrigatorio: false
      muda_resultado: true
    - documento: "receita bruta do ano anterior e atividade"
      origem: escritorio
      formato: "cadastro do cliente (JSON)"
      obrigatorio: true
      muda_resultado: true
    - documento: "ano-base da consulta"
      origem: contadora
      formato: AAAA
      obrigatorio: true
      muda_resultado: true
    - documento: "relação de NCM e CST, quando o caso for de parametrização"
      origem: sistema
      formato: "relatório do Domínio"
      obrigatorio: false
      muda_resultado: true
  entrevista:
    - "o cliente é obrigado ao Lucro Real ou optou?"
    - "apura por trimestre ou por estimativa anual?"
    - "há prejuízo fiscal a compensar?"
    - "o caso é de PIS e Cofins com créditos?"
    - "o ano-base é de antes ou depois da CBS?"
  pare_se:
    - "o guia é material de 2024 e as regras mudaram (CBS em 2027, IRRF sobre lucros)"
    - "a decisão de forma de pagamento (trimestral ou estimativa) está em jogo, é irretratável e fica com a contadora"
    - "faltam balancete ou LALUR"
    - "a classificação de CST ou NCM é final (a contadora decide)"
  fontes:
    - id: "contabil:ctb-016"
      sustenta: "Perguntão PJ 2026: IRPJ de 15% com adicional de 10% (cap. 13, p-023), CSLL de 9% (cap. 16, p-003) e PIS e Cofins não cumulativos de 1,65% e 7,6% (cap. 22, p-038)"
      vigencia: "2026"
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
    - id: "fiscal:FIS-KB-022"
      sustenta: "Lei 9.249/1995, art. 9º, § 2º (redação da LC 224/2025): IRRF de 17,5% sobre juros sobre capital próprio desde 01/01/2026"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/simulador_tributario.py"
    dados:
      - "dados/presumido-real-2026.json"
      - "dados/presumido-real-2027.json"
    descricao: "IRPJ com adicional, CSLL, PIS e Cofins não cumulativos sobre o lucro e a base de créditos informados pela contadora (simulador_tributario.py, só 2026)"
  meio:
    tipo: modelo
    caminho: "modelos/resposta-consultiva-guia.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar a resposta consultiva e o quadro de ajustes em Clientes/<cliente>/<AAAA-MM>/FIS-76/"
    - item: cadastro_cliente
      para: "ler regime, atividade e se a contabilidade é feita no Domínio"
    - item: dado
      para: "pergunta do cliente como chegou, com ano-base"
      modelo: "modelos/consulta-cliente.exemplo.md"
    - item: dado
      para: "balancete e DRE do período"
      como_obter: "relatórios da contabilidade no Domínio, fechados pela contadora"
      obrigatorio: false
  entrega: "resposta consultiva pronta para a contadora conferir: capítulo do guia aplicável, regra vigente conferida, quadro de ajustes (adições, exclusões, prejuízo compensado) quando o caso envolver apuração, e a lista de dados que ainda faltam; o envio ao cliente só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova o texto e os valores antes de qualquer envio ao cliente"
  evidencia:
    - "resposta salva na pasta do cliente com a norma conferida e a data da consulta"
  reverificar_em: "2026-12-31"
  casos_de_borda:
    - "prejuízo fiscal com limite de compensação"
    - "receitas cumulativas dentro do regime não cumulativo"
    - "opção pela estimativa e balancete de suspensão"
    - "empresa que passa de R$ 78 milhões"
    - "virada para CBS em 2027"
  caso_teste: "evaluations/casos/FIS-76.md"
  passa_para: "FIS-74 (comparação com o Presumido) e FIS-10 se envolver decisão de regime"
  executora: ac-fiscal
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, gate_humano, evidencia, reverificar_em, casos_de_borda, caso_teste, passa_para]
---

# FIS-76 · Guia | Lucro Real

> **Atualização de legislação (30/11/2026)**
>
> - **PIS e Cofins não cumulativos** valem até dezembro/2026; a partir de 01/01/2027 entra a CBS (referência de 11,3% calculada pelo TCU, pendente de resolução do Senado até 15/12/2026; cobrada 11,2% em 2027).
> - **Lei 15.270/2025:** IRRF de 10% sobre lucros e dividendos acima de R$ 50 mil por mês à mesma pessoa física desde 01/01/2026.
> - **JCP (atualizado em 10/12/2026):** o IRRF sobre juros sobre capital próprio é de **17,5%** desde 01/01/2026 (Lei 9.249/1995, art. 9º, § 2º, com a LC 224/2025; `fiscal:FIS-KB-022`). O simulador_tributario.py calcula com `jcp`.
> - **Tabela de 2027 (10/12/2026):** o simulador_tributario.py usa `dados/presumido-real-2027.json` para períodos de 2027: calcula IRPJ e CSLL, deixa CBS e IBS fora da conta (LACUNA DE FONTE OFICIAL até a resolução do Senado) e suspende a comparação com o Simples.
>
> Base: `references/legislacao-vigente.md` desta skill.

> **Como a IA ajuda neste POP:** a IA acha o capítulo do guia, confere a regra nas fontes e, quando há conta, roda o simulador_tributario.py com o lucro e a base de créditos que a contadora informou (adições, exclusões e prejuízo já feitos por ela). A forma de pagamento (trimestral ou estimativa) é irretratável e fica com a contadora; o envio só com o ok dela.

## Passo a passo (texto do POP da Day)

> **Objetivo:** orientar, num material de consulta, quem tem pouca ou nenhuma experiência nos processos das empresas que operam no Lucro Real, dos conceitos de tributo à apuração do IRPJ, da CSLL e do PIS e da COFINS não cumulativos.

### Informações do processo

- **Processo:** Guia completo do Lucro Real (material de consulta)
- **Departamento:** Fiscal
- **Tipo:** Guia (manual ou guia) · **Recorrência:** Por demanda (consulta)
- **Quando usar:** para consultar conceitos e regras do Lucro Real: obrigatoriedade, periodicidade de apuração, estimativa mensal e balancete de suspensão ou redução, adições, exclusões e compensação de prejuízos fiscais, alíquotas do IRPJ e da CSLL, LALUR e LACS, PIS e COFINS não cumulativos e a parametrização de PIS/COFINS por NCM
- **Sistemas e portais:** o guia não traz passo a passo em sistema; cita a ECD e a ECF (e-Lalur e e-Lacs)
- **Fonte:** PDF - GUIA COMPLETO LUCRO REAL.pdf · Contabilidade Estruturada, Aula 03 (Manuais fiscais e tributários)

### O que tem no guia

O guia da Soluconte tem 113 páginas e se apresenta como "um recurso consultivo abrangente, projetado especialmente para orientar usuários com pouca ou nenhuma experiência". Abaixo estão os temas do sumário do próprio guia, na ordem dele, com as seções de cada um e uma ou duas frases com as palavras do guia.

> O conteúdo completo está na versão em PDF.

---

### 1. Instituição dos tributos

A instituição dos tributos é um processo legal e constitucional que define como os impostos, taxas, contribuições e demais figuras tributárias são criadas e aplicadas dentro de uma jurisdição. No Brasil, a competência para instituir tributos é dividida entre a União, os Estados, o Distrito Federal e os Municípios, cada qual com suas prerrogativas específicas definidas pela Constituição Federal de 1988.

---

### 2. Definição de tributo

**Seções:** Imposto · Taxa · Contribuições de melhoria

O guia parte do art. 3º da Lei nº 5.172/1966: "Tributo é toda prestação pecuniária compulsória, em moeda ou cujo valor nela se possa exprimir, que não constitua sanção de ato ilícito, instituída em lei e cobrada mediante atividade administrativa plenamente vinculada". Em seguida, traz as definições de imposto (art. 16), taxa (art. 77) e contribuição de melhoria (art. 81).

---

### 3. Classificação dos tributos

**Seções:** Direto · Indiretos · Adicional · Fixo · Proporcional · Progressivo · Regressivo · Real · Pessoal · Extrafiscal · Parafiscal

Cada classificação vem com uma definição curta. Por exemplo: os tributos diretos "incidem diretamente sobre a renda ou a propriedade dos contribuintes", e os indiretos "incidem sobre a produção, venda ou consumo de bens e serviços".

---

### 4. Cumulatividade x não cumulatividade

Os conceitos de cumulatividade e não cumulatividade referem-se a formas de tributação que impactam como os impostos são calculados sobre produtos ou serviços em várias etapas da cadeia produtiva e comercial. A não cumulatividade é um mecanismo que visa evitar a cobrança de imposto sobre imposto: o imposto pago nas etapas anteriores pode ser creditado, de modo que apenas o valor adicionado em cada etapa é tributado.

---

### 5. Conceito de Lucro Real

O guia parte do art. 258 do RIR/2018 (Decreto nº 9.580/2018): "O lucro real é o lucro líquido do período de apuração ajustado pelas adições, exclusões ou compensações prescritas ou autorizadas por este Regulamento". Para chegar ao lucro real, que serve como base de cálculo para o IRPJ e a CSLL, é necessária uma série de ajustes no resultado líquido contábil: adições, exclusões e compensações.

---

### 6. Obrigatoriedade

**Seções:** Quanto à receita bruta · Quanto à atividade desenvolvida

Pela Lei 9.718/1998, arts. 13 e 14, estão obrigadas à apuração do lucro real as pessoas jurídicas cuja receita total no ano-calendário anterior seja superior ao limite de R\$ 78.000.000,00, ou proporcional ao número de meses do período, quando inferior a 12 meses. A natureza da atividade também obriga: instituições financeiras, empresas com lucros do exterior, com benefícios fiscais de isenção ou redução do IRPJ, que pagaram pelo regime de estimativa, de factoring e de securitização de créditos.

---

### 7. Periodicidade de apuração

**Seções:** Apuração trimestral · Apuração anual

O IRPJ e a CSLL são determinados com base no lucro real, presumido ou arbitrado, e devem ser apurados trimestralmente (art. 217 do Decreto nº 9.580/2018 e IN RFB nº 1700/2017). A apuração anual (art. 218 do RIR/2018) oferece às empresas a flexibilidade de alinhar as estimativas mensais com o lucro real ou presumido acumulado ao longo do ano.

---

### 8. Determinação das bases de cálculo do IRPJ e da CSLL

Conforme o art. 32 da IN RFB nº 1700/2017, as empresas têm a opção de calcular o IRPJ e a CSLL com base em uma estimativa da receita bruta mensal. Para a maioria das atividades empresariais, o percentual aplicado sobre a receita bruta para determinar a base de cálculo do IRPJ é de 8%, com percentuais específicos por atividade (1,6%, 8%, 16% e 32%).

---

### 9. Suspensão ou redução do pagamento mensal de IRPJ e CSLL

Conforme o artigo 47 da legislação tributária, as empresas têm a possibilidade de suspender ou reduzir os pagamentos mensais de IRPJ e CSLL, baseando-se em cálculos que demonstram que os valores devidos são iguais ou inferiores aos impostos já pagos por estimativa nos meses anteriores do mesmo ano-calendário.

---

### 10. Da escolha da forma de pagamento

Pelo art. 54 da IN RFB nº 1700/2017, a adoção do pagamento trimestral ou a opção pela forma de pagamento por estimativa será irretratável para todo o ano-calendário. A opção pela estimativa é manifestada com o pagamento do IRPJ correspondente ao mês de janeiro, ainda que intempestivo, ou com o levantamento do respectivo balanço ou balancete de suspensão.

---

### 11. Determinação do Lucro Real

**Seções:** Cálculo do resultado tributável (Lucro Real), em seis etapas:

1. Resultado antes de IR + CSLL
2. Adições ao resultado: regra base para ajustes de adição · regras para classificar uma despesa como dedutível · outros ajustes relevantes · dedução de doações · tratamento fiscal de quebras e perdas · tratamento fiscal das provisões · perdas no recebimento de créditos · depreciação e arrendamento mercantil · multas fiscais · bens intrinsecamente relacionados com a produção ou comercialização · despesas com aluguéis
3. Exclusões do resultado: exclusões e compensações segundo o Decreto nº 9.580/2018 · registro contábil da subvenção governamental (ICMS ST com termo de acordo) · provisões dedutíveis · dedutibilidade de perdas no recebimento de créditos
4. Resultado líquido ajustado
5. Compensação de prejuízos fiscais: prejuízo fiscal não operacional · compensação de prejuízo fiscal, análise trimestral
6. Resultado tributável (Lucro Real)

O processo de determinação do lucro real para fins de apuração do IRPJ e da CSLL começa com o cálculo do "Resultado Antes de IR + CSLL". Este valor é ajustado através de uma série de adições e exclusões para refletir as diferenças entre as normas contábeis e as fiscais, culminando na determinação do resultado tributável.

---

### 12. IRPJ e CSLL no Lucro Real

**Seções:** Conceito · Da escrituração · Dos contribuintes · Das imunidades · Das isenções · Da não incidência ou isenção – cooperativas · Das pessoas jurídicas obrigadas à tributação com base no lucro real e no resultado ajustado · A base de cálculo · Das alíquotas · Análise do Livro de Apuração do Lucro Contábil (LACS) e do Livro de Apuração do Lucro Real (LALUR)

O IRPJ e a CSLL são tributos federais brasileiros que incidem sobre os lucros das empresas; no regime de Lucro Real, são calculados com base no lucro líquido da empresa, ajustado por adições, exclusões ou compensações prescritas por lei. A alíquota básica do IRPJ é de 15%, e existe um adicional de 10% sobre a parcela do lucro que excede R\$ 60.000,00 por trimestre.

---

### 13. Não cumulatividade de PIS e COFINS

**Seções:** Base de cálculo · Não integram a base de cálculo · Alíquotas básicas · Alíquotas diferenciadas · Créditos

As Leis nº 10.637/2002 e nº 10.833/2003 estabelecem a incidência não cumulativa da Contribuição para o PIS/Pasep e da Cofins, respectivamente; o regime foi introduzido com o objetivo de desonerar a cadeia produtiva, permitindo a dedução de créditos relacionados a custos, despesas e encargos vinculados à produção. As alíquotas básicas são de 1,65% para o PIS/Pasep e de 7,6% para a COFINS.

---

### 14. Parametrização: tributações PIS/COFINS

**Seções:** Relação de NCMs por tributação: produtos de perfumaria, de toucador ou de higiene pessoal · refrigerantes · cervejas · águas minerais · G.L.P. (gás de cozinha) e combustíveis · álcool não combustível · medicamentos · soja · cigarros · feijão, arroz e farinha de mandioca · produtos hortícolas, frutas e ovos · farinhas, grumos, sêmolas, grãos esmagados ou em flocos, de milho · leite, bebidas e compostos lácteos e fórmulas infantis · queijo · farinha de trigo · pré-mistura para fabricação de pão comum e pão comum · carnes e miudezas da espécie bovina · produtos da cesta básica · massas alimentícias · carnes e miudezas das espécies aves e suínos · adubos e fertilizantes, exceto de uso veterinário · defensivos agropecuários · sementes

Para cada grupo de produtos, o guia traz a forma de tributação, o CST de entrada e de saída, o código de receita, a base legal e os NCMs. Todos os produtos não relacionados no relatório terão CST Entrada 50, CST Saída 01 e nenhum código de receita.

---

### Pontos de atenção

- O cálculo das estimativas mensais deve ser segregado conforme os arts. 32 e 33 da IN RFB nº 1700/2017: cada atividade empresarial deve ser avaliada individualmente, aplicando-se a alíquota específica correspondente.
- Mesmo se o resultado inicial for de prejuízo antes das adições e exclusões, o lucro ajustado e o lucro real resultantes podem se tornar positivos após esses ajustes; nesse caso, esses lucros ficam sujeitos ao IRPJ e à CSLL.
- Algumas receitas, embora inseridas no regime de não cumulatividade, são calculadas pelo regime cumulativo, como exceções à regra geral (por exemplo: transporte coletivo de passageiros, hospitais e clínicas, educação, call center e telemarketing, obras de construção civil).
- O Decreto nº 8.426/2015 restabelece as alíquotas de 0,65% para o PIS/PASEP e de 4% para a COFINS sobre receitas financeiras das empresas do regime não cumulativo.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · Aula 03 (Manuais fiscais e tributários) · material de 2024; conferir valores atuais
