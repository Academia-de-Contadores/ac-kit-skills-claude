---
codigo: FIS-75
titulo: "Guia | Lucro Presumido para prestação de serviços"
departamento: Fiscal
skill_executora: ac-fiscal
nivel: E0
onda: 2
fonte_notion: 9695eecff00882bcabf401ec85100178
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "ao orientar o cliente prestador de serviços sobre o Lucro Presumido; o modelo traz espaço para o nome do cliente e para a assinatura do escritório"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: [presumido]
    condicoes: [presta_servico]
  entradas:
    - documento: "nome do cliente e do escritório (nome, CNPJ e CRC) para o modelo"
      origem: escritorio
      formato: "cadastro do cliente e do escritório (JSON)"
      obrigatorio: true
      muda_resultado: false
    - documento: "faturamento mensal e trimestral da empresa de serviços (por mês e acumulado do ano)"
      origem: cliente
      formato: "planilha (JSON ou CSV)"
      obrigatorio: true
      muda_resultado: true
    - documento: "alíquota de ISS do município e se há retenção"
      origem: contadora
      formato: "alíquota conferida"
      obrigatorio: true
      muda_resultado: true
    - documento: "regime atual e se o Simples deixou de ser permitido"
      origem: escritorio
      formato: "cadastro do cliente (JSON)"
      obrigatorio: true
      muda_resultado: true
    - documento: "vencimentos do exercício, conferidos"
      origem: contadora
      formato: "datas conferidas"
      obrigatorio: false
      muda_resultado: false
  entrevista:
    - "qual o faturamento do trimestre e do ano?"
    - "a receita passa do limite da presunção majorada?"
    - "qual o município e a alíquota de ISS?"
    - "há retenções nas notas?"
    - "qual o mês do pagamento do trimestre?"
  pare_se:
    - "a empresa ainda pode estar no Simples (decidir regime é com a contadora, pelo FIS-10 ou diagnóstico)"
    - "o faturamento do guia está desatualizado"
    - "a conta do ISS no exemplo do guia tem diferença de centavos e deve ser refeita (o POP marca Revisar)"
    - "o percentual da LC 224/2025 ou do IRRF sobre lucros não foi conferido"
    - "a CBS de 2027 entra no cálculo"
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
    - id: "comum:FED-58"
      sustenta: "STF, liminar nas ADIs 7912 e 7914: prazo para aprovar a distribuição dos lucros de 2025 sem o IRRF novo prorrogado para 31/01/2026 (referendo sem resultado confirmado)"
      vigencia: "26/12/2025"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/simulador_tributario.py"
    dados:
      - "dados/presumido-real-2026.json"
      - "dados/presumido-real-2027.json"
    descricao: "quadro do trimestre (IRPJ com adicional, CSLL, PIS, Cofins e ISS) com a presunção majorada acima de R$ 5 milhões por ano (simulador_tributario.py); reproduz o exemplo do guia com o ISS corrigido para R$ 44.466,82"
  meio:
    tipo: modelo
    caminho: "modelos/FIS-75-guia-presumido-servicos.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar o guia personalizado e a planilha de cálculo em Clientes/<cliente>/<AAAA-MM>/FIS-75/"
    - item: cadastro_cliente
      para: "ler nome, CNPJ, município e atividade do cliente e os dados do escritório"
    - item: dado
      para: "receitas do trimestre por mês e alíquota do ISS conferida"
      modelo: "modelos/simulacao-presumido.exemplo.json"
  entrega: "guia personalizado do cliente em PDF (nome do cliente e do escritório) com o quadro de impostos mensais e trimestrais, o cálculo do trimestre com as premissas, a comparação com a presunção majorada e a recomendação de provisão mensal, para a contadora conferir e assinar; o envio ao cliente só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova o texto e os valores antes de qualquer envio ao cliente"
  evidencia:
    - "PDF do guia assinado salvo na pasta do cliente com a planilha de cálculo anexa"
  reverificar_em: "2026-12-31"
  casos_de_borda:
    - "receita acima do limite do trimestre (presunção de 35,2% sobre o excedente)"
    - "empresa recém-aberta com limite proporcional"
    - "ISS retido pelo tomador"
    - "ISS com alíquota diferente de 5%"
    - "passagem do Simples para o Presumido no meio do ano"
  caso_teste: "evaluations/casos/FIS-75.md"
  passa_para: "FIS-33 (guias de PIS, Cofins e CSLL) e controle de pagamentos trimestrais do cliente"
  executora: ac-fiscal
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, gate_humano, evidencia, reverificar_em, casos_de_borda, caso_teste, passa_para]
---

