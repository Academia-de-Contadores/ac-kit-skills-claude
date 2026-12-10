---
codigo: FIS-80
titulo: "Planilha | Simulador tributário"
departamento: Fiscal
skill_executora: ac-fiscal
nivel: E2
onda: 2
fonte_notion: 7135eecff0088392a01b81307c9dc79b
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "quando precisar estimar os impostos de uma empresa de serviços ou de comércio no Lucro Presumido ou no Lucro Real"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "faturamento bruto do período a simular, por atividade (serviços ou comércio)"
      origem: cliente
      formato: "planilha (JSON ou CSV)"
      obrigatorio: true
      muda_resultado: true
    - documento: "regime a simular (Lucro Presumido ou Lucro Real)"
      origem: contadora
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: "no comércio: valor do ICMS apurado"
      origem: sistema
      formato: "relatório do Domínio"
      obrigatorio: false
      muda_resultado: true
    - documento: "no Lucro Real: lucro bruto da DRE e base do adicional de IRPJ"
      origem: sistema
      formato: "DRE do Domínio"
      obrigatorio: false
      muda_resultado: true
    - documento: "número de meses do período, para o limite do adicional"
      origem: contadora
      formato: "número de 1 a 3 (Presumido) ou 1 a 12 (Real)"
      obrigatorio: true
      muda_resultado: true
    - documento: "alíquota de ISS do município e do ICMS do estado, conferidas"
      origem: contadora
      formato: "alíquota conferida"
      obrigatorio: false
      muda_resultado: true
  entrevista:
    - "o período é mensal ou trimestral?"
    - "a empresa é de serviço ou comércio?"
    - "o regime a simular é Presumido ou Real?"
    - "há DRE do período?"
    - "a simulação é para 2026 ou já considera 2027?"
  pare_se:
    - "o ano da simulação é 2027 (a planilha ainda não traz CBS, IBS nem a presunção majorada: usar só para 2026 e marcar como estimativa, conforme o aviso; o simulador_tributario.py de 2027 também deixa CBS e IBS fora da conta)"
    - "faltar DRE para o Lucro Real"
    - "a planilha tem erros marcados no POP (ICMS e total digitados na aba de comércio, título repetido e total sem o IRPJ adicional no Lucro Real) e eles não foram corrigidos"
    - "a alíquota de ISS ou ICMS não foi conferida"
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
    descricao: "tributos do Lucro Presumido e do Lucro Real em 2026, por atividade, marcados como ESTIMATIVA (simulador_tributario.py); recusa 2027 até existir a tabela da CBS"
  meio:
    tipo: script
    caminho: "scripts/simulador_tributario.py"
  preparo:
    - item: pasta_escritorio
      para: "guardar a simulação e as premissas em Clientes/<cliente>/<AAAA-MM>/FIS-80/"
    - item: cadastro_cliente
      para: "ler regime, atividade e município do cliente"
    - item: dado
      para: "entrada da simulação: início, meses, receitas por atividade e alíquotas conferidas"
      modelo: "modelos/simulacao-presumido.exemplo.json"
  entrega: "planilha do simulador preenchida por regime e atividade, com total de impostos, obrigações a entregar e as premissas, marcada como ESTIMATIVA, para a contadora conferir; qualquer proposta ao cliente só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova o texto e os valores antes de qualquer envio ao cliente"
  evidencia:
    - "planilha preenchida salva na pasta do cliente com data, regime e ano da simulação e a marcação de estimativa"
  reverificar_em: "2026-12-31"
  casos_de_borda:
    - "receita que passa do limite do adicional de IRPJ"
    - "empresa com serviço e comércio juntos"
    - "lucro real com prejuízo"
    - "ISS ou ICMS com alíquota diferente da padrão"
    - "simulação para 2027 com CBS"
  caso_teste: "evaluations/casos/FIS-80.md"
  passa_para: "FIS-79 (relatório de planejamento tributário) e FIS-74 ou FIS-76 (consulta de regras)"
  executora: ac-fiscal
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, gate_humano, evidencia, reverificar_em, casos_de_borda, caso_teste, passa_para]
---

