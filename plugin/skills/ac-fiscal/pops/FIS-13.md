---
codigo: FIS-13
titulo: "POP | Acompanhamento da Reforma: pacotes Essencial, Completo e Premium"
departamento: Fiscal
skill_executora: ac-reforma-tributaria-rag
nivel: E1
onda: 2
fonte_notion: 1ee5eecff00882f6bcc981cbe437483b
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "cliente com plano de adequação (em geral, saído do FIS-10) que precisa acompanhar tarefas; ciclo mensal combinado com o cliente"
  aplica_a:
    periodicidade: mensal
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "plano de ação do FIS-10 (ações A-01 a A-10, com responsável, marco e evidência)"
      origem: escritorio
      formato: "plano do FIS-10 (MD)"
      obrigatorio: true
      muda_resultado: true
    - documento: "situação das tarefas e pendências"
      origem: cliente
      formato: "planilha (CSV)"
      obrigatorio: true
      muda_resultado: true
    - documento: "anotações da reunião do ciclo"
      origem: contadora
      formato: texto
      obrigatorio: false
      muda_resultado: false
    - documento: "escopo do pacote contratado"
      origem: escritorio
      formato: "proposta aceita (PDF)"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "qual pacote o cliente contratou e o que ele inclui?"
    - "qual o dia e o canal do ciclo?"
    - "alguma tarefa do plano atrasou e por quê?"
    - "saiu pedido fora do escopo?"
    - "o cliente vai tomar nova decisão de regime?"
  pare_se:
    - "o cliente quer cancelar a opção pelo regime regular de IBS/CBS depois de 20/12/2026 (fora da janela; próxima mudança só em março/2027, para o 2º semestre)"
    - "o cliente recebeu ressarcimento de CBS ou IBS no ano ou no anterior e quer voltar a recolher dentro do DAS (vedado pelo Decreto 12.955/2026, art. 41, § 5º)"
    - "o cliente não tem plano do FIS-10 (sem plano não há acompanhamento)"
    - "o escopo do pacote não está escrito"
    - "o pedido está fora do escopo (fazer proposta à parte)"
    - "norma nova não conferida"
    - "alguém quer prometer economia ou resultado tributário"
    - "o esforço mudou e os honorários precisam de revisão pelo FIN-03"
  fontes:
    - id: "fiscal:FIS-KB-018"
      sustenta: "RAG da reforma tributária da AC (v2.3): fichas, contrato de busca e simulação da CBS de 2027 usados pela skill ac-reforma-tributaria-rag"
      vigencia: "foto de ago/2026"
      observacao: "CBS e IBS de 2027 podem mudar até 15/12/2026 (prazo do Senado): reverificar. Desde a foto de ago/2026 saíram o Acórdão TCU 2.933/2026, a Res. CGSN 194, o Ato Conjunto 7, a MP 1.399, o Decreto 13.194, a Res. CGIBS 23 e nova versão da NT 2025.002: até a reingestão do corpus, conferir em references/legislacao-vigente.md"
    - id: "fiscal:FIS-KB-025"
      sustenta: "Anexo VIII da NFS-e (item de serviço x NBS x cClassTrib x cIndOp) para as tarefas de cadastro do plano de adequação"
      vigencia: "v1.02.00 de 26/10/2026"
    - id: "fiscal:FIS-KB-002"
      sustenta: "Res. CGSN 140/2018 multivigente, com a Res. CGSN 194/2026: opção pelo regime regular de IBS/CBS encerrada em 30/10/2026 e cancelamento até 20/12/2026"
    - id: "comum:FED-40"
      sustenta: "Decreto 13.194/2026 (altera o Decreto 12.955/2026, art. 41, § 5º): optante do Simples que recebeu ressarcimento de CBS ou IBS no ano ou no anterior não sai do regime regular"
      vigencia: "02/12/2026"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica (preço de cada pacote definido pelo FIN-03, fora deste POP)"
  meio:
    tipo: checklist
    caminho: "checklists/FIS-13.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar a pauta, a situação das tarefas e o registro de decisões em Clientes/<cliente>/<AAAA-MM>/FIS-13/"
    - item: cadastro_cliente
      para: "saber o pacote contratado e o regime do cliente"
    - item: dado
      para: "situação das tarefas A-01 a A-10 com responsável, marco e evidência"
      modelo: "modelos/FIS-13-tarefas.exemplo.csv"
    - item: dado
      para: "escopo do pacote contratado"
      como_obter: "proposta aceita na pasta do cliente (COM-30)"
  entrega: "pacote do ciclo pronto para conferir: pauta da reunião, planilha da situação das tarefas A-01 a A-10 com pendências, responsável e data, aviso de norma nova quando houver, minuta do registro de decisões para enviar depois da reunião e a data do próximo ciclo; o envio só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova o texto e os valores antes de qualquer envio ao cliente"
  evidencia:
    - "proposta aceita com pacote e escopo escritos"
    - "plano com tarefas, responsáveis e marcos na página do cliente"
    - "em cada ciclo, pauta, registro de decisões, situação das tarefas, pendências e data do próximo ciclo registrados no Notion"
  reverificar_em: "2026-12-16"
  casos_de_borda:
    - "cliente que não cumpre as tarefas do plano"
    - "pedido fora do escopo"
    - "norma nova que muda o plano"
    - "cliente que quer trocar de regime (volta ao FIS-10)"
    - "revisão de honorários por aumento de esforço"
  caso_teste: "evaluations/casos/FIS-13.md"
  passa_para: "FIS-10 (nova decisão de regime), FIS-11 (aviso de norma nova à carteira), FIS-12 (dúvida pontual), COM-30 (venda)"
  executora: ac-reforma-tributaria-rag
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, ato_externo, gate_humano, reverificar_em, casos_de_borda, caso_teste, executora]
---

