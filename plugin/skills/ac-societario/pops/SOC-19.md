---
codigo: SOC-19
titulo: "POP | Cadastro do cliente no Acessórias"
departamento: Societário
skill_executora: ac-entrada-clientes
nivel: E3
onda: 2
fonte_notion: 1195eecf-f008-8355-95a3-010ed0d74964
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "Na entrada do cliente, ao configurar a empresa no Acessórias e liberar o aplicativo para o cliente"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "arquivos da empresa para anexar: contrato social, alvará, cartão CNPJ e inscrição estadual"
      origem: cliente
      formato: "pdf na pasta do cliente"
      obrigatorio: true
      muda_resultado: false
    - documento: "e-mail de cadastro do cliente"
      origem: cliente
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: "datas de vencimento recorrentes: certificado digital, bombeiros, vigilância sanitária, alvará"
      origem: cliente
      formato: "documento de cada vencimento (certificado, licença, alvará)"
      obrigatorio: true
      muda_resultado: true
    - documento: "nome do gestor do processo e a tag do cliente"
      origem: contadora
      formato: texto
      obrigatorio: true
      muda_resultado: false
    - documento: "se o cliente usa Área VIP, Android ou Apple"
      origem: cliente
      formato: texto
      obrigatorio: false
      muda_resultado: false
    - documento: "contadora logada no Acessórias"
      origem: contadora
      formato: "acesso ao sistema"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "quais vencimentos se repetem todo ano e em que dia e mês?"
    - "quantos dias antes lembrar?"
    - "quem é o gestor do processo de rotina contábil?"
    - "o cliente vai usar computador ou celular?"
  pare_se:
    - "falta o e-mail do cliente"
    - "data de vencimento duvidosa ou sem documento"
    - "documento da empresa vencido ou ilegível"
    - "tela do Acessórias diferente do roteiro (telas não descritas no POP: conferir na primeira execução)"
    - "pedido para informar, escrever ou guardar senha do cliente ou da contadora"
    - "login ou dois fatores no Acessórias"
  fontes:
    - id: "softwares:ACE-11"
      sustenta: "o Acessórias tem aplicativo com a marca do escritório e Área VIP para o cliente"
      observacao: "página comercial proprietária: só link e resumo"
    - id: "softwares:ACE-05"
      sustenta: "o Acessórias tem gestão de processos com avisos ao cliente"
      observacao: "página comercial proprietária: só link e resumo"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: receita_portal
    caminho: "portais/acessorias-cadastro-cliente.md"
  preparo:
    - item: navegador
      para: "cadastrar o cliente no Acessórias pelo navegador da contadora"
    - item: login_portal
      para: "entrar no Acessórias com o usuário e a senha da contadora e deixar a tela de empresas aberta"
    - item: pasta_escritorio
      para: "pegar os arquivos da empresa para anexar e guardar o pacote em Clientes/<cliente>/<AAAA-MM>/SOC-19/"
    - item: cadastro_cliente
      para: "saber CNPJ, razão social, regime e contato do cliente"
    - item: dado
      para: "e-mail de cadastro, gestor do processo, tag e vencimentos recorrentes do cliente"
      modelo: "modelos/acessorias-cadastro.exemplo.md"
    - item: dado
      para: "contrato social, alvará, cartão CNPJ e inscrição estadual para anexar"
      como_obter: "pasta do cliente no escritório; o cartão CNPJ sai da consulta pública da Receita Federal"
  entrega: "ficha de configuração pronta para cadastrar (documentos a anexar, tarefas agendadas com nome, departamento, dia, mês e lembrar em, processo recorrente com dia de início, gestor e tag) e mensagem de boas-vindas com o link da Área VIP do escritório, sem senha; o cadastro no sistema e o envio só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "ficha de configuração aprovada, lista filtrada das tarefas agendadas e print do processo recorrente, no pacote"
    - "confirmação de que o cliente acessou a Área VIP ou o aplicativo"
  reverificar_em: "2027-05-31"
  casos_de_borda:
    - "cliente com várias empresas"
    - "documento vencido no cadastro"
    - "cliente sem e-mail"
    - "cliente que só usa celular Apple"
    - "troca de e-mail do cliente depois do cadastro"
  caso_teste: "evaluations/casos/SOC-19.md"
  passa_para: "SOC-20 (apresentação de onboarding) e SOC-23 ou SOC-24 (fluxo de entrada)"
  executora: ac-entrada-clientes
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, meio, preparo, entrega, ato_externo, evidencia, reverificar_em, casos_de_borda, caso_teste, passa_para]
---

# SOC-19 · POP | Cadastro do cliente no Acessórias

> **Como a IA ajuda neste POP:** monta a ficha de configuração (documentos, tarefas agendadas, processo recorrente) e, depois do ok da contadora, cadastra no Acessórias pelo navegador dela, com o login dela, pela receita `portais/acessorias-cadastro-cliente.md` desta skill. Prepara a mensagem de boas-vindas sem senha: a senha inicial da Área VIP é passada pela contadora, por outro canal.

## Passo a passo (texto do POP da Day)

> **Objetivo:** configurar o cliente no Acessórias: incluir os documentos da empresa, as tarefas agendadas e os processos recorrentes, e liberar para o cliente o aplicativo e a Área VIP.