# FIS-75 · Guia | Lucro Presumido para prestação de serviços

> **Atualização de legislação (30/11/2026)**
>
> - **LC 224/2025 (presunção majorada):** vale para o IRPJ desde **01/01/2026** e para a CSLL desde **01/04/2026**, sobre a receita que passar de R$ 5 milhões no ano (R$ 1,25 milhão por trimestre, proporcional). No 1º trimestre de 2026 a CSLL ainda usou 32% sobre toda a receita. O "202C" do original foi corrigido abaixo.
> - **Lei 15.270/2025:** distribuição de lucros acima de R$ 50 mil por mês à mesma pessoa física tem IRRF de 10% desde 01/01/2026. Lucros de até 2025 com distribuição aprovada até **31/01/2026** ficam fora (prazo prorrogado de 31/12/2025 por liminar do STF nas ADIs 7912 e 7914, `comum:FED-58`; o referendo do Plenário não tinha resultado confirmado em 10/12/2026: conferir antes de orientar).
> - **PIS (0,65%) e Cofins (3%)** valem até dezembro/2026; a partir de 01/01/2027 entra a CBS (referência de 11,3% calculada pelo TCU, pendente de resolução do Senado até 15/12/2026).
> - **Tabela de 2027 (10/12/2026):** o simulador_tributario.py usa `dados/presumido-real-2027.json` para períodos de 2027: calcula IRPJ e CSLL, deixa CBS e IBS fora da conta (LACUNA DE FONTE OFICIAL até a resolução do Senado) e suspende a comparação com o Simples.
>
> Base: `references/legislacao-vigente.md` desta skill.

> **Como a IA ajuda neste POP:** a IA roda o simulador_tributario.py com o faturamento do trimestre (inclusive a presunção majorada da LC 224/2025) e preenche o guia do cliente com o quadro mensal e trimestral e a provisão recomendada. Vencimentos não estão na base: a contadora confere. CBS e IBS de 2027 ficam fora (o script calcula só IRPJ e CSLL em 2027 e avisa); o guia só vai ao cliente assinado e com o ok da contadora.

## Passo a passo (texto do POP da Day)

> **Objetivo:** explicar ao cliente prestador de serviços como funciona o Lucro Presumido (base de presunção, presunção majorada, adicional de IRPJ, impostos, vencimentos e exemplo de cálculo) e orientar a organização dos pagamentos.

### Informações do processo

- **Processo:** Guia completo do Lucro Presumido para clientes prestadores de serviços (modelo para enviar ao cliente)
- **Departamento:** Fiscal
- **Tipo:** Manual ou guia · **Recorrência:** Por demanda
- **Quando usar:** ao orientar o cliente prestador de serviços sobre o Lucro Presumido; o modelo traz espaço para o nome do cliente e para a assinatura do escritório
- **Sistemas e portais:** o guia não cita sistemas
- **Fonte:** DOC - GUIA COMPLETO LUCRO PRESUMIDO - PRESTAÇÃO DE SERVIÇOS PARA CLIENTES.docx · Contabilidade Estruturada, Aula 15 (Fiscal parte 4)

---

**Guia Completo – Lucro Presumido (Prestação de Serviços)** *NOME DO CLIENTE*

### 1. O que é o Lucro Presumido?

O Lucro Presumido é um regime tributário utilizado por empresas que faturam até R\$ 78 milhões por ano. Nesse regime, o governo presume um percentual de lucro sobre o faturamento da empresa, e os impostos são calculados com base nessa presunção.

---

### 2. Base de presunção para serviços

Para empresas de prestação de serviços, a base de presunção geralmente é de 32% sobre o faturamento bruto.