# FIS-13 · POP | Acompanhamento da Reforma: pacotes Essencial, Completo e Premium

> **Atualização de legislação (10/12/2026): datas já confirmadas**
>
> O aviso "Confira a norma vigente" do passo a passo continua valendo; estas datas já foram conferidas e estão em `references/legislacao-vigente.md`:
>
> | Item | Data ou regra | Fonte |
> |---|---|---|
> | Opção pelo regime regular de IBS/CBS (1º semestre de 2027) | encerrada em 30/10/2026 | Res. CGSN 194/2026 (`fiscal:FIS-KB-002`) |
> | Cancelamento dessa opção | **até 20/12/2026**; depois, a próxima mudança é na janela de março/2027, para o 2º semestre (datas exatas no Portal do Simples) | Res. CGSN 194/2026 (`fiscal:FIS-KB-002`) |
> | Optante que recebeu ressarcimento de CBS ou IBS no ano ou no anterior | não pode sair do regime regular | Decreto 12.955/2026, art. 41, § 5º, com o Decreto 13.194/2026 (`comum:FED-40`) |
> | CBS | cobrada desde 01/01/2027; alíquota de 2027 pendente da resolução do Senado (prazo 15/12/2026) | LC 214/2025 (`fiscal:FIS-KB-112`) |
> | Simples em 2027 | Res. CGSN 196/2026: regime de caixa acaba, novos Anexos com CBS e IBS | `fiscal:FIS-KB-151` |
>
> Novas normas desde a foto do RAG (ago/2026): Decreto 13.194/2026 e Res. CGIBS 23/2026 (regulamentos da CBS e do IBS, `comum:FED-40` e `comum:FED-42`), MP 1.399/2026 (Imposto Seletivo, efeitos em 02/02/2027, `comum:FED-41`).

> **Como a IA ajuda neste POP:** a IA atualiza a situação das tarefas do plano do FIS-10, aponta o que atrasou e o que depende do cliente, avisa de norma nova pela skill ac-reforma-tributaria-rag e deixa prontos a pauta do ciclo e a minuta do registro de decisões. Pedido fora do escopo vira proposta à parte; o registro só vai ao cliente com o ok da contadora.

## Passo a passo (texto do POP da Day)

> **Objetivo:** acompanhar, em ciclos combinados, o plano de adequação à Reforma que o cliente já aprovou: em cada ciclo, o que avançou, o que está pendente e quem assume o próximo passo. É o serviço recorrente da trilha da Reforma, vendido em três pacotes (Essencial, Completo e Premium) com escopo fechado.

### Informações do processo

- **Processo:** acompanhamento recorrente da transição para a Reforma
- **Departamento:** Fiscal
- **Tipo · Recorrência:** POP · mensal (ciclo combinado com cada cliente)
- **Quando usar:** cliente com plano de adequação (em geral, saído do FIS-10) que precisa acompanhar tarefas
- **Responsável:** CEO (reunião, decisões e escopo) · Analista (pauta, situação das tarefas e registro)
- **Sistemas:** Notion (página do cliente em Clientes Mensais e plano de ação do FIS-10), WhatsApp, e-mail, Google Meet ou Zoom
- **Versão:** 1.0 · nov/2026
- **Fonte:** Guia Reforma Tributária Sem Surto (RSS): Playbook comercial (diagnóstico + plano + acompanhamento; pacotes Essencial, Completo e Premium) e cap. 13; Combo Reforma Sem Surto com IA: Catálogo de ideias de serviços (frente 5, Acompanhamento da transição) e Checklist de honorários e conversa de reajuste, ambos em rascunho com revisão da Day pendente

