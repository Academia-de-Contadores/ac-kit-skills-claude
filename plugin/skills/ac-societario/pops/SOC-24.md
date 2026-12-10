---
codigo: SOC-24
titulo: "Fluxo | Entrada de cliente por transferência de contabilidade"
departamento: Societário
skill_executora: ac-entrada-clientes
nivel: E2
onda: 1
fonte_notion: 9745eecf-f008-83f4-beaf-015afb6462c5
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "Na entrada de um cliente que vem transferido de outra contabilidade"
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
      muda_resultado: false
    - documento: "cartão CNPJ"
      origem: escritorio
      formato: pdf
      obrigatorio: true
      muda_resultado: false
    - documento: "autorização de acesso no e-CAC (ver SOC-18) e relatório de pendências do e-CAC"
      origem: contadora
      formato: "pdf (a autorização de acesso é concedida pelo cliente no Portal de Serviços da Receita e validada pela contadora, IN RFB 2.320/2026)"
      obrigatorio: true
      muda_resultado: true
    - documento: "documentos da contabilidade anterior (lista do SOC-30)"
      origem: cliente
      formato: "pdf e arquivos"
      obrigatorio: true
      muda_resultado: false
    - documento: "termo SOC-32 assinado com a data de início"
      origem: escritorio
      formato: pdf
      obrigatorio: true
      muda_resultado: true
    - documento: "certificados digitais e acessos, sem enviar senha por mensagem"
      origem: cliente
      formato: texto
      obrigatorio: true
      muda_resultado: false
    - documento: "alvarás, taxas e licenças"
      origem: cliente
      formato: pdf
      obrigatorio: false
      muda_resultado: false
    - documento: "parcelamentos ativos"
      origem: contadora
      formato: "relatório de pendências"
      obrigatorio: true
      muda_resultado: true
    - documento: "contrato de prestação de serviços"
      origem: escritorio
      formato: pdf
      obrigatorio: true
      muda_resultado: false
    - documento: "ata ou deliberação que aprovou a distribuição dos lucros apurados até 2025 (data da aprovação), cronograma de pagamento e saldo desses lucros ainda a pagar"
      origem: cliente
      formato: "pdf (ata) e planilha ou razão da conta de lucros"
      obrigatorio: false
      muda_resultado: true
    - documento: "pró-labore, funcionários e quem emite as notas"
      origem: contadora
      formato: "modelos/entrada-cliente-decisoes.exemplo.md"
      obrigatorio: true
      muda_resultado: true
  entrevista:
    - "qual é a data em que assumimos?"
    - "o contador anterior vai colaborar?"
    - "há parcelamentos ou pendências no e-CAC?"
    - "há lucros até 2025 com distribuição aprovada até 31/12/2025 e ainda a pagar? E o que o cliente optou para 2027 (Simples e IBS e CBS no regime regular)?"
    - "tem funcionários e pró-labore?"
    - "quem emite as notas?"
  pare_se:
    - "contador anterior não entrega a documentação"
    - "pendências graves ou parcelamento no e-CAC (avisar a contadora)"
    - "contrato social diferente da operação real"
    - "certificado vencido"
    - "empresa sem escrituração"
    - "lucros até 2025 a pagar sem a ata de aprovação até 31/12/2025 (ou até 31/01/2026, se a contadora decidir se apoiar na liminar do STF): a contadora decide se há retenção de 10% (Lei 15.270/2025)"
  fontes:
    - id: "contabil:ctb-024"
      sustenta: "Res. CFC 1.590/2020: contrato escrito (arts. 1º e 2º); a contabilidade anterior comunica os fatos ao novo responsável (art. 8º), devolve livros e documentos na forma do distrato (art. 9º) e cumpre as obrigações acessórias das competências do contrato dela (art. 10)"
      vigencia: "vigente desde 01/07/2020; art. 11 revogado pela Res. CFC 1.703/2023"
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026: acesso do escritório pela autorização de acesso do titular; art. 13 veda automação nos serviços digitais da Receita, por isso o relatório de pendências é tirado pela contadora"
      vigencia: "06/04/2026, DOU 09/04/2026"
    - id: "comum:dp-013"
      sustenta: "Lei 15.270/2025: retenção de 10% sobre lucros acima de R$ 50 mil por mês por sócio pessoa física (Lei 9.250, art. 6º-A); ficam fora os lucros apurados até 2025 com distribuição aprovada até 31/12/2025 e pagos nos termos do ato (art. 6º-A, § 3º), e eles saem da tributação mínima se pagos de 2026 a 2028 (art. 16-A, § 1º, XII)"
      vigencia: "vigente desde 01/01/2026"
    - id: "comum:FED-58"
      sustenta: "STF, ADIs 7.912 e 7.914: liminar que estendeu a 31/01/2026 o prazo de aprovação dos lucros de 2025; referendo do Plenário não confirmado"
      vigencia: "decisão de 26/12/2025"
    - id: "comum:FED-57"
      sustenta: "Res. CGSN 194/2026: opção pelo Simples para 2027 até 15/10/2026 e pelo regime regular de IBS e CBS até 30/10/2026; na transferência, a contadora confere o que o cliente já escolheu"
      vigencia: "DOU 28/09/2026"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: modelo
    caminho: "modelos/SOC-24-painel-entrada-transferencia.md"
  preparo:
    - item: pasta_escritorio
      para: "ler os documentos recebidos e guardar o painel e o pacote em Clientes/<cliente>/<AAAA-MM>/SOC-24/"
    - item: cadastro_cliente
      para: "saber razão social, CNPJ, regime, município, sócios e contato do cliente"
    - item: dado
      para: "decisões da contadora: regime, data em que o escritório assume, pró-labore, funcionários, quem emite as notas e responsáveis"
      modelo: "modelos/entrada-cliente-decisoes.exemplo.md"
    - item: dado
      para: "relatório de pendências e parcelamentos do cliente na Receita Federal"
      como_obter: "a contadora tira o relatório no e-CAC com a autorização de acesso do SOC-18 e salva na pasta do cliente (a IA não entra no e-CAC)"
    - item: dado
      para: "termo de transferência assinado com a data de início"
      como_obter: "pacote do SOC-32 na pasta do cliente"
    - item: dado
      para: "documentos da contabilidade anterior"
      como_obter: "pedido feito pela lista do SOC-30; a contabilidade anterior ou o cliente manda e a contadora salva na pasta"
  entrega: "fluxo executado nas seis seções com status de cada item, resumo do relatório de pendências do e-CAC em mensagem pronta ao cliente, termo SOC-32 e contrato de prestação de serviços preenchidos e lista do que falta; cadastros nos portais e envios só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "fluxo salvo no Notion, relatório de pendências e documentos recebidos na pasta do cliente"
  reverificar_em: "2027-05-31"
  casos_de_borda:
    - "contador anterior não responde"
    - "empresa sem escrituração"
    - "declarações em atraso"
    - "MEI com guias de terceiros"
    - "transferência no meio do mês"
  caso_teste: "evaluations/casos/SOC-24.md"
  passa_para: "Gestão (seção 6 do fluxo, inclui entrega da documentação para a Day)"
  executora: ac-entrada-clientes
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, fontes, meio, preparo, entrega, reverificar_em, caso_teste]
---