**Exemplo:** se a empresa fatura R\$ 10.000,00 no mês, a base presumida será de R\$ 3.200,00 (32%).

***Ponto importante: a Base de Presunção é aplicada somente para o IRPJ e a CSLL.***

---

### 3. Base de presunção majorada

*(LC 224/2025: vale para o IRPJ desde 01/01/2026 e para a CSLL desde 01/04/2026. Atualizado em 30/11/2026; o original trazia o ano ilegível “202C”.)*

Normalmente, para empresas prestadoras de serviços, utiliza-se o percentual de 32% sobre o faturamento para determinar o lucro presumido. No entanto, com a regra da presunção majorada, esse cálculo passa a ser feito de forma “dividida”.

Funciona assim: existe um limite de faturamento dentro do trimestre que continua sendo tributado com a presunção de 32%. Porém, o valor que ultrapassar esse limite passa a ter um percentual maior de presunção, que no caso apresentado é de 35,20%.

Na prática, isso significa que:

- Uma parte da receita é tributada normalmente (32%)
- A outra parte, que excede o limite, é tributada com um percentual maior (35,20%)

Esse aumento no percentual faz com que a base de cálculo dos impostos fique maior, mesmo que o faturamento da empresa não tenha mudado. Como consequência, o valor do IRPJ também aumenta.

**Exemplo prático:** se a empresa faturar acima do limite estabelecido no trimestre:

- Até o limite: aplica-se 32%
- Sobre o excedente: aplica-se 35,20%

Ou seja, o governo passa a considerar que a empresa teve um lucro maior sobre a parte excedente do faturamento, elevando a carga tributária de forma gradual.

---

### 4. Imposto adicional de IRPJ

O adicional de IRPJ é um valor extra que a empresa paga quando o lucro ultrapassa um determinado limite definido pela legislação.

Funciona assim: além da alíquota normal de 15% de IRPJ, existe um adicional de 10% que incide sobre a parcela do lucro que exceder R\$ 20.000,00 por mês. Como no Lucro Presumido a apuração do IRPJ é trimestral, esse limite é proporcional ao trimestre, ou seja, R\$ 60.000,00 por trimestre.

Na prática, primeiro é calculado o IRPJ com a alíquota de 15% sobre a base de cálculo (lucro presumido). Em seguida, verifica-se se esse valor ultrapassa R\$ 60.000,00 no trimestre. Caso ultrapasse, aplica-se mais 10% apenas sobre o valor excedente.

**Exemplo prático:** se a base de cálculo do trimestre for de R\$ 200.000,00:

- Até R\$ 60.000,00: aplica-se apenas 15%;
- Sobre os R\$ 140.000,00 excedentes: aplica-se o adicional de 10%.

Ou seja, o adicional não incide sobre todo o valor, apenas sobre o que ultrapassar o limite.

Esse mecanismo faz com que empresas com maior lucratividade paguem um pouco mais de imposto, mantendo uma certa progressividade na tributação.

---

### 5. Impostos no Lucro Presumido

| Imposto | Base de presunção | Alíquota |
| --- | --- | --- |
| IRPJ | 32% do faturamento | 15% + adicional de 10% (sobre lucro acima de R\$ 20 mil/mês) |
| CSLL | 32% do faturamento | 9% |
| PIS | Faturamento total | 0,65% |
| COFINS | Faturamento total | 3% |
| ISS | Faturamento total | 5% |

---

### 6. Impostos mensais

Os seguintes impostos são pagos mensalmente:

- PIS (0,65%)
- COFINS (3%)
- ISS (5%)

---

### 7. Impostos trimestrais

Os seguintes impostos são apurados a cada trimestre:

- IRPJ
- CSLL

Os trimestres são divididos em: 1º trimestre: jan a mar; 2º trimestre: abr a jun; 3º trimestre: jul a set; 4º trimestre: out a dez.

---

### 8. Vencimentos

- PIS/COFINS: até o dia 25 do mês seguinte
- ISS: até o dia 20 do mês seguinte
- IRPJ/CSLL: último dia útil do mês seguinte ao trimestre