# FIS-80 · Planilha | Simulador tributário

> **Atualização de legislação (30/11/2026)**
>
> O simulador precisa de: presunção majorada da LC 224/2025 acima de R$ 5 milhões; IRRF de 10% sobre dividendos acima de R$ 50 mil/mês (Lei 15.270/2025); e, para 2027, CBS no lugar de PIS/Cofins (referência de 11,3% do TCU, cobrada 11,2%, pendente do Senado até 15/12/2026) e IBS de 0,1%. Até atualizar a planilha, usar só para 2026 e marcar o resultado como estimativa.
>
> - **JCP (atualizado em 10/12/2026):** o IRRF sobre juros sobre capital próprio é de **17,5%** desde 01/01/2026 (Lei 9.249/1995, art. 9º, § 2º, com a LC 224/2025; `fiscal:FIS-KB-022`). O simulador_tributario.py calcula com `jcp`.
> - **Tabela de 2027 (10/12/2026):** o simulador_tributario.py usa `dados/presumido-real-2027.json` para períodos de 2027: calcula IRPJ e CSLL, deixa CBS e IBS fora da conta (LACUNA DE FONTE OFICIAL até a resolução do Senado) e suspende a comparação com o Simples.
>
> Base: `references/legislacao-vigente.md` desta skill.

> **Como a IA ajuda neste POP:** a IA monta a entrada da simulação com o cadastro e os números do cliente, roda o simulador_tributario.py (que já corrige os erros da planilha antiga, como o total sem o adicional do IRPJ no Lucro Real) e entrega a simulação marcada como ESTIMATIVA. Para 2027 o script calcula só IRPJ e CSLL e deixa CBS e IBS fora da conta (alíquota da CBS pendente), sem comparar com o Simples; proposta ao cliente só com o ok da contadora.

## Passo a passo (texto do POP da Day)

> **Objetivo:** calcular os impostos de uma empresa no Lucro Presumido e no Lucro Real, para serviços e para comércio, e ver quais obrigações ela terá de entregar.

### Informações do processo

- **Processo:** Simulação tributária (calculadora do Lucro Presumido e do Lucro Real)
- **Departamento:** Fiscal
- **Tipo:** Planilha · **Recorrência:** Por demanda
- **Quando usar:** quando precisar estimar os impostos de uma empresa de serviços ou de comércio no Lucro Presumido ou no Lucro Real
- **Sistemas e portais:** planilha Excel
- **Fonte:** PLANILHA - SIMULADOR TRIBUTÁRIO.xlsx · Contabilidade Estruturada, Aula 12 (Fiscal parte 1)

### Como a planilha está organizada

São quatro abas, uma por regime e atividade. Em todas, o bloco **Impostos / Alíquotas** traz as alíquotas usadas no cálculo, a coluna ao lado responde **Quais obrigações tenho que entregar?** e o resultado termina em **Total impostos**. As alíquotas que vêm preenchidas são estas:

| Linha | LP - Serviços | LP - Comércio | LR - Comércio | LR - Serviços |
| --- | --- | --- | --- | --- |
| ISS | 5% | — | — | 5% (verificar legislação municipal) |
| ICMS | — | 12% (verificar legislação estadual) | 12% (verificar legislação estadual) | — |
| PIS | 0,65% | 0,65% | 1,65% | 1,65% |
| COFINS | 3% | 3% | 7,6% | 7,6% |
| IRPJ | presunção 32%; 15% + adicional 10% | presunção 8%; 15% + adicional 10% | levantar o lucro real na DRE; 15% + adicional 10% | levantar o lucro real na DRE; 15% + adicional 10% |
| CSLL | presunção 32%; 9% | presunção 12%; 9% | levantar o lucro real na DRE; 9% | levantar o lucro real na DRE; 9% |

---

### 1. Aba Lucro Presumido - Serviços