# SOC-24 · Fluxo | Entrada de cliente por transferência de contabilidade

> **Como a IA ajuda neste POP:** preenche o painel das seis áreas com o modelo `modelos/SOC-24-painel-entrada-transferencia.md`, separa o que é da contabilidade anterior e o que é do escritório pela data do termo SOC-32, resume para o cliente o relatório de pendências que a contadora tirou no e-CAC e prepara as mensagens. A IA não entra no e-CAC e não recebe senha. Cadastros, envios e cobrança só com o ok da contadora.

> **Atualização de legislação (10/12/2026):** a "procuração" do passo 4 agora é a autorização de acesso da IN RFB 2.320/2026, pelo SOC-18 (`comum:RFB-28`). Pedir também a ata de aprovação dos lucros até 2025 e o saldo a pagar (Lei 15.270/2025, `comum:dp-013`) e conferir as opções de 2027 já feitas pelo cliente (`comum:FED-57`).

## Passo a passo (texto do POP da Day)

> **Objetivo:** mostrar, departamento por departamento, as etapas de entrada de um cliente que vem transferido de outra contabilidade, com as decisões que mudam o caminho.

**Processo:** Fluxograma de entrada do cliente por transferência de contabilidade
**Departamento:** Legalização (o fluxo tem uma coluna para cada área: Societário, Financeiro, Fiscal, Departamento Pessoal, Contábil e Gestão)
**Tipo:** Fluxograma · **Recorrência:** Entrada de cliente
**Quando usar:** na entrada de um cliente que vem transferido de outra contabilidade
**Sistemas e portais:** WhatsApp, e-CAC, certificados digitais (e-CPF/e-CNPJ), Notion, Asaas, Domínio, Portal do Cliente, SIEG HUB, SIEG IRIS, busca NF-e, prefeitura (emissor de notas), planilha de acessos, eSocial, DCTFWeb e servidor voecloud
**Fonte:** PDF - FLUXOGRAMA ENTRADA DO CLIENTE DE TRANSFERÊNCIA DE CONTABILIDADE.pdf · Contabilidade Estruturada, Aula 16 (Legalização e mapeamento)