### Orientações de uso

Sem plano, não há acompanhamento: comece pelo FIS-10. A venda está no COM-30. O material dá os nomes dos pacotes e a estrutura do serviço, mas não o conteúdo de cada pacote nem o preço: o Catálogo do Combo diz que as frentes são "possibilidades de escopo para o escritório avaliar" e que não foram definidos "preços, datas, condições contratuais ou resultados garantidos". Defina escopo e preço pelo FIN-03 antes de oferecer. O Catálogo também avisa que "o horizonte da Reforma não obriga a vender um contrato com esse prazo".

> **Confira a norma vigente antes de usar.** Os kits divergem entre si em datas e regras. Exemplos: para a opção pelo regime regular de IBS/CBS, o GAES (corte normativo de 11/08/2026) fala em setembro de 2026 e os anúncios do mesmo guia falam em até 30/10; o e-book RSS diz que a cobrança da CBS começa em 2027, e o GAES cita um decreto de 2026 que permite implantação gradual da CBS e do split payment. Este POP não adota nenhuma dessas datas. Em cada ciclo, confira a norma vigente antes de repassar ao cliente qualquer data, alíquota, prazo, artigo ou limite.

### 1 · Definir os pacotes e o escopo

**Responsável:** CEO

1. Preencha a tabela com o escritório (o material não define o conteúdo de cada pacote):

| Pacote | Para quem | O que inclui | Frequência do ciclo | O que não inclui | Preço (FIN-03) |
| --- | --- | --- | --- | --- | --- |
| Essencial |  |  |  |  |  |
| Completo |  |  |  |  |  |
| Premium |  |  |  |  |  |

2. **Boa prática (complemento):** diferencie os pacotes pela frequência das reuniões e pelo número de frentes acompanhadas (por exemplo: ERP e notas, compras e crédito, preço e contratos, caixa e split payment), nunca por promessa de resultado.
3. Monte a proposta com os campos do Catálogo do Combo: cliente e problema, escopo, entradas, entregas, execução e revisão, dependências, esforço, preço e condições, prazo e aceite.
4. Separe no escopo o que o escritório valida e o que depende do sistema e da equipe do cliente, como o Catálogo recomenda para a preparação do split payment.

### 2 · Abrir o acompanhamento

**Responsável:** Analista

1. Leve o plano de ação do FIS-10 (ações A-01 a A-10) para a página do cliente, com responsável, marco e evidência de cada ação.
2. Combine o ciclo com o cliente: dia da reunião, canal e participantes. Registre na página do cliente.
3. Fala de abertura (Catálogo do Combo):

```txt
Podemos acompanhar as tarefas do plano com uma rotina combinada. Em cada ciclo, vamos registrar o que avançou, o que está pendente e quem assume o próximo passo. Novas demandas serão avaliadas antes de entrar no escopo.
```

### 3 · Rodar o ciclo

**Responsável:** Analista (preparação e registro) · CEO (reunião)

| Quando | O quê | Quem |
| --- | --- | --- |
| Antes da reunião | Atualizar a situação das tarefas e as pendências | Analista |
| Antes da reunião | Conferir se saiu norma nova que afeta o cliente | Analista |
| Antes da reunião | Montar a pauta | Analista |
| Reunião | Revisar tarefas, decidir e registrar decisões | CEO e cliente |
| Depois da reunião | Enviar o registro e as pendências com responsável e data | Analista |
| Fim do ciclo | Combinar o próximo ciclo | CEO |

**Entregas de cada ciclo (Catálogo do Combo):** pauta, registro de decisões, situação das tarefas, pendências e próximo ciclo de acompanhamento.

**Do RSS (cap. 13):** "Traga o tema 'Reforma' pras reuniões mensais" e "Gere relatórios de impacto pro cliente". Exemplo do e-book: a contadora que acompanha um e-commerce percebe que o split payment vai reduzir o caixa, antecipa a informação e propõe uma reserva mensal.

### 4 · Tratar demanda nova e mudança de norma

