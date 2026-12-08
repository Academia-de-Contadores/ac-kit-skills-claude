---
codigo: FIS-52
titulo: "Checklist | Documentos para o Imposto de Renda"
departamento: Fiscal
skill_executora: ac-irpf
nivel: E2
onda: 2
fonte_notion: b6d5eecff00882cebcaa01344b625c11
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "a cada declaração do Imposto de Renda Pessoa Física de um cliente, para pedir os documentos"
  aplica_a:
    periodicidade: anual
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "lista de clientes que vão declarar no exercício"
      origem: escritorio
      formato: "planilha (CSV)"
      obrigatorio: true
      muda_resultado: true
    - documento: "declaração do ano anterior de cada cliente, quando feita por outro profissional"
      origem: cliente
      formato: "arquivo da declaração ou recibo (PDF)"
      obrigatorio: false
      muda_resultado: true
    - documento: "canal e e-mail do escritório para receber os documentos"
      origem: escritorio
      formato: texto
      obrigatorio: true
      muda_resultado: false
    - documento: "dados dos dependentes e dos bens quando o cliente já mandou"
      origem: cliente
      formato: "documentos (PDF)"
      obrigatorio: false
      muda_resultado: true
    - documento: "o cliente entra no gov.br com ele mesmo ou a contadora usa procuração (nunca pedir login e senha do gov.br, apesar de o texto do POP original listar esse item)"
      origem: cliente
      formato: "resposta do cliente"
      obrigatorio: true
      muda_resultado: true
  entrevista:
    - "o cliente declarou no ano anterior com o escritório?"
    - "tem dependentes, aluguéis, bens vendidos ou comprados?"
    - "recebe de mais de uma fonte pagadora?"
    - "tem renda como PJ ou autônomo?"
  pare_se:
    - "a lista pede login e senha do gov.br (não pedir; usar procuração ou o cliente logado)"
    - "o cliente manda documentos fora do canal seguro"
    - "faltam documentos essenciais (informes e comprovantes de bens)"
    - "caso complexo (ganho de capital, exterior, bolsa)"
  fontes:
    - id: "fiscal:FIS-KB-022"
      sustenta: "Lei 9.250/1995 (IRPF): rendimentos, deduções e declaração da pessoa física; Lei 9.249/1995 (IRPJ e CSLL)"
      vigencia: "compiladas, em vigor"
    - id: "fiscal:FIS-KB-014"
      sustenta: "Lei 15.270/2025: tributação de dividendos e IR mínimo da pessoa física (IRPFM)"
      vigencia: "desde 01/01/2026"
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/triagem_irpf.py"
    dados:
      - "dados/irpf-2026.json"
    descricao: "perfil do cliente, obrigatoriedade com regra e fonte (critério sem fonte não é decidido) e lista de documentos por perfil, sem item repetido (triagem_irpf.py da ac-irpf)"
  meio:
    tipo: modelo
    caminho: "modelos/FIS-52-lista-documentos.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar a lista personalizada e a mensagem de pedido em Clientes/<cliente>/<AAAA-MM>/FIS-52/"
    - item: dado
      para: "clientes que vão declarar, com declaração anterior, acesso (procuração ou o cliente logado), dependentes e o que já mandaram"
      modelo: "modelos/FIS-52-clientes-irpf.exemplo.csv"
    - item: dado
      para: "questionário de triagem respondido pelo cliente (fontes de renda, fatos do ano, dependentes, despesas e bens)"
      como_obter: "a IA gera o questionário em branco com triagem_irpf.py modelo (ac-irpf) e o cliente responde pelo canal seguro"
      obrigatorio: false
  entrega: "lista de documentos personalizada por cliente, com os itens já recebidos marcados e os que faltam destacados, mais a mensagem pronta de pedido; o envio ao cliente só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova o texto e os valores antes de qualquer envio ao cliente"
  evidencia:
    - "checklist do cliente salvo na pasta com a data de cada recebimento e a lista final do que ficou pendente"
  reverificar_em: "2027-02-01"
  casos_de_borda:
    - "cliente com aluguel ou carnê-leão"
    - "cliente com venda de imóvel ou veículo"
    - "dependente com renda"
    - "cliente sem informe de algum banco"
    - "cliente que só manda foto de documento"
  caso_teste: "evaluations/casos/FIS-52.md"
  passa_para: "FIS-20 (análise e preenchimento do IRPF)"
  executora: ac-irpf
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, gate_humano, evidencia, reverificar_em, casos_de_borda, caso_teste, passa_para]
---

