---
codigo: SOC-32
titulo: "Modelo | Termo de solicitação de transferência de contabilidade"
departamento: Societário
skill_executora: ac-entrada-clientes
nivel: E2
onda: 1
fonte_notion: e175eecf-f008-8396-b342-81ea1001091e
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "Na entrada de um cliente que vem de outra contabilidade, para formalizar a data em que a nova contabilidade assume as obrigações"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "razão social e CNPJ da empresa"
      origem: cliente
      formato: "cartão CNPJ"
      obrigatorio: true
      muda_resultado: false
    - documento: "razão social, CNPJ, CRC e nome da contadora responsável do escritório"
      origem: escritorio
      formato: "cadastro do escritório"
      obrigatorio: true
      muda_resultado: false
    - documento: "data em que o escritório assume as obrigações"
      origem: contadora
      formato: "modelos/transferencia-dados.exemplo.md"
      obrigatorio: true
      muda_resultado: true
    - documento: "nome e contato do contador anterior"
      origem: cliente
      formato: "modelos/transferencia-dados.exemplo.md"
      obrigatorio: true
      muda_resultado: false
    - documento: "representante legal que vai assinar"
      origem: cliente
      formato: "contrato social"
      obrigatorio: true
      muda_resultado: true
    - documento: "cidade e data do termo"
      origem: escritorio
      formato: texto
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "qual é a data de início oficial?"
    - "a data cai no meio do mês?"
    - "o contador anterior já sabe da mudança?"
    - "quem assina pela empresa?"
  pare_se:
    - "data de início não definida"
    - "competência dividida entre dois contadores sem acordo"
    - "representante sem poderes"
    - "empresa sem contador anterior (outro caminho)"
  fontes:
    - id: "contabil:ctb-024"
      sustenta: "Res. CFC 1.590/2020: a data de início separa as obrigações acessórias da contabilidade anterior (art. 10); a anterior comunica os fatos ao novo responsável (art. 8º) e devolve livros e documentos na forma do distrato (art. 9º)"
      vigencia: "vigente desde 01/07/2020; art. 11 revogado pela Res. CFC 1.703/2023"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: modelo
    caminho: "modelos/SOC-32-termo-transferencia.md"
  preparo:
    - item: pasta_escritorio
      para: "ler o contrato social e guardar o termo e o pacote em Clientes/<cliente>/<AAAA-MM>/SOC-32/"
    - item: cadastro_cliente
      para: "saber razão social, CNPJ e representante legal do cliente"
    - item: dado
      para: "data de início, contador anterior e cidade do termo"
      modelo: "modelos/transferencia-dados.exemplo.md"
  entrega: "termo de solicitação de transferência preenchido, pronto para assinatura do representante legal, e mensagem pronta para o cliente encaminhar ao contador anterior; o envio só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "termo assinado e comprovante de envio ao contador anterior salvos na pasta do cliente"
  reverificar_em: "2027-05-31"
  casos_de_borda:
    - "data de início no meio do mês"
    - "empresa com filiais"
    - "contador anterior que não responde"
    - "empresa que nunca teve contador"
    - "transferência de MEI"
  caso_teste: "evaluations/casos/SOC-32.md"
  passa_para: "SOC-30 (documentos a pedir) e SOC-24 ou SOC-26 (fluxo de entrada)"
  executora: ac-entrada-clientes
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, pare_se, fontes, meio, preparo, entrega, reverificar_em, caso_teste]
---

# SOC-32 · Modelo | Termo de solicitação de transferência de contabilidade

> **Como a IA ajuda neste POP:** preenche o termo `modelos/SOC-32-termo-transferencia.md` com a data de início e os dados do escritório do cadastro, confere quem tem poderes para assinar e prepara a mensagem para o cliente encaminhar ao contador anterior, com a lista do SOC-30. Envio só com o ok da contadora.

## Passo a passo (texto do POP da Day)

> **Objetivo:** informar e solicitar formalmente a transferência da escrituração contábil, fiscal, trabalhista e das demais obrigações acessórias da empresa para a nova empresa contábil.

**Processo:** Termo de solicitação de transferência de contabilidade
**Departamento:** Legalização
**Tipo:** Modelo de documento · **Recorrência:** Entrada de cliente
**Quando usar:** na entrada de um cliente que vem de outra contabilidade, para formalizar a data em que a nova contabilidade assume as obrigações
**Sistemas e portais:** não se aplica
**Fonte:** DOC - TERMO DE SOLICITAÇÃO DE TRANSERÊNCIA DE CONTABILIDADE.docx · Contabilidade Estruturada, Aula 10 (Societário)

---

### Modelo

**TERMO DE SOLICITAÇÃO DE TRANSFERÊNCIA DE CONTABILIDADE**

Pelo presente, a empresa:

**NOME DA EMPRESA LTDA**, pessoa jurídica de direito privado, inscrita no CNPJ/MF sob o nº **00.000.000/0000-00**.

vem, por meio deste, **informar e solicitar formalmente a transferência da escrituração contábil, fiscal, trabalhista e demais obrigações acessórias**, para a nova empresa contábil:

**ESCRITÓRIO DE CONTABILIDADE LTDA**, inscrita no CNPJ/MF sob o nº **00.000.000/0000-00**,
CRC: **000000**,
Contadora Responsável: **XXXXXXXX**.

Informamos que a nova contabilidade assumirá as referidas obrigações a partir do dia **__ de ______ de ____ (__/__/____)**, sendo esta a data oficial de início dos serviços prestados por XXXXXXX.

Solicitamos a gentileza de, se aplicável, facilitar a transferência das informações, documentos, livros e demais dados necessários à continuidade da escrituração contábil e regularidade fiscal e trabalhista das empresas acima citadas.

Sem mais para o momento, subscrevemo-nos.

______, __ de ______ de ____.

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · Aula 10 (Societário)
