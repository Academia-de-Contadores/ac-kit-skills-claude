---
codigo: FIS-51
titulo: "Apresentação | Imposto de Renda Pessoa Física 2026"
departamento: Fiscal
skill_executora: ac-irpf
nivel: E0
onda: 2
fonte_notion: 5445eecff00883f093b10137ee05e6ae
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "no início do período de entrega da declaração do IRPF, para orientar os clientes"
  aplica_a:
    periodicidade: anual
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "ano-exercício e ano-base da declaração"
      origem: contadora
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: "datas de início e fim do prazo de entrega no exercício, conferidas no site da Receita"
      origem: contadora
      formato: "planilha (CSV) com a fonte de cada valor"
      obrigatorio: true
      muda_resultado: true
    - documento: "limites de obrigatoriedade, valor da multa mínima e número máximo de parcelas do exercício, conferidos na Receita"
      origem: contadora
      formato: "planilha (CSV) com a fonte de cada valor"
      obrigatorio: true
      muda_resultado: true
    - documento: "canal de atendimento e nome do escritório para o último slide"
      origem: escritorio
      formato: texto
      obrigatorio: true
      muda_resultado: false
    - documento: "lista de clientes a avisar"
      origem: escritorio
      formato: "cadastro dos clientes"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "para qual exercício é a apresentação?"
    - "quais clientes recebem?"
    - "qual o canal de envio de documentos?"
    - "há mudança de regra neste ano (limites, faixa de isenção, programa)?"
  pare_se:
    - "datas, limites, multa ou parcelas não foram conferidos no site da Receita para o exercício (o POP é material de 2026 e manda conferir valores atuais)"
    - "o texto fala de faixa de isenção sem conferir a norma"
    - "a apresentação traria nome ou dado de cliente"
  fontes:
    - id: "fiscal:FIS-KB-022"
      sustenta: "Lei 9.250/1995 (IRPF): rendimentos, deduções e declaração da pessoa física; Lei 9.249/1995 (IRPJ e CSLL)"
      vigencia: "compiladas, em vigor"
    - id: "fiscal:FIS-KB-014"
      sustenta: "Lei 15.270/2025: tributação de dividendos e IR mínimo da pessoa física (IRPFM)"
      vigencia: "desde 01/01/2026"
    - id: "fiscal:FIS-KB-036"
      sustenta: "Perguntas e Respostas da Receita, inclusive o da DIRPF do exercício, que a contadora confere a cada temporada"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: modelo
    caminho: "modelos/FIS-51-apresentacao-irpf.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar a apresentação atualizada e o registro do envio em Escritorio/IRPF/<AAAA>/FIS-51/"
    - item: dado
      para: "valores do exercício conferidos no site da Receita (prazo, limites, multa e quotas), com a fonte de cada um"
      modelo: "modelos/FIS-51-valores-exercicio.exemplo.csv"
  entrega: "apresentação de 8 slides atualizada para o exercício (prazo, quem precisa declarar, documentos, imposto a pagar, multa e envio dos documentos) com os valores conferidos e mensagem de envio por WhatsApp ou e-mail; o envio à carteira só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova o texto e os valores antes de qualquer envio ao cliente"
  evidencia:
    - "arquivo da apresentação salvo com a data de atualização e a fonte de cada valor, mais o registro do envio aos clientes"
  reverificar_em: "2027-02-01"
  casos_de_borda:
    - "cliente que não é obrigado a declarar mas quer declarar"
    - "cliente com renda no exterior ou em bolsa"
    - "mudança de prazo pela Receita"
    - "cliente que já mandou os documentos"
    - "troca de exercício sem atualizar os valores"
  caso_teste: "evaluations/casos/FIS-51.md"
  passa_para: "FIS-52 (checklist de documentos) e FIS-20 (operação da temporada)"
  executora: ac-irpf
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, gate_humano, evidencia, reverificar_em, casos_de_borda, caso_teste, passa_para]
---

# FIS-51 · Apresentação | Imposto de Renda Pessoa Física 2026

> **Como a IA ajuda neste POP:** a IA atualiza os 8 slides com os valores do exercício que a contadora conferiu no site da Receita (sem reaproveitar números de 2026), marca a fonte de cada valor e escreve a mensagem de envio. Sem nome ou dado de cliente na apresentação; o envio à carteira só com o ok da contadora.

## Passo a passo (texto do POP da Day)

