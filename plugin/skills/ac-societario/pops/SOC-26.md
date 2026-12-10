---
codigo: SOC-26
titulo: "POP | Onboarding de Transferência de Contabilidade"
departamento: Societário
skill_executora: ac-entrada-clientes
nivel: E2
onda: 1
fonte_notion: 7145eecf-f008-8354-a120-011f1fd0ca03
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "Início: confirmação da entrada de uma empresa transferida de outro escritório contábil"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "confirmação da entrada e da data de início"
      origem: escritorio
      formato: "termo SOC-32"
      obrigatorio: true
      muda_resultado: true
    - documento: "contrato social e cartão CNPJ"
      origem: cliente
      formato: pdf
      obrigatorio: true
      muda_resultado: false
    - documento: "autorização de acesso no e-CAC e relatório de pendências"
      origem: contadora
      formato: pdf
      obrigatorio: true
      muda_resultado: true
    - documento: "documentos da contabilidade anterior"
      origem: cliente
      formato: "pdf e arquivos"
      obrigatorio: true
      muda_resultado: false
    - documento: "certificados e acessos (e-CPF, e-CNPJ), sem receber senha por mensagem"
      origem: cliente
      formato: texto
      obrigatorio: true
      muda_resultado: false
    - documento: "taxas, licenças e alvará"
      origem: cliente
      formato: pdf
      obrigatorio: false
      muda_resultado: false
    - documento: parcelamentos
      origem: contadora
      formato: "relatório de pendências"
      obrigatorio: true
      muda_resultado: true
    - documento: "contrato de prestação de serviços"
      origem: escritorio
      formato: pdf
      obrigatorio: true
      muda_resultado: false
    - documento: "dados de funcionários e pró-labore"
      origem: contadora
      formato: "modelos/entrada-cliente-decisoes.exemplo.md"
      obrigatorio: true
      muda_resultado: true
  entrevista:
    - "qual a data de início?"
    - "o contador anterior entregou os documentos?"
    - "há parcelamento ou pendência?"
    - "há lucros até 2025 com distribuição aprovada até 31/12/2025 e ainda a pagar?"
    - "tem funcionários?"
    - "o cliente já foi orientado sobre notas e despesas?"
  pare_se:
    - "departamento com item sem responsável ou sem data"
    - "pendência sem próxima ação"
    - "contador anterior sem entregar documentos"
    - "parcelamento ou dívida que o cliente desconhece"
    - "empresa não cadastrada no Domínio"
    - "lucros até 2025 a pagar sem a ata de aprovação: a contadora decide se há retenção de 10% (Lei 15.270/2025)"
  fontes:
    - id: "contabil:ctb-024"
      sustenta: "Res. CFC 1.590/2020: contrato escrito (arts. 1º e 2º); a contabilidade anterior comunica os fatos ao novo responsável (art. 8º), devolve livros e documentos na forma do distrato (art. 9º) e cumpre as obrigações acessórias das competências do contrato dela (art. 10)"
      vigencia: "vigente desde 01/07/2020; art. 11 revogado pela Res. CFC 1.703/2023"
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026: acesso do escritório pela autorização de acesso do titular; art. 13 veda automação nos serviços digitais da Receita, por isso o relatório de pendências é tirado pela contadora"
      vigencia: "06/04/2026, DOU 09/04/2026"
    - id: "comum:dp-013"
      sustenta: "Lei 15.270/2025: lucros apurados até 2025 com distribuição aprovada até 31/12/2025 e pagos nos termos do ato ficam fora da retenção de 10% (Lei 9.250, art. 6º-A, § 3º) e da tributação mínima se pagos de 2026 a 2028 (art. 16-A, § 1º, XII)"
      vigencia: "vigente desde 01/01/2026"
    - id: "comum:FED-58"
      sustenta: "STF, ADIs 7.912 e 7.914: liminar que estendeu a 31/01/2026 o prazo de aprovação dos lucros de 2025; referendo não confirmado"
      vigencia: "decisão de 26/12/2025"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: modelo
    caminho: "modelos/SOC-26-checklist-transferencia.md"
  preparo:
    - item: pasta_escritorio
      para: "ler os documentos recebidos e guardar o checklist e o pacote em Clientes/<cliente>/<AAAA-MM>/SOC-26/"
    - item: cadastro_cliente
      para: "saber razão social, CNPJ, regime, município, sócios e contato do cliente"
    - item: dado
      para: "decisões da contadora: data de início, pró-labore, funcionários, quem emite as notas e responsável de cada departamento"
      modelo: "modelos/entrada-cliente-decisoes.exemplo.md"
    - item: dado
      para: "relatório de pendências e parcelamentos do cliente na Receita Federal"
      como_obter: "a contadora tira o relatório no e-CAC com a autorização de acesso do SOC-18 e salva na pasta do cliente (a IA não entra no e-CAC)"
    - item: dado
      para: "documentos da contabilidade anterior"
      como_obter: "pedido feito pela lista do SOC-30; a contabilidade anterior ou o cliente manda e a contadora salva na pasta"
  entrega: "checklist das sete seções mais o encerramento executados, com responsável, datas de recebimento e saída, itens não aplicáveis justificados e pendências com responsável e próxima ação; ações nos sistemas só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "checklist final salvo no Notion com todos os departamentos preenchidos e a revisão da Gestão registrada"
  reverificar_em: "2027-05-31"
  casos_de_borda:
    - "Pendências devem permanecer abertas, com responsável definido, antes do handoff (ver orientações de uso)"
  caso_teste: "evaluations/casos/SOC-26.md"
  passa_para: "Gestão: revisão geral, com todos os departamentos finalizados (conclusão do processo)"
  executora: ac-entrada-clientes
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, fontes, meio, preparo, entrega, reverificar_em, caso_teste]
---

