---
codigo: SOC-27
titulo: "Checklist | Desenquadramento do MEI"
departamento: Societário
skill_executora: ac-societario
nivel: E1
onda: 2
fonte_notion: eac5eecf-f008-8229-a649-01046ce8742f
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "A cada desenquadramento de MEI de um cliente"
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
    - documento: "relatório de notas emitidas e extratos do ano para somar a receita mês a mês"
      origem: cliente
      formato: "modelos/faturamento-mes-a-mes.exemplo.csv"
      obrigatorio: true
      muda_resultado: true
    - documento: "DAS pagos e declaração anual do MEI"
      origem: contadora
      formato: "relatório do PGMEI tirado pela contadora"
      obrigatorio: true
      muda_resultado: true
    - documento: "documentos do titular"
      origem: cliente
      formato: "pdf ou imagem"
      obrigatorio: true
      muda_resultado: false
    - documento: "atividades futuras e endereço"
      origem: cliente
      formato: "modelos/desenquadramento-decisoes.exemplo.md"
      obrigatorio: true
      muda_resultado: true
    - documento: "sócios novos, se houver (SOC-10)"
      origem: cliente
      formato: "modelos/dados-socios.exemplo.csv"
      obrigatorio: false
      muda_resultado: true
    - documento: "certificado digital ou forma de assinatura"
      origem: cliente
      formato: texto
      obrigatorio: true
      muda_resultado: false
    - documento: "dados de funcionários, se houver"
      origem: cliente
      formato: texto
      obrigatorio: false
      muda_resultado: false
    - documento: "pendências do MEI"
      origem: contadora
      formato: "relatório do PGMEI tirado pela contadora"
      obrigatorio: true
      muda_resultado: true
  entrevista:
    - "por que está desenquadrando: excesso de receita, atividade, sócio ou escolha do cliente?"
    - "em que mês passou do limite?"
    - "vai virar sociedade limitada ou outro tipo?"
    - "quais as atividades novas?"
    - "há funcionários ou pendências?"
  pare_se:
    - "faturamento acima do limite sem a data do excesso apurada (a contadora decide como tratar)"
    - "regime e atividades novas sem decisão da contadora"
    - "DAS em atraso sem plano"
    - "receita de 2027 medida com o teto de R$ 110 mil sem a contadora ter conferido a condição do art. 3º da LC 238/2026 (lei orçamentária de 2027)"
    - "vedação ao Simples Nacional (a empresa sai do Simples, não só do Simei): a contadora decide"
    - "titular que não assina"
    - "empresa com funcionários"
  fontes:
    - id: "societario:RFB-26"
      sustenta: "Perguntão MEI, seção 6: limite de R$ 81 mil em 2026, limite proporcional de quem começou no ano, efeitos do desenquadramento por excesso de até 20% e acima de 20%, e pergunta 6.6: desenquadrar do Simei não exclui do Simples Nacional, salvo vedação"
      vigencia: "atualizado em 29/04/2025; não reflete a LC 238/2026"
    - id: "comum:RFB-23"
      sustenta: "Res. CGSN 190/2026: regra do desenquadramento do MEI por excesso de até 20%"
      vigencia: "DOU 10/08/2026; efeitos em regra em 01/01/2027"
    - id: "comum:RFB-24"
      sustenta: "LC 238/2026: teto de R$ 110 mil em 2027 (art. 2º, transição; R$ 9.166,67 por mês para quem começa no ano) e R$ 140 mil a partir de 2028, com a ampliação condicionada pelo art. 3º (previsão na lei orçamentária); até 2 empregados só para MEI de atividade rural (art. 18-C)"
      vigencia: "21/10/2026"
    - id: "societario:RFB-27"
      sustenta: "serviço gov.br para comunicar o desenquadramento do Simei e sistema Deixar de ser MEI, com conta gov.br prata ou ouro"
      vigencia: "página modificada em 21/07/2026"
    - id: "comum:RFB-22"
      sustenta: "Res. CGSN 183/2025: declaração anual do MEI (DASN-Simei) e opção pelo Simples junto ao CNPJ"
      vigencia: "26/09/2025, DOU 13/10/2025"
    - id: "comum:RFB-21"
      sustenta: "Res. CGSN 140/2018, Anexo XI: ocupações permitidas ao MEI, para o desenquadramento por atividade"
      vigencia: "multivigente, até a Res. CGSN 198 de 16/11/2026"
    - id: "societario:FED-14"
      sustenta: "IN DREI 81/2020: transformação de empresário individual em Ltda (art. 43); a regra do nome do MEI desenquadrado saiu do art. 18-B (revogado) e está no societario:FED-60"
      vigencia: "consolidada até a IN DREI/MEMP 01/2025"
    - id: "societario:FED-60"
      sustenta: "IN DREI/MEMP 1/2025, art. 6º, § 2º: o empresário individual desenquadrado da condição de MEI altera o nome empresarial na Junta, se for o caso, com viabilidade de nome deferida (o art. 35 revogou os arts. 18 a 26 da IN DREI 81/2020)"
      vigencia: "05/01/2025, DOU 08/01/2025"
    - id: "comum:FED-57"
      sustenta: "Res. CGSN 194/2026: opção pelo Simples para 2027 só de 01/09 a 15/10/2026 (sem janela em janeiro de 2027) e opção pelo regime regular de IBS e CBS até 30/10/2026"
      vigencia: "DOU 28/09/2026"
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026: autorização de acesso no lugar da procuração do e-CAC (SOC-18)"
      vigencia: "DOU 09/04/2026"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/limite_mei.py"
    dados:
      - "dados/mei-limites-2026.json"
    descricao: "soma a receita mês a mês, compara com o limite do ano (proporcional se a empresa começou no ano) e mede o mês em que passou, o excesso e a faixa de 20%; 2027 (R$ 110 mil) é condicional e só roda com --condicao-confirmada depois de a contadora conferir a lei orçamentária de 2027; o efeito é decisão da contadora"
  meio:
    tipo: checklist
    caminho: "checklists/SOC-27.md"
  preparo:
    - item: pasta_escritorio
      para: "ler o CCMEI e a receita do ano e guardar o quadro, o checklist e o pacote em Clientes/<cliente>/<AAAA-MM>/SOC-27/"
    - item: cadastro_cliente
      para: "saber CNPJ, município, atividade e início do MEI"
    - item: dado
      para: "receita do ano, mês a mês, com a fonte de cada número"
      modelo: "modelos/faturamento-mes-a-mes.exemplo.csv"
    - item: dado
      para: "decisões: motivo, atividades futuras, endereço, tipo de empresa, regime, sócios novos e funcionários"
      modelo: "modelos/desenquadramento-decisoes.exemplo.md"
    - item: dado
      para: "DAS pagos, declaração anual e pendências do MEI"
      como_obter: "a contadora tira o extrato no PGMEI e a situação no Simei e salva na pasta do cliente (sistemas da Receita: a IA não entra)"
  entrega: "checklist das sete seções executado, quadro da receita mensal do ano com o acumulado gerado pelo scripts/limite_mei.py para a contadora conferir, lista de pendências do MEI e minuta do contrato social pelo SOC-29, tudo pronto para conferir; comunicação do desenquadramento, pedido no portal, protocolo e pagamento de taxas só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "protocolo da alteração, novo cartão CNPJ, cadastro no Domínio e documentos na pasta do cliente"
  reverificar_em: "2027-01-31"
  casos_de_borda:
    - "desenquadramento retroativo"
    - "MEI com pendências"
    - "MEI com funcionário"
    - "desenquadramento por entrada de sócio"
    - "titular com outras inscrições"
  caso_teste: "evaluations/casos/SOC-27.md"
  passa_para: "Societário, Financeiro, Fiscal, Folha, Contábil, Controladoria e Gestão (cada um tem sua seção no checklist)"
  executora: ac-societario
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, fontes, calculo, meio, preparo, entrega, reverificar_em, caso_teste]
---

