---
codigo: SOC-21
titulo: "Checklist | Atendimento ao cliente"
departamento: Societário
skill_executora: ac-coleta-documentos
nivel: E2
onda: 1
fonte_notion: 40c5eecf-f008-8208-9400-81992c2b4923
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "No atendimento ao cliente, para entender a situação dele antes de orientar ou propor o serviço"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "nome e contato do lead"
      origem: escritorio
      formato: texto
      obrigatorio: true
      muda_resultado: false
    - documento: "cartão CNPJ, se MEI ou PJ"
      origem: cliente
      formato: pdf
      obrigatorio: false
      muda_resultado: true
    - documento: "extratos, prints ou notas que mostrem o faturamento"
      origem: cliente
      formato: "pdf ou imagem"
      obrigatorio: false
      muda_resultado: true
    - documento: "relação das despesas com comprovantes"
      origem: cliente
      formato: "pdf, imagem ou planilha"
      obrigatorio: false
      muda_resultado: false
    - documento: "contratos ou lista de prestadores"
      origem: cliente
      formato: "pdf ou texto"
      obrigatorio: false
      muda_resultado: false
    - documento: "notas fiscais já emitidas, se houver"
      origem: cliente
      formato: "xml ou pdf"
      obrigatorio: false
      muda_resultado: false
    - documento: "nome do contador atual, se houver"
      origem: cliente
      formato: texto
      obrigatorio: false
      muda_resultado: false
  entrevista:
    - "Levantar como o cliente atua, vende, recebe e gasta, a situação das notas fiscais, a estrutura física e se ele já tem contador (ver checklist no passo a passo)"
  pare_se:
    - "cliente em dúvida sobre se é pessoa física ou PJ e já recebendo como empresa (avisar a contadora)"
    - "dinheiro recebido em conta de terceiros"
    - "dados que não fecham entre si"
    - "pedido de serviço que a IA não pode prometer"
    - "cliente quer escolher regime ou CNAE na conversa (decisão da contadora)"
  fontes: []
  fontes_nao_se_aplica: "processo interno de atendimento: entrevista do lead para entender a situação antes de a contadora orientar; não aplica regra legal (regime, CNAE e enquadramento ficam para os POPs seguintes)"
  calculo:
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: modelo
    caminho: "modelos/SOC-21-atendimento.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar o resumo do atendimento e o pacote em Clientes/<cliente>/<AAAA-MM>/SOC-21/"
    - item: dado
      para: "resumo do lead: nome, contato, tipo (PF, MEI ou PJ), atividade e faturamento informado"
      modelo: "modelos/lead-atendimento.exemplo.csv"
    - item: dado
      para: "cartão CNPJ, extratos, despesas e notas que o lead mandar"
      como_obter: "o lead manda pelo canal do escritório; a contadora salva na pasta do lead"
      obrigatorio: false
  entrega: "checklist de atendimento preenchido, cada pergunta com a resposta e de onde veio, resumo de uma página com a situação do cliente, os alertas e o próximo passo sugerido (MEI, abertura ou transferência) para a contadora decidir, e mensagem pronta de retorno; o envio só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "checklist e resumo salvos na pasta do cliente e no pacote"
  reverificar_em: null
  casos_de_borda:
    - "cliente que já vende como pessoa física"
    - "recebe em conta de terceiros"
    - "MEI com faturamento acima do limite"
    - "coprodutor ou afiliado"
    - "contador atual que não repassa os dados"
  caso_teste: "evaluations/casos/SOC-21.md"
  passa_para: "SOC-10 (abertura), SOC-22 (MEI) ou SOC-24 e SOC-26 (transferência de contabilidade)"
  executora: ac-coleta-documentos
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, fontes_nao_se_aplica, meio, preparo, entrega, ato_externo, evidencia, caso_teste]
---

# SOC-21 · Checklist | Atendimento ao cliente

## Passo a passo (texto do POP da Day)

> **Objetivo:** levantar, no atendimento, como o cliente atua, vende, recebe e gasta, a situação das notas fiscais, a estrutura física e se ele já tem contador.

**Processo:** Checklist de atendimento
**Departamento:** Legalização
**Tipo:** Checklist · **Recorrência:** Por demanda
**Quando usar:** no atendimento ao cliente, para entender a situação dele antes de orientar ou propor o serviço
**Sistemas e portais:** não se aplica
**Fonte:** DOC - CHECKLIST DE ATENDIMENTO.docx · Contabilidade Estruturada, Aula 10 (Societário); cópia na Aula 16 (Legalização e mapeamento)

---

### Checklist

**Como o cliente está atuando?**

- [ ] Pessoa física
- [ ] MEI – peça o CNPJ
- [ ] PJ – peça o CNPJ

**Como estão as vendas? O faturamento?**

- [ ] Ainda não vendi nada, mas planejo vender
- [ ] Já vendi x reais, em tal data
- [ ] Eu ajudo uma pessoa a vender (coprodução, afiliado etc.)

**Quais as despesas? Possui comprovantes?**

- [ ] Aluguel
- [ ] Ferramentas
- [ ] Impostos
- [ ] Taxas
- [ ] Funcionários

**Tem prestadores de serviços?**

- [ ] Outros freelancers
- [ ] Outras PJs
- [ ] Outros MEIs

**Onde chega o dinheiro?**

- [ ] Dinheiro em mãos
- [ ] Conta PF
- [ ] Conta PJ
- [ ] Conta de terceiro (pais, familiares, amigos)

**Como sai esse dinheiro?**

- [ ] Cartão de crédito
- [ ] Cartão de débito
- [ ] Transferências
- [ ] PIX

**Situação das notas fiscais?**

- [ ] Já emitiu
- [ ] Nunca emitiu
- [ ] O que é isso?

**Possui estrutura/estabelecimento físico?**

- [ ] Sim
- [ ] Não

**Já possui contador?**

- [ ] Sim
- [ ] Não

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · Aula 10 (Societário); cópia na Aula 16 (Legalização e mapeamento)