# SOC-26 · POP | Onboarding de Transferência de Contabilidade

> **Como a IA ajuda neste POP:** preenche as sete seções e o encerramento com o modelo `modelos/SOC-26-checklist-transferencia.md`, a partir do que está na pasta do cliente, marca N/A com motivo e deixa cada pendência com responsável e próxima ação. Não fecha o processo sem a revisão da Gestão. A IA não entra no e-CAC e não recebe senha. Ações nos sistemas, envios e cobrança só com o ok da contadora.

> **Atualização de legislação (10/12/2026):** a "procuração" da seção 1 agora é a autorização de acesso da IN RFB 2.320/2026, pelo SOC-18 (`comum:RFB-28`). No contábil, conferir a ata de aprovação dos lucros até 2025 e o saldo a pagar (Lei 15.270/2025, `comum:dp-013`): o controle passa para a ac-contabil.

## Passo a passo (texto do POP da Day)

> **Objetivo:** garantir que a transferência de contabilidade seja cadastrada, conferida e encaminhada por todos os departamentos, sem pendências sem responsável.

**Processo:** Onboarding de transferência de contabilidade
**Início:** confirmação da entrada de uma empresa transferida de outro escritório contábil
**Conclusão:** revisão geral pela Gestão, com todos os departamentos finalizados
**Fonte:** DOC 7 — Checklist de Transferência de Contabilidade

### Orientações de uso

1. Cada departamento deve executar e marcar apenas as atividades sob sua responsabilidade.
2. Ao concluir a etapa, preencher o responsável e as datas de recebimento e saída.
3. Quando um item não se aplicar, registrar "N/A" e uma justificativa curta.
4. Pendências devem permanecer abertas, com responsável definido, antes do handoff.
5. A Gestão encerra o processo somente após a revisão geral.

---

### 1. Societário

- [ ] Criar grupo no WhatsApp com os sócios.
- [ ] Providenciar o contrato de prestação de serviços contábeis.
- [ ] Solicitar documentos à empresa e/ou à contabilidade anterior.
- [ ] Pedir ao cliente a autorização de acesso para a Soluconte (SOC-18) e validar.
- [ ] Emitir o Relatório de Pendências no e-CAC e encaminhá-lo ao cliente.
- [ ] Verificar taxas e certificados do Corpo de Bombeiros, taxas de licenciamento e alvará.
- [ ] Conferir certificados digitais e acessos:
  - [ ] e-CPF
  - [ ] e-CNPJ
  - [ ] Outros: __