- **Título na planilha:** Calculadora do Lucro Presumido - Serviços.
- **O que preencher:** o **Faturamento bruto**.
- **O que a planilha calcula:** ISS, PIS e COFINS sobre o faturamento; base de cálculo do IRPJ (32% do faturamento) e IRPJ (15%); base do IRPJ adicional (base do IRPJ menos R\$ 20.000) e IRPJ adicional (10%); base de cálculo da CSLL (32%) e CSLL (9%); e o **Total impostos**, que soma todos eles.
- **Quais obrigações tenho que entregar?** SPED Contribuições; encerramento mensal do ISS; DCTFWeb a cada 3 meses, se for trimestral; ECD anual; ECF anual.

---

### 2. Aba Lucro Presumido - Comércio

- **Título na planilha:** Calculadora do Lucro Presumido - Comércio.
- **O que preencher:** o **Faturamento bruto** e o valor do **ICMS**, que nesta aba não tem fórmula.
- **O que a planilha calcula:** PIS e COFINS sobre o faturamento; base de cálculo do IRPJ (8%) e IRPJ (15%); base do IRPJ adicional (base do IRPJ menos R\$ 60.000) e IRPJ adicional (10%); base de cálculo da CSLL (12%) e CSLL (9%). O **Total impostos** desta aba está digitado, sem fórmula.
- **Comparação com o Simples Nacional:** abaixo do total, a aba tem as linhas **Simples Nacional**, **Economia** (Simples Nacional menos o total de impostos), **INSS patronal**, **Economia real** (economia menos o INSS patronal) e **Contabilidade**. Os valores dessas linhas são digitados.
- **Quais obrigações tenho que entregar?** SPED Contribuições; SPED Fiscal; DCTFWeb a cada 3 meses, se for trimestral; ECD anual; ECF anual.

---

### 3. Aba Lucro Real - Comércio

- **Título na planilha:** Calculadora do Lucro Presumido - Comércio (o título repete o da aba do Lucro Presumido).
- **O que preencher:** o **Faturamento bruto** e o **Lucro bruto** levantado na DRE.
- **O que a planilha calcula:** ICMS, PIS e COFINS sobre o faturamento; IRPJ (15%) e CSLL (9%) sobre o lucro bruto; IRPJ adicional (10%) sobre a base do adicional, que é digitada; e o **Total impostos** (ICMS + PIS + COFINS + IRPJ + CSLL).
- **Quais obrigações tenho que entregar?** SPED Contribuições; SPED Fiscal; encerramento mensal do ISS; DCTFWeb a cada 3 meses, se for trimestral; ECD anual; ECF anual.

---

### 4. Aba Lucro Real - Serviços

- **Título na planilha:** Calculadora do Lucro Presumido - Serviços (o título repete o da aba do Lucro Presumido).
- **O que preencher:** o **Faturamento bruto** e o **Lucro bruto** levantado na DRE.
- **O que a planilha calcula:** ISS, PIS e COFINS sobre o faturamento; IRPJ (15%) e CSLL (9%) sobre o lucro bruto; IRPJ adicional (10%) sobre a base do adicional, que é digitada; e o **Total impostos** (ISS + PIS + COFINS + IRPJ + CSLL).
- **Quais obrigações tenho que entregar?** SPED Contribuições; SPED Fiscal; encerramento mensal do ISS; DCTFWeb a cada 3 meses, se for trimestral; ECD anual; ECF anual.

---

### Pontos de atenção

- Aviso que aparece em todas as abas: "Atenção: o limite do IRPJ é 20K mensal, multiplique pela quantidade de meses que você está calculando e verifique se terá que pagar IRPJ adicional".
- ICMS: verificar a legislação estadual. ISS no Lucro Real: verificar a legislação municipal.

### Versão em PDF

(anexo no Notion)

> **Controle:** Revisar: na aba LP - Comércio, o ICMS e o total de impostos estão digitados (não recalculam); nas abas do Lucro Real, o título diz Lucro Presumido e o total não soma o IRPJ adicional · Aula 12 (Fiscal parte 1)