Vale ressaltar que, caso a data de vencimento caia em um final de semana ou feriado, o pagamento será antecipado para o dia útil anterior.

---

### 9. Exemplos práticos dos impostos enviados em abril/2026

**Faturamento mensal (03/2026):** R\$ 889.336,41

- **PIS:** R\$ 889.336,41 × 0,65% = **R\$ 5.780,69**
- **COFINS:** R\$ 889.336,41 × 3% = **R\$ 26.680,09**
- **ISS:** R\$ 889.336,41 × 5% = **R\$ 44.466,79**

**Faturamento trimestral (01/01/2026 a 31/03/2026):** R\$ 2.094.800,20

**CSLL**

- Base de presunção (32%): R\$ 2.094.800,20 × 32% = R\$ 670.336,06
- R\$ 670.336,06 × 9% = **R\$ 60.330,25**

**IRPJ**

Receita dividida conforme regra de presunção/majorada:

- **Até o limite (32%):** R\$ 1.250.000,00 × 32% = R\$ 400.000,00
- **Excedente (35,20%):** R\$ 844.800,20 × 35,20% = R\$ 297.369,67

**Base total:** R\$ 697.369,67

**Cálculo IRPJ (15%):** R\$ 697.369,67 × 15% = R\$ 104.605,45

**Adicional de IRPJ (10%), aplicado somente sobre o que ultrapassar R\$ 60.000,00 no trimestre:**

- **Excedente:** R\$ 697.369,67 – R\$ 60.000,00 = R\$ 637.369,67
- **Adicional:** R\$ 637.369,67 × 10% = R\$ 63.736,97

**Total de IRPJ:** R\$ 104.605,45 + R\$ 63.736,97 = R\$ 168.342,42

**Pagamentos do mês de abril:**

- PIS: R\$ 5.780,69
- COFINS: R\$ 26.680,09
- ISS: R\$ 44.466,79
- IRPJ (15% + adicional): R\$ 168.342,42
- CSLL: R\$ 60.330,25

**TOTAL A PAGAR EM ABRIL: R\$ 305.600,24**

---

### 10. Planejamento tributário e organização dos impostos

Como os impostos de IRPJ e CSLL são apurados trimestralmente, é comum que o valor a ser pago em determinados meses (como abril) seja mais elevado, pois contempla todo o acumulado do trimestre.

Para evitar esse impacto no caixa, recomendamos que seja feita uma provisão mensal desses impostos. Ou seja, ao invés de enxergar o IRPJ e a CSLL apenas no momento do pagamento, o ideal é simular mês a mês o valor proporcional e reservar esse montante.

Dessa forma, a empresa mantém uma organização financeira mais saudável, evitando surpresas e garantindo previsibilidade no fluxo de caixa.

---

### 11. Sobre o regime tributário

Considerando o nível de faturamento apresentado, é importante destacar que a empresa não pode permanecer no Simples Nacional, pois ultrapassa o limite permitido por esse regime.

Nesse cenário, a migração para o Lucro Presumido passa a ser obrigatória e, além disso, se mostra uma alternativa mais adequada para empresas com esse volume de receita.

Isso porque o Lucro Presumido oferece uma estrutura tributária mais compatível com empresas em crescimento, permitindo maior controle e previsibilidade dos impostos, especialmente quando bem planejado.

---

### 12. Resumo estratégico

- IRPJ e CSLL são trimestrais → podem gerar picos de pagamento;
- A provisão mensal evita impacto no caixa;
- Pelo faturamento atual, o Simples Nacional não é mais permitido;
- O Lucro Presumido passa a ser o regime adequado e mais estratégico.

Essa organização permite que a empresa cresça com segurança e controle financeiro.

*(ASSINATURA DIGITAL)*

***NOME DO ESCRITÓRIO***

***CNPJ***

***CRC***

---

### Versão em PDF

(anexo no Notion)

> **Controle:** Revisar: o ano da regra da presunção majorada está ilegível no original (“202C”); no exemplo, o ISS de 5% sobre R\$ 889.336,41 dá R\$ 44.466,82 e o documento traz R\$ 44.466,79 · Aula 15 (Fiscal parte 4) · material de 2026; conferir valores atuais
