---
codigo: SOC-15
titulo: "Checklist | Alteração contratual"
departamento: Societário
skill_executora: ac-societario
nivel: E1
onda: 2
fonte_notion: cd85eecf-f008-830a-a7f9-81ccf14e2978
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "A cada alteração contratual de um cliente"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "contrato social vigente e alterações anteriores"
      origem: cliente
      formato: pdf
      obrigatorio: true
      muda_resultado: true
    - documento: "cartão CNPJ atualizado"
      origem: escritorio
      formato: pdf
      obrigatorio: true
      muda_resultado: false
    - documento: "termo de aprovação SOC-01 com aceite do cliente"
      origem: cliente
      formato: "termo e resposta do cliente"
      obrigatorio: true
      muda_resultado: true
    - documento: "descrição do que muda: sócio entra ou sai, endereço, atividades, capital, nome ou administração"
      origem: cliente
      formato: "no termo SOC-01"
      obrigatorio: true
      muda_resultado: true
    - documento: "documentos dos sócios novos (SOC-10)"
      origem: cliente
      formato: "pdf ou imagem"
      obrigatorio: false
      muda_resultado: false
    - documento: "e-CPF dos sócios ou forma de assinatura"
      origem: cliente
      formato: "na lista de assinantes"
      obrigatorio: true
      muda_resultado: false
    - documento: "CNAEs novos definidos pela contadora"
      origem: contadora
      formato: texto
      obrigatorio: false
      muda_resultado: true
    - documento: "comprovante das taxas"
      origem: contadora
      formato: pdf
      obrigatorio: false
      muda_resultado: false
    - documento: "contrato de prestação de serviços contábeis, se for novo"
      origem: escritorio
      formato: pdf
      obrigatorio: false
      muda_resultado: false
  entrevista:
    - "o que exatamente muda?"
    - "entra ou sai sócio e quem assina a venda das quotas?"
    - "o novo endereço fica no mesmo município?"
    - "a atividade nova exige licença?"
    - "muda o pró-labore ou a administração?"
  pare_se:
    - "falta o aceite do cliente"
    - "contrato vigente indisponível"
    - "sócio que sai não assina"
    - "mudança de município (inscrição e alvarás mudam) ou de UF"
    - "CNAE novo sem decisão da contadora"
    - "empresa com pendência que impeça o registro"
    - "pedido para a IA transmitir o DBE ou abrir portal da Receita Federal (só a contadora, sem robô)"
  fontes:
    - id: "societario:FED-15"
      sustenta: "alteração contratual de LTDA (Cap. II, Seção IV): documentos, quem assina (ME e EPP com mais da metade do capital, sem ata), elementos mínimos e exigências por tipo de mudança; modelos do Cap. III"
      vigencia: "Anexo IV compilado até a IN DREI 01/2024; IN 81 consolidada até a IN DREI/MEMP 1/2025 (nome empresarial, societario:FED-60); a IN DREI/MEMP 1/2026 (SINREM, societario:FED-20) veio depois: conferir se mexe no manual; vigente em 10/12/2026"
    - id: "societario:PR-03"
      sustenta: "JUCEPAR, RP 01/2023: documento natodigital com assinatura eletrônica, endereço no preâmbulo e foro"
      vigencia: "alterada pelas RP 1/2024 e 2/2025"
    - id: "societario:RFB-10"
      sustenta: "DBE e FCN de alteração pelo Coletor Nacional (alterações seguem o fluxo antigo depois do MAT)"
      vigencia: "atualizada em 02/04/2025"
      observacao: "CC BY-ND: citado por id e link"
    - id: "societario:PR-16"
      sustenta: "viabilidade, FCN, taxa e protocolo da alteração no portal Empresa Fácil"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: checklist
    caminho: "checklists/SOC-15.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar o checklist executado e o pacote em Clientes/<cliente>/<AAAA-MM>/SOC-15/"
    - item: cadastro_cliente
      para: "saber CNPJ, regime, município e sócios atuais do cliente"
    - item: dado
      para: "contrato social vigente e alterações anteriores"
      como_obter: "pasta do cliente no escritório ou certidão simplificada pedida pela contadora na Junta Comercial"
    - item: dado
      para: "o que muda na alteração, como o cliente aceitou no termo do SOC-01"
      modelo: "modelos/alteracao.exemplo.csv"
    - item: dado
      para: "dados dos sócios que entram"
      modelo: "modelos/dados-socios.exemplo.csv"
      obrigatorio: false
    - item: dado
      para: "lista de assinantes com a forma de assinar de cada sócio"
      modelo: "modelos/assinantes.exemplo.csv"
  entrega: "checklist das seis seções com o que a IA preparou (dados da viabilidade, quadro do DBE e da FCN, minuta da alteração com as cláusulas alteradas, lista do que falta) e o que cada departamento marca; DBE, taxa, assinatura e protocolo ficam com a contadora, depois do ok dela"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "protocolo e alteração registrada salvos em PDF, dados atualizados no Domínio e documentos novos no Voecloud"
    - "pacote com o checklist marcado e a minuta conferida"
  reverificar_em: "2027-05-31"
  casos_de_borda:
    - "saída de sócio com cessão de quotas"
    - "mudança de endereço para outro município"
    - "inclusão de atividade que exige licença"
    - "mudança de enquadramento ME ou EPP"
    - "sócio casado com regime de bens a registrar"
  caso_teste: "evaluations/casos/SOC-15.md"
  passa_para: "Financeiro, Fiscal, DP, Controladoria e Gestão (cada um tem sua seção no checklist)"
  executora: ac-societario
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, pare_se, fontes, meio, preparo, entrega, evidencia, reverificar_em, caso_teste]
---