**Processo:** Cadastro e configuração do cliente no Acessórias
**Departamento:** Legalização
**Tipo:** POP (passo a passo) · **Recorrência:** Entrada de cliente
**Quando usar:** na entrada do cliente, ao configurar a empresa no Acessórias e liberar o aplicativo para o cliente
**Sistemas e portais:** Acessórias (sistema do escritório, Área VIP e aplicativo do cliente)
**Fonte:** PDF - POP ACESSÓRIAS.pdf · Contabilidade Estruturada, Aula 10 (Societário); cópia na Aula 16 (Legalização e mapeamento); POP_ACESSRIAS_-.pdf · POP do Societário que já estava no Notion (Time → Exemplo | Societário → Processos | POP)

---

### 1. Inclusão de documentos da empresa

Para incluir um documento de contrato social, alvará, cartão CNPJ ou inscrição estadual:

1. Ir no cadastro da empresa e clicar no ícone **Clips**.
2. Nessa opção, fazer a inclusão de arquivos: escolher o arquivo → **Anexar** → **Salvar**.

---

### 2. Inclusão de tarefas agendadas

1. No Acessórias, clicar em **Empresa** → procurar a empresa → **Filtrar**.
2. Entrar na empresa selecionada e clicar no ícone em amarelo para incluir uma tarefa agendada.
3. Na aba **Tarefas agendadas**, preencher:
   - **Nome da tarefa**: por exemplo, Renovação de certificado digital, Renovação de Bombeiros ou Renovação de Vigilância de Saúde.
   - **Tempo** = 0 (significa que todo ano se repete).
   - **Departamento**: escolher o departamento a que se refere (no exemplo, Certificado Digital).
   - **Dia**: o dia do vencimento do certificado.
   - **Mês**: o mês em que vence o certificado.
   - **Ano** = 0, todos (significa que vence todo ano, nesse mesmo dia).
   - **Lembrar em**: a quantidade de dias antes (por exemplo, 20 dias antes).
4. Para conferir as pendências das tarefas agendadas, ir na aba **Tarefas agendadas**, selecionar o filtro **Somente tarefas agendadas** e clicar em **Filtrar**, em verde.
   - Ali é possível filtrar por mês, para verificar as datas e os vencimentos (por mês ou competência).

---

### 3. Inclusão de gestão de processos (recorrente)

Serve para enviar um e-mail de forma recorrente da rotina contábil.

1. No Acessórias, ir na aba **Gestão de processos** e clicar no botão com o símbolo **(+)**, em amarelo (no print, no canto inferior direito da tela).
2. Em seguida, clicar no botão com o símbolo de setas em círculo, em amarelo.
3. Configurar o processo recorrente em empresa(s):
   - **Processo a ser configurado**: Rotina Contábil.
   - **Qual dia inicia**: todo dia 15.
   - **Gestor do processo**: o(a) colaborador(a) responsável.
   - **Criar no mês atual**: Sim.
   - **Configurar para**: escolher para quem vai enviar; pode ser criado por TAGs.

---

### 4. Utilização do aplicativo Acessórias

1. Ir na aba **Sistema** → **Aplicativo e Área VIP** → **Área VIP e App**.
2. Para o cliente usar o aplicativo Acessórias, existem 3 formas:
   - **Área VIP**: pelo link, no computador.
   - **App Android**: instalado no celular.
   - **App Apple**: tem a taxa anual de 99,00 dólares (ver para ativar).
3. Incluir os links personalizados: pode ser incluído o Instagram ou o Facebook da empresa, que vão aparecer na tela do cliente quando ele abrir o aplicativo.
4. Testar a primeira opção (Área VIP, pelo link, no computador): copiar o link da Área VIP do escritório (no documento, vip.acessorias.com/soluconte).
   - O cliente usa o e-mail do cadastro (dentro da empresa, no Acessórias).
   - A senha padrão é ••••••.
   - Ao clicar em **Acessar!**, o sistema pede para o cliente redefinir a senha.

---

### 5. Como o aplicativo aparece para o cliente

Esta é a visão que o cliente tem do aplicativo:

1. Aba **Home**: é o início.
2. Aba **Calendário**:
   - Os dias marcados em rosa são as datas de envio de arquivos pela contabilidade.
   - Os marcados em azul são as guias de vencimento do PGDAS/DARF.
   - No print, a legenda do calendário diz: rosa = **Dias com docs novos**; azul = **Dias com docs já lidos**.
   - Ao clicar num dia (no exemplo, o dia 13), aparecem o recibo e as declarações do Simples, e outros documentos, se houver.
   - Ao clicar no dia 20 (no exemplo), aparece a guia DARF/PGDAS do mês.
   - O cliente pode marcar a guia do PGDAS como **paga**, clicando no sinal de cifrão (\$) em verde.
3. Aba **Solicitações**:
   - O cliente pode abrir uma solicitação clicando no botão **(+)**.
   - A solicitação vai apenas para o aplicativo Acessórias; não vai por e-mail.
   - Na solicitação, é preciso preencher assunto, departamento a que se refere e descrição, e dá para incluir anexo. Depois, **Salvar / Enviar**.
   - Para a contabilidade, a solicitação aparece no painel de entrada do Acessórias: clicar na aba **Solicitações**.
   - Abrindo a solicitação, dá para mencionar outra pessoa ou colocar um comentário interno. Há também a avaliação que o cliente faz.
4. Aba **GED**: ficam os documentos incluídos pela contabilidade.
   - **Docs Empresa**: documentos da empresa, como alvará, certificado do Bombeiro e alvará de saúde.
   - **Docs Entregas**: guias entregues mensalmente, como PGDAS/Simples Nacional e DCTFWeb, separadas por setor.

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · dados reais tarjados no PDF · Aula 10 (Societário); cópia na Aula 16