# SOC-27 · Checklist | Desenquadramento do MEI

> **Como a IA ajuda neste POP:** soma a receita do ano com `scripts/limite_mei.py` (limite e faixas em `dados/mei-limites-2026.json`), mostra à contadora o mês em que passou e a faixa do excesso e preenche o checklist `checklists/SOC-27.md`. Quem decide o efeito e comunica o desenquadramento é a contadora (ou o titular), no Simei e no PGMEI: sistemas da Receita, sem robô. A minuta do contrato vem do SOC-29.

> **Atualização de legislação (10/12/2026):** o desenquadramento do Simei não exclui do Simples Nacional: a empresa segue optante e passa ao PGDAS-D, salvo vedação (Perguntão MEI, pergunta 6.6, `societario:RFB-26`). Não se faz nova opção; se houver vedação e a empresa precisar optar de novo, a opção para 2027 já fechou em 15/10/2026 (Res. CGSN 194/2026, `comum:FED-57`) e a contadora decide. A "procuração" agora é a autorização de acesso do SOC-18 (IN RFB 2.320/2026, `comum:RFB-28`). O nome do MEI desenquadrado segue a IN DREI/MEMP 1/2025, art. 6º, § 2º (`societario:FED-60`), que revogou os arts. 18 a 26 da IN DREI 81/2020.

## Passo a passo (texto do POP da Day)

> **Objetivo:** organizar, departamento por departamento, tudo o que precisa ser feito no desenquadramento de um MEI, com responsável e datas de recebimento e saída em cada etapa.

**Processo:** Onboarding de desenquadramento de MEI
**Departamento:** Legalização (o checklist passa por Societário, Financeiro, Fiscal, Folha, Contábil, Controladoria e Gestão)
**Tipo:** Checklist · **Recorrência:** Por demanda
**Quando usar:** a cada desenquadramento de MEI de um cliente
**Sistemas e portais:** WhatsApp, certificado digital (e-CPF e e-CNPJ), Simples Nacional, Notion, Domínio, Portal do Cliente/Onvio, Asaas (Assinaturas), Receita Estadual, prefeitura, eSocial, DCTFWeb, Drive, servidor, Acessórias, SIEG e IRIS
**Fonte:** DOC - CHECKLIST DE DESENQUADRAMENTO.docx · Contabilidade Estruturada, Aula 16 (Legalização e mapeamento)