> **Objetivo:** orientar o cliente sobre a entrega da Declaração de Imposto de Renda Pessoa Física 2026 (prazo, quem precisa declarar, documentos, imposto a pagar, multa e envio dos documentos), para que o escritório possa elaborar a declaração com segurança e dentro do prazo.

### Informações do processo

- **Processo:** Comunicado ao cliente sobre a Declaração de Imposto de Renda Pessoa Física 2026 (ano-base 2025)
- **Departamento:** Fiscal
- **Tipo:** Apresentação · **Recorrência:** Anual
- **Quando usar:** no início do período de entrega da declaração do IRPF, para orientar os clientes
- **Sistemas e portais:** canal de atendimento do escritório (não nomeado no material)
- **Fonte:** PDF - IMPOSTO DE RENDA 2026.pdf · Contabilidade Estruturada, Aula 15 (Fiscal parte 4)

---

### Slide 1 — Imposto de Renda 2026

Prezado Cliente,

Iniciamos o período de entrega da **Declaração de Imposto de Renda Pessoa Física – IRPF 2026**, referente aos rendimentos do ano de **2025**.

Para que possamos elaborar sua declaração com segurança e dentro do prazo, seguem algumas orientações importantes.

---

### Slide 2 — 📅 Prazo de entrega

O prazo para envio da declaração é:

**23 de março até 29 de maio de 2026.**

Recomendamos enviar seus documentos **o quanto antes**, evitando atrasos e possíveis multas.

- **Enviar documentos:** envie o quanto antes
- **Declaração:** submeter até 29 mai 2026

Quanto antes você enviar seus documentos, mais tranquilo será o processo de elaboração da sua declaração.

---

### Slide 3 — 📌 Quem precisa declarar

Deve declarar o Imposto de Renda quem, em 2025:

- **Rendimentos tributáveis:** recebeu rendimentos tributáveis **acima de R\$ 35.584**
- **Rendimentos isentos:** recebeu rendimentos isentos **acima de R\$ 200.000**
- **Bens e patrimônio:** possuía **bens superiores a R\$ 800.000** em 31/12/2025
- **Bolsa de valores:** realizou **operações em bolsa de valores**
- **Ganho de capital:** teve **ganho de capital na venda de bens** (imóveis, veículos etc.)
- **Exterior:** possui **investimentos ou rendimentos no exterior**

---

### Slide 4 — 📄 Documentos necessários

Para elaboração da declaração, solicitamos:

- **Documentos pessoais**
  - CPF
  - Endereço atualizado
  - Dados bancários para restituição
- **Informes de rendimentos**
  - Empresas
  - Bancos
  - Corretoras
  - Previdência privada
  - Aposentadoria
- **Despesas dedutíveis**
  - Despesas médicas
  - Plano de saúde
  - Educação
  - Previdência privada
- **Bens e patrimônio**
  - Imóveis
  - Veículos
  - Aplicações financeiras
  - Participações em empresas
  - Criptomoedas

---

### Slide 5 — 💰 Imposto a pagar

Caso a declaração gere imposto:

**8 parcelas**

- Pode ser pago em **até 8 parcelas**

---

### Slide 6 — ⚠️ Multa por atraso

Quem é obrigado a declarar e não entrega dentro do prazo pode pagar multa mínima de:

**R\$ 165,74**

Não deixe para a última hora! Envie seus documentos com antecedência para evitar multas e garantir que sua declaração seja entregue dentro do prazo.

---

### Slide 7 — 📩 Envio dos documentos

Pedimos que os documentos sejam enviados preferencialmente de forma **digital**, através do nosso canal de atendimento.

Caso tenha dúvidas, nossa equipe está à disposição para orientar.

- **Envio digital:** envie seus documentos de forma digital pelo nosso canal de atendimento, com praticidade e segurança.
- **Suporte disponível:** nossa equipe está à disposição para orientar em caso de dúvidas durante todo o processo.

---

### Slide 8 — Soluconte Contabilidade Consultoria.

Dayane Borges – CEO Soluconte.

---

### Pontos de atenção

- Recomendamos enviar seus documentos o quanto antes, evitando atrasos e possíveis multas.
- Quem é obrigado a declarar e não entrega dentro do prazo pode pagar multa mínima de R\$ 165,74.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · Aula 15 (Fiscal parte 4) · material de 2026; conferir valores atuais