---

### 1. Societário

1. Abrir grupo no WhatsApp com os sócios e dar as boas-vindas
2. Confeccionar o contrato de prestação de serviços contábeis
3. Solicitar documentos para a antiga contabilidade
4. Pedir ao cliente a autorização de acesso para a Soluconte e para a Dayane Borges (SOC-18) e validar
5. Tirar o relatório de pendências do e-CAC e passar ao cliente
6. Verificar taxas/certificados do Corpo de Bombeiros, taxas de licenciamento e alvará
7. Verificar certificados digitais e senhas (e-CPF/e-CNPJ)
8. Cadastrar o cliente no Notion
9. Cadastrar no controle de certificados digitais
10. Cadastrar no controle de licenciamento/alvará
11. Verificar se tem parcelamentos

---

### 2. Financeiro

1. Cadastrar o cliente para cobrança no Asaas
2. Colocar na previsão orçamentária do escritório
3. Conferir o contrato de prestação de serviços
4. Emitir boletos, quando necessário

---

### 3. Fiscal

1. Cadastrar a empresa no sistema Domínio
2. Cadastrar e liberar o Portal do Cliente
3. Cadastrar o certificado digital no SIEG HUB, no SIEG IRIS e na busca NF-e
4. Verificar o acesso na prefeitura e qual é o emissor de notas
5. Inserir na planilha de acessos
6. Verificar se tem parcelamentos e pendências
7. Depois dessa verificação, o fluxo se divide em duas perguntas:
   - **Será enviada guia de MEI de terceiros?** Sim ou Não
   - **As notas serão emitidas pela Soluconte?**
     - Sim → disponibilizar a planilha de notas para emissão
     - Não

---

### 4. Departamento Pessoal

1. Parametrizar no sistema Domínio
2. Verificar se tem pró-labore e funcionários
3. Inserir o cliente no Notion e na listagem correspondente (zerados, pró-labore fixo, fator R ou folha com funcionários)
4. Enviar eSocial/DCTFWeb, caso necessário
5. Caso tenha funcionários, inserir as particularidades no Notion
6. Disponibilizar a documentação física para o arquivo e no servidor (voecloud)
7. Verificar se a Soluconte irá fazer os contratos de serviços de terceiros:
   - Sim
   - Não → verificar a possibilidade de oferecer modelo de contrato em Word

---

### 5. Contábil

1. Inserir o lançamento de capital social no sistema Domínio
2. Explicar a planilha de despesas para o cliente e disponibilizar

---

### 6. Gestão

1. Analisar a tributação e orientar a equipe
2. Verificar se foi passado sobre parcelamentos e pendências
3. Verificar se foi passada a orientação sobre pró-labore
4. Verificar se foi passada a orientação sobre Simples Nacional e notas
5. Verificar se no Portal do Cliente consta o licenciamento
6. Entregar a documentação para a Day

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · Aula 16 (Legalização e mapeamento)