- [ ] Cadastrar o cliente no Notion.
- [ ] Cadastrar no controle de certificados digitais.
- [ ] Cadastrar no controle de licenciamento e alvará.
- [ ] Cadastrar no sistema Domínio.
- [ ] Inserir a documentação no Portal do Cliente.

**Responsável pelo preenchimento:** __
**Data de recebimento:** __/__/__
**Data de saída:** __/__/__

---

### 2. Financeiro

- [ ] Cadastrar no Asaas e emitir boleto, quando necessário.
- [ ] Montar a caixa de boas-vindas.
- [ ] Conferir o contrato de prestação de serviços.
- [ ] Cadastrar no Notion, no controle de vencimento de contratos.

**Responsável pelo preenchimento:** __
**Data de recebimento:** __/__/__
**Data de saída:** __/__/__

---

### 3. Fiscal

- [ ] Liberar o Portal do Cliente.
- [ ] Cadastrar no IRIS.
- [ ] Obter acesso ao ISS e ao emissor de notas.
- [ ] Inserir os acessos na planilha de Acessos do Fiscal.
- [ ] Verificar se há parcelamento ativo ou necessidade de parcelamento.
- [ ] Verificar pendências do MEI, quando aplicável.
- [ ] Definir se a Soluconte emitirá notas fiscais:
  - [ ] Sim
  - [ ] Não
- [ ] Encaminhar a Planilha de Notas para emissão, quando aplicável.
- [ ] Definir se será enviada guia MEI de terceiros:
  - [ ] Sim
  - [ ] Não

**Responsável pelo preenchimento:** __
**Data de recebimento:** __/__/__
**Data de saída:** __/__/__

---

### 4. Contábil

- [ ] Enviar e explicar ao cliente a Planilha de Despesas para serviços.
- [ ] Explicar quais documentos devem ser enviados mensalmente à Soluconte e onde enviá-los.
- [ ] Inserir a empresa no SIEG, quando autorizado.

**Responsável pelo preenchimento:** __
**Data de recebimento:** __/__/__
**Data de saída:** __/__/__

---

### 5. Folha / Departamento Pessoal

- [ ] Cadastrar no Domínio.
- [ ] Verificar se a empresa possui funcionários.
- [ ] Verificar se há pró-labore.
- [ ] Inserir na planilha de eSocial zerado ou pró-labore fixo, quando aplicável.
- [ ] Enviar eSocial ou DCTFWeb, caso necessário.
- [ ] Registrar as particularidades no módulo de DP no Notion.
- [ ] Definir se a Soluconte fará contrato de serviços de terceiros:
  - [ ] Sim
  - [ ] Não
  - [ ] Não se aplica

**Responsável pelo preenchimento:** __
**Data de recebimento:** __/__/__
**Data de saída:** __/__/__

---

### 6. Controladoria

- [ ] Verificar se foram repassadas as informações sobre parcelamentos e pendências.
- [ ] Verificar se foram dadas as orientações sobre notas e planilha.
- [ ] Analisar a tributação da empresa e orientar a equipe.
- [ ] Verificar se foi dada a orientação sobre pró-labore.
- [ ] Verificar se todo o licenciamento e o processo societário foram concluídos.

**Responsável pelo preenchimento:** __
**Data de recebimento:** __/__/__
**Data de saída:** __/__/__

---

### 7. Gestão

- [ ] Incluir a empresa na previsão orçamentária.
- [ ] Verificar se as cobranças foram efetuadas.
- [ ] Verificar se houve serviços adicionais.
- [ ] Realizar a revisão geral da tributação.

**Responsável pelo preenchimento:** __
**Data de recebimento:** __/__/__
**Data de saída:** __/__/__

---

### Encerramento do processo

- [ ] Todos os departamentos preencheram responsável e datas.
- [ ] Itens não aplicáveis estão identificados e justificados.
- [ ] Pendências possuem responsável e próxima ação.
- [ ] Documentos e acessos foram armazenados nos locais definidos.
- [ ] Gestão realizou a revisão final.

> **Critério de conclusão:** o onboarding só pode ser encerrado quando todos os departamentos estiverem concluídos ou quando cada pendência restante tiver responsável, prazo e evidência registrados.

**Versão em PDF:** (anexo no Notion)