# FIS-52 · Checklist | Documentos para o Imposto de Renda

> **Como a IA ajuda neste POP:** a IA roda a triagem (triagem_irpf.py da ac-irpf) com o questionário do cliente, monta a lista de documentos por perfil a partir dela e do modelo, marca o que já chegou e destaca o que falta, e escreve a mensagem de pedido. Corrige o item do POP original: nunca pede login nem senha do gov.br; usa procuração ou o cliente logado. O envio só com o ok da contadora.

## Passo a passo (texto do POP da Day)

> **Objetivo:** reunir os documentos que o cliente precisa enviar para o escritório realizar a declaração do Imposto de Renda Pessoa Física.

### Informações do processo

- **Processo:** Lista de documentos para a declaração do Imposto de Renda Pessoa Física
- **Departamento:** Fiscal
- **Tipo:** Checklist · **Recorrência:** Anual
- **Quando usar:** a cada declaração do Imposto de Renda Pessoa Física de um cliente, para pedir os documentos
- **Sistemas e portais:** [Gov.br](http://Gov.br) (acesso do cliente) e e-mail do escritório
- **Fonte:** PDF - LISTA DE DOCUMENTOS PARA IMPOSTO DE RENDA.pdf · Contabilidade Estruturada, Aula 16 (Legalização e mapeamento)

### Orientações de uso

1. A lista é enviada ao cliente e começa assim: “Para que possamos realizar o serviço da declaração do imposto de renda de pessoa física, preciso dos seguintes documentos:”
2. No fim, o cliente é orientado a enviar toda a documentação para o e-mail do escritório.

---

### 1. Dados pessoais

- [ ] CPF, título de eleitor e data de nascimento
- [ ] Endereço residencial completo, e-mail, telefone e profissão
- [ ] Dependentes: nome completo, CPF e data de nascimento
- [ ] Dados bancários, como agência e conta
- [ ] Informe de rendimentos das fontes pagadoras (de onde vem seu salário)
- [ ] Informes de rendimentos bancários (todos os bancos em seu CPF)
- [ ] Última declaração do imposto de renda, caso não tenha feito comigo
- [ ] Atividade profissional exercida atualmente, CLT ou PJ
- [ ] Acesso do [gov.br](http://gov.br) (login e senha)

---

### 2. Informações sobre recebimentos

- [ ] Informe de rendimentos de bancos, inclusive corretoras de valores
- [ ] Informe de rendimentos de salários, pró-labores, distribuição de lucros, aposentadoria, pensão etc.
- [ ] Informe de rendimentos de aluguéis, caso você receba essa renda
- [ ] Informações de pensão alimentícia, doações, heranças etc.
- [ ] DARFs pagos do carnê-leão

---

### 3. Informações de bens

- [ ] Documentos que comprovem a compra ou a venda dos bens, como veículos, imóveis, terrenos etc. Caso tenha adquirido veículo, é obrigatório informarmos o número do RENAVAM.
- [ ] Preciso da informação o mais completa possível: por quanto comprou ou vendeu, de quem comprou ou para quem vendeu, e o valor detalhado em caso de transação sem contrato específico.

---

### 4. Pagamentos e doações

- [ ] Recibos de pagamentos e informe de rendimentos dos planos de saúde
- [ ] Despesas médicas e odontológicas (recibos com CPF ou CNPJ do profissional)
- [ ] Comprovantes de despesas com educação
- [ ] Comprovante de pagamento de previdência social (INSS) ou previdência privada, caso tenha
- [ ] Recibos de doações efetuadas

> **Critério de conclusão:** o cliente enviou toda essa documentação para o e-mail do escritório.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · dados reais tarjados no PDF · Aula 16 (Legalização e mapeamento)
