---
codigo: SOC-22
titulo: "Checklist | Onboarding de cliente MEI"
departamento: Societário
skill_executora: ac-entrada-clientes
nivel: E2
onda: 1
fonte_notion: 08a5eecf-f008-830b-a555-019a4d455bb1
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "Na entrada de um cliente MEI"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: [mei]
    condicoes: []
  entradas:
    - documento: "CCMEI e cartão CNPJ"
      origem: cliente
      formato: pdf
      obrigatorio: true
      muda_resultado: true
    - documento: "documentos pessoais do titular"
      origem: cliente
      formato: "pdf ou imagem"
      obrigatorio: true
      muda_resultado: false
    - documento: "atividades registradas no MEI"
      origem: cliente
      formato: "no CCMEI"
      obrigatorio: true
      muda_resultado: true
    - documento: "faturamento do ano até agora"
      origem: cliente
      formato: "extratos ou relatório do PGMEI"
      obrigatorio: true
      muda_resultado: true
    - documento: "contrato de prestação de serviços assinado"
      origem: escritorio
      formato: pdf
      obrigatorio: true
      muda_resultado: false
    - documento: "definição de como as notas serão emitidas (todo mês pelo escritório ou sob pedido pelo WhatsApp) e de quem emite (autorização de acesso do SOC-18 ou o próprio cliente), sem senha do cliente"
      origem: contadora
      formato: texto
      obrigatorio: true
      muda_resultado: false
    - documento: "se tem funcionário"
      origem: cliente
      formato: texto
      obrigatorio: true
      muda_resultado: false
    - documento: "se contratou o BPO financeiro"
      origem: cliente
      formato: texto
      obrigatorio: false
      muda_resultado: false
  entrevista:
    - "as atividades registradas batem com o que o cliente faz?"
    - "as notas serão mensais ou pedidas pelo WhatsApp?"
    - "tem funcionário?"
    - "quanto já faturou no ano?"
    - "quer o BPO financeiro?"
  pare_se:
    - "atividade fora da lista permitida ao MEI"
    - "faturamento perto do limite do MEI (olhar o SOC-27)"
    - "mais empregados ou sócio do que o MEI permite (a LC 238/2026 mudou o número de empregados: conferir a vigência)"
    - "DAS em atraso"
    - "cliente sem gov.br"
    - "pedido para a IA receber ou guardar a senha gov.br do cliente"
  fontes:
    - id: "comum:RFB-21"
      sustenta: "Res. CGSN 140/2018, Anexo XI: ocupações permitidas ao MEI, usadas para conferir as atividades do CCMEI"
      vigencia: "multivigente, até a Res. CGSN 198 de 16/11/2026"
    - id: "comum:RFB-23"
      sustenta: "Res. CGSN 190/2026: NFS-e do MEI no padrão nacional"
      vigencia: "DOU 10/08/2026; efeitos em regra em 01/01/2027"
    - id: "comum:RFB-24"
      sustenta: "LC 238/2026: novo teto do MEI a partir de 2027 e até 2 empregados"
      vigencia: "21/10/2026"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: modelo
    caminho: "modelos/SOC-22-onboarding-mei.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar o checklist executado e o pacote em Clientes/<cliente>/<AAAA-MM>/SOC-22/"
    - item: cadastro_cliente
      para: "saber CNPJ, município e atividade do MEI"
    - item: dado
      para: "CCMEI e cartão CNPJ com as atividades registradas"
      como_obter: "o cliente baixa o CCMEI no Portal do Empreendedor com o gov.br dele e manda ao escritório"
    - item: dado
      para: "faturamento do ano até agora, mês a mês"
      modelo: "modelos/faturamento-mes-a-mes.exemplo.csv"
    - item: dado
      para: "respostas da entrevista: atividade real, notas, quem emite, funcionário, DAS em atraso e BPO"
      modelo: "modelos/onboarding-mei-entrevista.exemplo.md"
  entrega: "checklist das duas seções executado com a situação de cada tarefa e de onde veio, alertas para a contadora, mensagem de boas-vindas pronta e lista do que cadastrar no Notion e no Asaas; contrato, cadastros, cobrança e envios só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "checklist executado no pacote, contrato assinado e registro dos cadastros no Notion e no Asaas"
  reverificar_em: "2027-01-31"
  casos_de_borda:
    - "MEI com funcionário"
    - "atividade não permitida ao MEI"
    - "DAS atrasado"
    - "MEI que emite nota para empresa com retenção"
    - "MEI que mistura conta pessoal e da empresa"
  caso_teste: "evaluations/casos/SOC-22.md"
  passa_para: "Financeiro (seção 2 do checklist)"
  executora: ac-entrada-clientes
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, pare_se, fontes, meio, preparo, entrega, evidencia, reverificar_em, caso_teste]
---

# SOC-22 · Checklist | Onboarding de cliente MEI

## Passo a passo (texto do POP da Day)

> **Objetivo:** organizar o que o societário e o financeiro precisam fazer na entrada de um cliente MEI, com o responsável pelo preenchimento de cada parte.

**Processo:** Onboarding de cliente MEI
**Departamento:** Legalização (o checklist tem demandas do societário e do financeiro)
**Tipo:** Checklist · **Recorrência:** Entrada de cliente
**Quando usar:** na entrada de um cliente MEI
**Sistemas e portais:** WhatsApp, [Gov.br](http://Gov.br), Notion e Asaas
**Fonte:** DOC - ONBOARDING CLIENTE MEI.docx · Contabilidade Estruturada, Aula 16 (Legalização e mapeamento)

---

### 1. Demandas do societário

- [ ] Contrato de prestação de serviços
- [ ] Criar grupo no WhatsApp
- [ ] Analisar se as atividades estão de acordo e corretas
- [ ] Pedir acesso do [gov.br](http://gov.br) para emissão das notas fiscais
- [ ] Verificar se vai emitir notas mensais ou se irá solicitar pelo WhatsApp
- [ ] Verificar se será cliente de Estratégias Financeiras (BPO financeiro)
- [ ] Verificar se tem funcionários
- [ ] Enviar a planilha de lançamentos/DRE
- [ ] Cadastrar no Notion

**Responsável pelo preenchimento:** ____________

---

### 2. Demandas do financeiro

- [ ] Cadastrar no Asaas
- [ ] Emitir cobrança quando necessário
- [ ] Conferir o contrato de prestação de serviços
- [ ] Montar a caixinha de boas-vindas

**Responsável pelo preenchimento:** ____________

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · Aula 16 (Legalização e mapeamento)