**Responsável:** CEO

1. Pedido fora do escopo: use a fala do Catálogo e, se for o caso, faça proposta à parte:

```txt
Pelo que você trouxe, existe uma questão que merece ser organizada. Antes de falar em solução, quero confirmar o objetivo, os dados e o que já está coberto pelo nosso atendimento. Depois apresento, se necessário, uma proposta específica com entregas e condições claras.
```

2. Norma nova: confira, atualize o plano do cliente e avise só os perfis afetados (FIS-11).
3. Nova decisão de regime: volte ao FIS-10.
4. Dúvida pontual entre um ciclo e outro: FIS-12.

### 5 · Revisar escopo e honorários

**Responsável:** CEO

1. Quando o esforço mudar, siga os 8 passos do Checklist de honorários do Combo:

- [ ] Motivo da revisão
- [ ] Números do escritório e do cliente (tabela de esforço por atividade)
- [ ] Encaminhamento: manter, corrigir escopo, revisar honorários, proposta específica, corrigir a operação ou completar dados
- [ ] Preparar a conversa
- [ ] Roteiro da reunião
- [ ] Objeções
- [ ] Registro do combinado
- [ ] Fechamento

2. Avise com antecedência. O material cita 30 dias "como preferência operacional. Não trate esse número como prazo legal".
3. Convite para a conversa (Checklist de honorários):

```txt
Quero alinhar com você o atendimento do escritório. Identificamos mudanças nas atividades que estamos executando e preparei um resumo do escopo para conversarmos. Podemos combinar um horário para revisar o que está incluído e os próximos passos?
```

4. Se o cliente perguntar "Vocês vão garantir uma economia?", responda como o Checklist: "A proposta descreve o trabalho que será executado e a forma de entrega. Um resultado tributário depende da análise e das condições do caso. Não vou garantir uma economia antes dessa avaliação."

## Erros comuns

- Vender acompanhamento para quem ainda não tem plano.
- Pacote sem escopo escrito: tudo vira "está incluso".
- Prometer economia ou resultado tributário.
- Vender contrato longo só porque a transição da Reforma dura anos.
- Não registrar as decisões: na reunião seguinte, ninguém lembra o que foi combinado.
- Repassar data ou regra de norma sem conferir.

> **Critério de conclusão:** proposta aceita com pacote e escopo escritos; plano com tarefas, responsáveis e marcos na página do cliente; em cada ciclo, pauta, registro de decisões, situação das tarefas, pendências e data do próximo ciclo registrados no Notion.

## Como fazer com IA

**Onde a IA ajuda:** montar a pauta e o registro do ciclo a partir da situação das tarefas e das anotações da reunião.

```txt
Você é analista de um escritório contábil que acompanha a adequação de clientes à Reforma Tributária. Não invente datas, alíquotas, prazos ou regras.
Cliente: CASO-[nº], pacote [Essencial/Completo/Premium].
Escopo contratado: [cole]
Situação das tarefas do plano (código, tarefa, responsável, marco, status, evidência): [cole]
Anotações da reunião: [cole]
Tarefas:
1. Monte a pauta do próximo ciclo em até 6 itens, começando pelas tarefas atrasadas.
2. Monte o registro do ciclo: o que avançou, o que está pendente, decisões tomadas e quem assume cada próximo passo, até quando.
3. Liste o que o cliente pediu que está fora do escopo contratado, para eu avaliar à parte.
4. Escreva uma mensagem curta de WhatsApp com o resumo para o cliente, marcada como MINUTA.
```

**Cuidados:** a IA não confere norma nem decide o escopo; o que fica fora do escopo é decisão da CEO. Não cole CNPJ, nomes ou documentos do cliente. Revise antes de enviar.

## Referências do método

- Material: Guia Reforma Tributária Sem Surto (RSS), V4: cap. 13; Playbook comercial do escritório na Reforma
- Material: Combo Reforma Sem Surto com IA (COMBO): Catálogo de ideias de serviços (frente 5, Acompanhamento da transição) e Checklist de honorários e conversa de reajuste (rascunhos)
- Material: Kit de Adequação de Clientes à Reforma Tributária (KAC): serviços de continuidade
- M12 · Esteira de produtos

> **Controle:** A validar · conferir na norma vigente toda data e regra repassada ao cliente em cada ciclo; definir conteúdo e preço de cada pacote pelo FIN-03; Catálogo e Checklist de honorários do Combo ainda em rascunho · RSS e COMBO
