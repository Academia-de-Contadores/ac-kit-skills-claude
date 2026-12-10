---
codigo: SOC-16
titulo: "Checklist | Baixa de empresa"
departamento: Societário
skill_executora: ac-societario
nivel: E1
onda: 2
fonte_notion: f965eecf-f008-82ff-a7df-81281ea68872
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "A cada baixa (encerramento) de empresa de um cliente"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "contrato social e alterações"
      origem: cliente
      formato: pdf
      obrigatorio: true
      muda_resultado: true
    - documento: "cartão CNPJ"
      origem: escritorio
      formato: pdf
      obrigatorio: true
      muda_resultado: false
    - documento: "termo de aprovação SOC-01 com aceite da baixa"
      origem: cliente
      formato: "termo e resposta do cliente"
      obrigatorio: true
      muda_resultado: true
    - documento: "e-CPF dos sócios ou forma de assinatura"
      origem: cliente
      formato: "na lista de assinantes"
      obrigatorio: true
      muda_resultado: false
    - documento: "balancete até a data do encerramento"
      origem: escritorio
      formato: "pdf do Domínio"
      obrigatorio: true
      muda_resultado: true
    - documento: "lista de pendências de impostos e parcelamentos"
      origem: escritorio
      formato: "relatório do fiscal"
      obrigatorio: true
      muda_resultado: true
    - documento: "taxas de licenciamento e da prefeitura, se houver"
      origem: cliente
      formato: pdf
      obrigatorio: false
      muda_resultado: false
    - documento: "documentos físicos a devolver"
      origem: escritorio
      formato: lista
      obrigatorio: false
      muda_resultado: false
    - documento: "acessos da empresa que serão encerrados"
      origem: escritorio
      formato: "lista de acessos dos clientes"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "qual o motivo e a data do encerramento?"
    - "há funcionários, dívidas, parcelamentos ou estoque?"
    - "tem alvará ou licença para cancelar?"
    - "quem fica com os livros e documentos?"
  pare_se:
    - "sem aceite do cliente"
    - "funcionário ainda não rescindido"
    - "parcelamento ou débito sem o cliente estar ciente"
    - "sócio que não assina (o distrato precisa de todos os sócios)"
    - "balancete de encerramento não fechado"
    - "pedido para a IA transmitir o DBE ou abrir portal da Receita Federal (só a contadora, sem robô)"
  fontes:
    - id: "societario:FED-15"
      sustenta: "distrato de LTDA (Cap. II, Seção V): elementos mínimos, cláusulas obrigatórias (valor repartido, quem assume ativo e passivo, guarda dos livros) e assinatura de todos os sócios"
      vigencia: "Anexo IV compilado até a IN DREI 01/2024; IN 81 consolidada até a IN DREI/MEMP 1/2025 (nome empresarial, societario:FED-60); a IN DREI/MEMP 1/2026 (SINREM, societario:FED-20) veio depois: conferir se mexe no manual; vigente em 10/12/2026"
    - id: "societario:PR-06"
      sustenta: "fluxo da baixa de LTDA no Empresa Fácil: DBE antes, FCN da baixa isenta de taxa"
      vigencia: "guia de 2022 com telas até jul/2021"
    - id: "societario:RFB-10"
      sustenta: "DBE de baixa pelo Coletor Nacional"
      vigencia: "atualizada em 02/04/2025"
      observacao: "CC BY-ND: citado por id e link"
    - id: "societario:FED-10"
      sustenta: "Lei 11.598/2007, art. 7º-A: a extinção independe da regularidade fiscal, sem afastar a responsabilidade dos sócios"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: checklist
    caminho: "checklists/SOC-16.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar o checklist da baixa e o pacote em Clientes/<cliente>/<AAAA-MM>/SOC-16/"
    - item: cadastro_cliente
      para: "saber CNPJ, regime, município e sócios do cliente"
    - item: dado
      para: "contrato social e alterações"
      como_obter: "pasta do cliente no escritório ou certidão simplificada pedida pela contadora na Junta Comercial"
    - item: dado
      para: "balancete até a data do encerramento"
      como_obter: "a contadora tira o balancete no Domínio até a data do encerramento e salva na pasta do cliente"
    - item: dado
      para: "pendências de impostos e parcelamentos"
      como_obter: "a contadora tira o relatório de situação fiscal no e-CAC e a consulta da PGFN e salva na pasta do cliente (a IA não entra nesses sistemas)"
    - item: dado
      para: "acessos da empresa que serão encerrados"
      modelo: "modelos/acessos-encerrar.exemplo.csv"
    - item: dado
      para: "lista de assinantes com a forma de assinar de cada sócio"
      modelo: "modelos/assinantes.exemplo.csv"
  entrega: "checklist das três seções com o que a IA preparou (quadro do DBE e da FCN, minuta do distrato conferida com o FED-15, lista de pendências de impostos para o cliente e carta de entrega dos documentos) e o que cada departamento marca; DBE, assinatura, protocolo e mensagens ao cliente só com o ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "protocolo da baixa, distrato registrado, balancete final e protocolo de entrega dos documentos salvos na pasta do cliente"
    - "pacote com o checklist marcado"
  reverificar_em: "2027-05-31"
  casos_de_borda:
    - "empresa com dívida ativa ou parcelamento"
    - "baixa de MEI"
    - "empresa com filial"
    - "sócio falecido"
    - "empresa parada há anos sem declarações"
  caso_teste: "evaluations/casos/SOC-16.md"
  passa_para: "Fiscal e Gestão (cada um tem sua seção no checklist)"
  executora: ac-societario
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, pare_se, fontes, meio, preparo, entrega, evidencia, reverificar_em, caso_teste]
---

