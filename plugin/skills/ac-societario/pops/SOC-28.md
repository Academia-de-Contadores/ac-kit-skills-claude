---
codigo: SOC-28
titulo: "Checklist | Transformação de MEI"
departamento: Societário
skill_executora: ac-societario
nivel: E1
onda: 2
fonte_notion: d255eecf-f008-823a-a9d8-815664673acb
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "A cada transformação de MEI de um cliente"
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
    - documento: "documentos do titular e dos sócios novos"
      origem: cliente
      formato: "modelos/dados-socios.exemplo.csv"
      obrigatorio: true
      muda_resultado: false
    - documento: "atividades futuras e endereço"
      origem: cliente
      formato: "modelos/desenquadramento-decisoes.exemplo.md"
      obrigatorio: true
      muda_resultado: true
    - documento: "valor do acervo ou capital"
      origem: contadora
      formato: "balanço de transformação ou relação de bens"
      obrigatorio: true
      muda_resultado: true
    - documento: "faturamento do ano"
      origem: cliente
      formato: "modelos/faturamento-mes-a-mes.exemplo.csv"
      obrigatorio: true
      muda_resultado: false
    - documento: "DAS e declaração anual do MEI"
      origem: contadora
      formato: "relatório do PGMEI tirado pela contadora"
      obrigatorio: true
      muda_resultado: false
    - documento: "certificado digital ou forma de assinatura"
      origem: cliente
      formato: texto
      obrigatorio: true
      muda_resultado: false
    - documento: "contrato de prestação de serviços"
      origem: escritorio
      formato: pdf
      obrigatorio: true
      muda_resultado: false
    - documento: "dados de funcionários, se houver"
      origem: cliente
      formato: texto
      obrigatorio: false
      muda_resultado: false
  entrevista:
    - "o que motiva a transformação: crescimento, sócio ou nova atividade?"
    - "mantém o mesmo CNPJ?"
    - "quais as atividades novas e o endereço?"
    - "qual o capital?"
    - "tem funcionários?"
  pare_se:
    - "regime e CNAE sem decisão da contadora"
    - "MEI com pendência de DAS"
    - "sócio que não assina"
    - "endereço sem uso permitido"
    - "capital sem base (balanço ou acervo)"
    - "vedação ao Simples Nacional na nova forma (por exemplo, sócio pessoa jurídica ou sócio domiciliado no exterior): a contadora decide"
  fontes:
    - id: "societario:FED-14"
      sustenta: "IN DREI 81/2020, art. 43: transformação do registro de empresário individual (inclusive MEI) em Ltda"
      vigencia: "consolidada até a IN DREI/MEMP 01/2025"
    - id: "societario:PR-12"
      sustenta: "modelos de transformação de empresário individual em Ltda da JUCEPAR, usados só como apoio"
      vigencia: "sem data"
    - id: "societario:RFB-27"
      sustenta: "sistema Deixar de ser MEI e comunicação do desenquadramento do Simei, com conta gov.br prata ou ouro"
      vigencia: "página modificada em 21/07/2026"
    - id: "comum:RFB-22"
      sustenta: "Res. CGSN 183/2025: declaração anual do MEI (DASN-Simei) e opção pelo Simples junto ao CNPJ"
      vigencia: "26/09/2025, DOU 13/10/2025"
    - id: "comum:RFB-24"
      sustenta: "LC 238/2026: teto de R$ 110 mil em 2027 e R$ 140 mil a partir de 2028, com a ampliação condicionada pelo art. 3º; até 2 empregados só para MEI de atividade rural (art. 18-C)"
      vigencia: "21/10/2026"
    - id: "societario:RFB-26"
      sustenta: "Perguntão MEI, pergunta 6.6: desenquadrar do Simei não exclui do Simples Nacional, salvo vedação"
      vigencia: "atualizado em 29/04/2025"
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
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: checklist
    caminho: "checklists/SOC-28.md"
  preparo:
    - item: pasta_escritorio
      para: "ler o CCMEI e os documentos e guardar o checklist e o pacote em Clientes/<cliente>/<AAAA-MM>/SOC-28/"
    - item: cadastro_cliente
      para: "saber CNPJ, município, atividade e início do MEI"
    - item: dado
      para: "decisões: motivo, atividades futuras, endereço, tipo de empresa, regime e funcionários"
      modelo: "modelos/desenquadramento-decisoes.exemplo.md"
    - item: dado
      para: "dados dos sócios novos"
      modelo: "modelos/dados-socios.exemplo.csv"
      obrigatorio: false
    - item: dado
      para: "receita do ano, mês a mês, para saber se o caminho é o SOC-27"
      modelo: "modelos/faturamento-mes-a-mes.exemplo.csv"
    - item: dado
      para: "balanço de transformação ou relação de bens que dá base ao capital"
      como_obter: "a contadora prepara ou confere e salva na pasta do cliente"
    - item: dado
      para: "DAS pagos e declaração anual do MEI"
      como_obter: "a contadora tira o extrato no PGMEI e salva na pasta do cliente (sistema da Receita: a IA não entra)"
  entrega: "checklist das seis seções executado e minuta do contrato (pelo SOC-29 quando for de empresário individual para limitada) pronta, com dados de viabilidade e FCN para digitar e lista do que falta; saída do Simei, protocolo e taxas só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "protocolo e contrato registrado, novo cartão CNPJ e cadastros atualizados salvos na pasta do cliente"
  reverificar_em: "2027-01-31"
  casos_de_borda:
    - "MEI com funcionário"
    - "MEI com pendência"
    - "transformação com entrada de sócio"
    - "mudança de município"
    - "empresa que, por vedação, saiu também do Simples e precisaria optar de novo (a opção para 2027 fechou em 15/10/2026)"
  caso_teste: "evaluations/casos/SOC-28.md"
  passa_para: "Societário, Financeiro, Fiscal, Folha, Contábil/Controladoria e Gestão (cada um tem sua seção no checklist)"
  executora: ac-societario
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, fontes, meio, preparo, entrega, reverificar_em, caso_teste]
---