---

### 1. Demandas do societário

- [ ] Grupo no WhatsApp com os sócios
- [ ] Termo de aprovação
- [ ] Consulta de viabilidade
- [ ] Certificado digital – e-CPF dos sócios
- [ ] Contrato social
- [ ] Pagamento das taxas
- [ ] Protocolar o processo
- [ ] Pedir ao cliente a autorização de acesso para a Soluconte (SOC-18) e validar
- [ ] Conferir no Portal do Simples se a empresa segue optante e se há vedação (sair do MEI não tira do Simples; não fazer nova opção)
- [ ] Enviar taxas/certificados do Corpo de Bombeiros, taxas de licenciamento e alvará
- [ ] Inserir no Notion
- [ ] Cadastrar no Domínio
- [ ] Necessário certificado digital e-CNPJ?
  - [ ] Sim
  - [ ] Não
- [ ] Contrato de prestação de serviços contábeis
- [ ] Colocar os documentos no Portal do Cliente
- [ ] Cobrar o saldo do pagamento do processo
- [ ] Agendar a reunião de onboarding

**Responsável pelo preenchimento:** ____________
**Data de recebimento:** ____/____/______
**Data de saída:** ____/____/______

---

### 2. Demandas do financeiro

- [ ] Cadastrar no Asaas
- [ ] Gerar boletos recorrentes em Assinaturas
- [ ] Cadastrar no Notion – controle de vencimento de contratos
- [ ] Emitir nota fiscal quando necessário (ver com a Day)
- [ ] Conferir o contrato de prestação de serviços
- [ ] Montar a caixinha de boas-vindas

**Responsável pelo preenchimento:** ____________
**Data de recebimento:** ____/____/______
**Data de saída:** ____/____/______

---

### 3. Demandas do fiscal

- [ ] Parametrização da empresa no sistema Domínio
- [ ] Cadastrar e liberar o Portal do Cliente/Onvio
- [ ] Cadastrar no Notion a orientação tributária
- [ ] Cadastro na Receita Estadual para emissão de notas fiscais de comércio (verificar o estado do cliente)
- [ ] Cadastro na prefeitura para emissão de notas fiscais de serviços
- [ ] A Soluconte irá emitir as notas fiscais?
  - [ ] Sim
  - [ ] Não
- [ ] Será enviada guia do MEI de terceiros?
  - [ ] Sim
  - [ ] Não
- [ ] Enviar a Planilha de Notas (se for o caso) para emissão
- [ ] Verificar se possui pendências de quando era MEI e parcelar, se for necessário
- [ ] Declaração anual do MEI

**Responsável pelo preenchimento:** ____________
**Data de recebimento:** ____/____/______
**Data de saída:** ____/____/______

---

### 4. Demandas da folha

- [ ] Cadastrar no sistema – Folha
- [ ] Enviar os dados iniciais do eSocial
- [ ] Entregar a DCTFWeb da abertura/competência inicial da empresa
- [ ] Terá pró-labore?
  - [ ] Sim
  - [ ] Não
- [ ] Inserir no Notion / listagem do eSocial zerado ou pró-labore fixo
- [ ] Quando houver funcionários, inserir as particularidades no Notion
- [ ] Liberar a documentação física para arquivo / colocar no Drive
- [ ] A Soluconte irá fazer contrato de serviços de terceiros?

**Responsável pelo preenchimento:** ____________
**Data de recebimento:** ____/____/______
**Data de saída:** ____/____/______

---

### 5. Demandas do contábil

- [ ] Enviar e explicar a Planilha de Despesas para o cliente (serviços)
- [ ] Inserir o capital social na contabilidade
- [ ] Montar a pastinha do cliente no servidor

**Responsável pelo preenchimento:** ____________
**Data de recebimento:** ____/____/______
**Data de saída:** ____/____/______

---

### 6. Controladoria

- [ ] Cadastrar no Acessórias
- [ ] Cadastrar no SIEG
- [ ] Cadastrar no IRIS
- [ ] Revisar o cadastro no Domínio
- [ ] Verificar se foi passado o pró-labore
- [ ] Verificar se foi passada a orientação sobre Simples e notas
- [ ] Verificar se foram feitos os cadastros do licenciamento
- [ ] Enviar o manual do cliente e a apresentação de onboarding

**Responsável pelo preenchimento:** ____________
**Data de recebimento:** ____/____/______
**Data de saída:** ____/____/______

---

### 7. Demandas da gestão

- [ ] Revisão geral

**Responsável pelo preenchimento:** ____________
**Data de recebimento:** ____/____/______
**Data de saída:** ____/____/______

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · Aula 16 (Legalização e mapeamento)