# SOC-16 · Checklist | Baixa de empresa

## Passo a passo (texto do POP da Day)

> **Objetivo:** conferir as etapas da baixa de uma empresa e o que o fiscal e a gestão precisam inativar ou encerrar, com responsável e data de saída em cada parte.

**Processo:** Checklist de baixa de empresa
**Departamento:** Legalização (o checklist tem também demandas do fiscal e da gestão)
**Tipo:** Checklist · **Recorrência:** Saída de cliente
**Quando usar:** a cada baixa (encerramento) de empresa de um cliente
**Sistemas e portais:** certificado digital (e-CPF), DBE/FCN, Domínio, lista de acessos dos clientes, Portal do Cliente/Onvio, SIEG e IRIS
**Fonte:** DOC - CHECKLIST BAIXA DE EMPRESA.docx · Contabilidade Estruturada, Aula 16 (Legalização e mapeamento)

---

### 1. Baixa da empresa

- [ ] Consulta de viabilidade
- [ ] Certificado digital – e-CPF dos sócios
- [ ] DBE - FCN
- [ ] Distrato social
- [ ] Protocolar o processo
- [ ] Alterar os dados no sistema Domínio
- [ ] Tirar da lista de acessos dos clientes
- [ ] Fechar/apurar o balancete
- [ ] Enviar as taxas de licenciamento/prefeitura, se tiver
- [ ] Enviar a lista de pendências de impostos, impressa e online, para o cliente estar ciente da dívida
- [ ] Separar a documentação física, com protocolo de entrega, para envio

**Responsável pelo preenchimento:** ____________
**Data de saída:** ____/____/______

---

### 2. Demandas do fiscal

- [ ] Inativar a empresa no Domínio
- [ ] Inativar o Portal do Cliente/Onvio
- [ ] Inativar no SIEG, quando autorizado
- [ ] Inativar o IRIS

**Responsável pelo preenchimento:** ____________
**Data de saída:** ____/____/______

---

### 3. Demandas da gestão

- [ ] Revisão geral
- [ ] Excluir da previsão orçamentária
- [ ] Cobranças adicionais

**Responsável pelo preenchimento:** ____________
**Data de saída:** ____/____/______

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · Aula 16 (Legalização e mapeamento)