# SOC-28 · Checklist | Transformação de MEI

> **Como a IA ajuda neste POP:** confere a seção 0 do `checklists/SOC-28.md`, pede a minuta pelo SOC-29 e preenche as seis seções com o que a IA prepara e quem age. Sair do Simei, a declaração anual, a opção pelo Simples, o eSocial e a DCTFWeb ficam com a contadora (ou o titular): sistemas da Receita, sem robô. Se a receita do ano passou do limite, o caminho é o SOC-27.

> **Atualização de legislação (10/12/2026):** o desenquadramento do Simei não exclui do Simples Nacional: a empresa segue optante e passa ao PGDAS-D, salvo vedação (Perguntão MEI, pergunta 6.6, `societario:RFB-26`). Não se faz nova opção; se houver vedação e a empresa precisar optar de novo, a opção para 2027 já fechou em 15/10/2026 (Res. CGSN 194/2026, `comum:FED-57`) e a contadora decide. A "procuração" agora é a autorização de acesso do SOC-18 (IN RFB 2.320/2026, `comum:RFB-28`). O nome do MEI desenquadrado segue a IN DREI/MEMP 1/2025, art. 6º, § 2º (`societario:FED-60`), que revogou os arts. 18 a 26 da IN DREI 81/2020.

## Passo a passo (texto do POP da Day)

> **Objetivo:** organizar, departamento por departamento, tudo o que precisa ser feito na transformação de um MEI, com responsável e datas de recebimento e saída em cada etapa.

**Processo:** Onboarding de transformação de MEI
**Departamento:** Legalização (o checklist passa por Societário, Financeiro, Fiscal, Folha, Contábil/Controladoria e Gestão)
**Tipo:** Checklist · **Recorrência:** Por demanda
**Quando usar:** a cada transformação de MEI de um cliente
**Sistemas e portais:** WhatsApp, certificado digital (e-CPF e e-CNPJ), Simples Nacional, Notion, Domínio, prefeitura, Portal do Cliente/Onvio, Asaas, SIEG, IRIS, Receita Estadual, eSocial, DCTFWeb, Drive e Acessórias
**Fonte:** DOC - CHECKLIST DE TRANSFORMAÇÃO DE MEI.docx · Contabilidade Estruturada, Aula 16 (Legalização e mapeamento)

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
- [ ] Inserir no Notion / orientação tributária
- [ ] Cadastrar no Domínio
- [ ] Cadastro na prefeitura para emissão de notas fiscais de serviços
- [ ] Explicar e oferecer o certificado digital e-CNPJ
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
- [ ] Cadastrar no Notion – controle de vencimento de contratos
- [ ] Emitir boleto, quando necessário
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
- [ ] Cadastrar no SIEG, quando autorizado
- [ ] Cadastrar no IRIS
- [ ] Cadastro na Receita Estadual para emissão de notas fiscais de comércio (verificar o estado do cliente)
- [ ] A Soluconte irá emitir as notas fiscais?
  - [ ] Sim
  - [ ] Não
- [ ] Será enviada guia do MEI de terceiros?
  - [ ] Sim
  - [ ] Não
- [ ] Enviar e explicar a Planilha de Despesas para o cliente (serviços)
- [ ] Enviar a Planilha de Notas (se for o caso) para emissão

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

### 5. Demandas contábil/controladoria

- [ ] Cadastrar no Acessórias
- [ ] Revisar o cadastro no Domínio
- [ ] Inserir o capital social na contabilidade
- [ ] Enviar e explicar a Planilha de Despesas para o cliente (serviços)
- [ ] Analisar a tributação da empresa e passar a orientação para as meninas
- [ ] Colocar na planilha Cliente desde / para feedback
- [ ] Verificar se foi passado o pró-labore
- [ ] Verificar se foi passada a orientação sobre Simples e notas
- [ ] Verificar se foram feitos os cadastros do licenciamento

**Responsável pelo preenchimento:** ____________
**Data de recebimento:** ____/____/______
**Data de saída:** ____/____/______

---

### 6. Demandas da gestão

- [ ] Envio do resumo da reunião
- [ ] Revisão geral da tributação
- [ ] Colocar na previsão orçamentária e verificar o cadastro no Asaas

**Responsável pelo preenchimento:** ____________
**Data de recebimento:** ____/____/______
**Data de saída:** ____/____/______

---

### Observações do contrato

______________________________________________________

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · Aula 16 (Legalização e mapeamento)
