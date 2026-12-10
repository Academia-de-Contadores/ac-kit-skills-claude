---
codigo: SOC-11
titulo: "Modelo | Termo de aprovação de abertura de empresa"
departamento: Societário
skill_executora: ac-societario
nivel: E2
onda: 2
fonte_notion: 4815eecf-f008-82dc-9157-0138353026c5
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "Na abertura de empresa, antes da consulta de viabilidade (no fluxograma de entrada do cliente, o termo de aprovação vem logo depois do grupo de boas-vindas)"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "checklist SOC-10 completo e documentos dos sócios"
      origem: cliente
      formato: "pacote do SOC-10"
      obrigatorio: true
      muda_resultado: false
    - documento: "ficha da abertura em JSON (modelo em modelos/ficha-abertura.exemplo.json)"
      origem: escritorio
      formato: json
      obrigatorio: true
      muda_resultado: true
    - documento: "natureza jurídica e porte definidos pela contadora"
      origem: contadora
      formato: "na ficha"
      obrigatorio: true
      muda_resultado: true
    - documento: "duas ou três opções de nome para a viabilidade e nome fantasia"
      origem: cliente
      formato: "na ficha"
      obrigatorio: true
      muda_resultado: false
    - documento: "telefone e e-mail da empresa"
      origem: cliente
      formato: "na ficha"
      obrigatorio: true
      muda_resultado: false
    - documento: "endereço completo com indicação fiscal"
      origem: cliente
      formato: "na ficha e carnê do IPTU"
      obrigatorio: true
      muda_resultado: false
    - documento: "capital social, quantidade de sócios, sócio administrador e majoritário"
      origem: cliente
      formato: "na ficha"
      obrigatorio: true
      muda_resultado: false
    - documento: "CNAEs escolhidos pela contadora, com o principal marcado"
      origem: contadora
      formato: "na ficha"
      obrigatorio: true
      muda_resultado: true
    - documento: "área do estabelecimento e forma de atuação"
      origem: cliente
      formato: "na ficha"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "a atividade é exercida no endereço, fora dele ou online?"
    - "quem é o sócio administrador e o majoritário?"
    - "qual telefone e e-mail vão para o CNPJ?"
    - "as opções de nome já foram pensadas?"
  pare_se:
    - "CNAE ainda não definido pela contadora"
    - "natureza jurídica ou porte indefinidos"
    - "dados dos sócios incompletos"
    - "nome igual ao de empresa já existente no mesmo ramo"
    - "cliente pede atividade que exige licença sem avisar"
  fontes:
    - id: "societario:FED-15"
      sustenta: "qualificação dos sócios no preâmbulo do contrato (Cap. II, Seção I, item 3) e nome, capital, objeto e administração que o termo reúne antes da minuta (item 4)"
      vigencia: "Anexo IV compilado até a IN DREI 01/2024; IN 81 consolidada até a IN DREI/MEMP 1/2025 (nome empresarial, societario:FED-60); a IN DREI/MEMP 1/2026 (SINREM, societario:FED-20) veio depois: conferir se mexe no manual; vigente em 10/12/2026"
    - id: "comum:RFB-17"
      sustenta: "CNAE-Subclasses 2.3: código e descrição de cada CNAE da tabela do termo"
      vigencia: "versão 2.3, em vigor desde 01/01/2019"
    - id: "comum:FED-13"
      sustenta: "LC 123/2006, art. 3º: porte ME ou EPP informado no termo"
      vigencia: "alterada pela LC 214/2025"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: modelo
    caminho: "modelos/SOC-11-termo-abertura.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar o termo de abertura e o pacote em Clientes/<cliente>/<AAAA-MM>/SOC-11/"
    - item: dado
      para: "ficha da abertura em JSON com natureza jurídica, porte, CNAEs, opções de nome, capital e sócios"
      modelo: "modelos/ficha-abertura.exemplo.json"
  entrega: "termo de aprovação de abertura preenchido a partir da ficha da abertura (dados da empresa, tabela de CNAEs e dados de cada sócio), com mensagem pronta pedindo o aceite; o envio só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "termo preenchido e aceite do cliente salvos na pasta do cliente e no pacote"
  reverificar_em: null
  casos_de_borda:
    - "mais de dois sócios"
    - "sócio casado"
    - "atividade exercida em casa"
    - "nome indisponível na viabilidade"
    - "CNAE que exige licença ou vistoria"
  caso_teste: "evaluations/casos/SOC-11.md"
  passa_para: "SOC-12 (abertura no Paraná: viabilidade, FCN, contrato e protocolo)"
  executora: ac-societario
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, fontes, meio, preparo, entrega, ato_externo, evidencia, caso_teste]
---

# SOC-11 · Modelo | Termo de aprovação de abertura de empresa

## Passo a passo (texto do POP da Day)

> **Objetivo:** reunir, num termo para o cliente aprovar, os dados da empresa e dos sócios usados na abertura da empresa.

**Processo:** Termo de aprovação de abertura de empresa
**Departamento:** Legalização
**Tipo:** Modelo de documento · **Recorrência:** Entrada de cliente
**Quando usar:** na abertura de empresa, antes da consulta de viabilidade (no fluxograma de entrada do cliente, o termo de aprovação vem logo depois do grupo de boas-vindas)
**Sistemas e portais:** não se aplica
**Fonte:** DOC - TERMO DE APROVAÇÃO DE ABERTURA DE EMPRESA.docx · Contabilidade Estruturada, Aula 10 (Societário); cópia na Aula 16 (Legalização e mapeamento)

---

### Modelo

**TERMO DE APROVAÇÃO DE ABERTURA DE EMPRESA**

**Dados da empresa:**

| Campo | Preenchimento |
|---|---|
| Natureza jurídica | |
| Porte | |
| Nomes para viabilidade | ______ / ______ |
| Nome fantasia | |
| Telefone | |
| E-mail | |
| Endereço | |
| Nº | |
| Complemento | |
| Bairro | |
| Cidade | |
| UF | |
| CEP | |
| Indicação fiscal ou inscrição imobiliária | |
| Capital social (R$) | |
| Sócio administrador | |
| Quantidade de sócios | |
| Sócio majoritário | |
| Área do estabelecimento | |
| Forma de atuação | |

| CNAE | Descrição | Principal |
|---|---|---|
| | | |
| | | |
| | | |

**Dados dos sócios:**

| Campo | Preenchimento |
|---|---|
| Nome | |
| Data de nascimento | |
| RG | |
| CPF | |
| CNH | |
| UF | |
| Nacionalidade | |
| Profissão | |
| Naturalidade | |
| UF | |
| Endereço | |
| Nº | |
| Complemento | |
| Bairro | |
| Cidade | |
| UF | |
| CEP | |
| Estado civil | |
| Regime de comunhão (se casado) | |
| CPF | |

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · Aula 10 (Societário); cópia na Aula 16 (Legalização e mapeamento)