# SOC-15 · Checklist | Alteração contratual

## Passo a passo (texto do POP da Day)

> **Objetivo:** organizar, departamento por departamento, as demandas de uma alteração contratual, com responsável e datas de recebimento e saída em cada etapa.

**Processo:** Onboarding de alteração contratual
**Departamento:** Legalização (o checklist passa por Societário, Financeiro, Fiscal, DP, Controladoria e Gestão)
**Tipo:** Checklist · **Recorrência:** Por demanda
**Quando usar:** a cada alteração contratual de um cliente
**Sistemas e portais:** certificado digital (e-CPF), DBE/FCN, Domínio, prefeitura, Voecloud, planilha financeira e Receita Estadual
**Fonte:** DOC - CHECKLIST ALTERAÇÃO CONTRATUAL.docx · Contabilidade Estruturada, Aula 16 (Legalização e mapeamento)

---

### 1. Demandas do societário

- [ ] Termo de aprovação
- [ ] Consulta de viabilidade
- [ ] Certificado digital – e-CPF dos sócios
- [ ] DBE - FCN
- [ ] Alteração do contrato social
- [ ] Pagamento das taxas
- [ ] Protocolar o processo
- [ ] Enviar taxas/certificados/alvarás atualizados
- [ ] Contrato de prestação de serviços contábeis, quando necessário
- [ ] Alterar os dados no sistema Domínio
- [ ] Enviar a documentação para o cliente
- [ ] Verificar se teve alteração de cadastro na prefeitura
- [ ] Verificar se precisa de certificado digital
- [ ] Cobrar o saldo do pagamento do processo
- [ ] Avisar a equipe de que a documentação está atualizada no Voecloud

**Responsável pelo preenchimento:** ____________
**Data de recebimento:** ____/____/______
**Data de saída:** ____/____/______

---

### 2. Demandas do financeiro

- [ ] Verificar se foi tudo pago ou se será cobrado nos honorários
- [ ] Atualizar a planilha financeira
- [ ] Cobrar o cliente quando necessário

**Responsável pelo preenchimento:** ____________
**Data de recebimento:** ____/____/______
**Data de saída:** ____/____/______

---

### 3. Demandas do fiscal

- [ ] Alterar os dados fiscais no sistema, quando necessário
- [ ] Cadastro na Receita Estadual para emissão de notas, quando necessário
- [ ] Passar para a Day

**Responsável pelo preenchimento:** ____________
**Data de recebimento:** ____/____/______
**Data de saída:** ____/____/______

---

### 4. Demandas do DP

- [ ] Se for alteração de sócio, verificar se terá pró-labore

**Responsável pelo preenchimento:** ____________
**Data de recebimento:** ____/____/______
**Data de saída:** ____/____/______

---

### 5. Demandas da controladoria

- [ ] Revisão geral

**Responsável pelo preenchimento:** ____________
**Data de recebimento:** ____/____/______
**Data de saída:** ____/____/______

---

### 6. Demandas da gestão

- [ ] Revisão geral
- [ ] Verificar o financeiro

**Responsável pelo preenchimento:** ____________
**Data de recebimento:** ____/____/______
**Data de saída:** ____/____/______

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · Aula 16 (Legalização e mapeamento)
