---
codigo: FIS-39
titulo: "POP | Cadastro de nova empresa no Domínio"
departamento: Fiscal
skill_executora: ac-dominio-operador
nivel: D
onda: 4
fonte_notion: bd45eecff00883439ff201c207fffa04
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "na entrada de um cliente, antes da parametrização da empresa no sistema"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "cartão CNPJ atualizado"
      origem: cliente
      formato: "PDF; a IA lê e registra os campos em documentos.json (bloco cartao_cnpj)"
      obrigatorio: true
      muda_resultado: true
    - documento: "contrato social ou requerimento de empresário com todas as alterações"
      origem: cliente
      formato: "PDF; a IA lê e registra capital, objeto e sócios em documentos.json (bloco contrato)"
      obrigatorio: true
      muda_resultado: true
    - documento: "documentos dos sócios (RG, CPF, estado civil, endereço)"
      origem: cliente
      formato: "PDF ou foto legível"
      obrigatorio: true
      muda_resultado: false
    - documento: "inscrições estadual e municipal, quando houver"
      origem: escritorio
      formato: "cadastro do cliente (cliente.json)"
      obrigatorio: false
      muda_resultado: true
    - documento: "data de abertura e data de entrada do cliente no escritório"
      origem: contadora
      formato: "CSV no modelo modelos/FIS-39-pedido-cadastro.exemplo.csv (campo cliente_desde)"
      obrigatorio: true
      muda_resultado: true
    - documento: "regime tributário e módulos a usar"
      origem: contadora
      formato: "CSV no modelo modelos/FIS-39-pedido-cadastro.exemplo.csv (campo modulos); regime do cliente.json"
      obrigatorio: false
      muda_resultado: true
    - documento: "se houver e-CNPJ, a contadora carrega ela mesma no Domínio (não mandar o arquivo nem a senha na conversa)"
      origem: contadora
      formato: "só a resposta sim ou não no pedido (campo tem_e_cnpj)"
      obrigatorio: false
      muda_resultado: false
  entrevista:
    - "qual o regime tributário?"
    - "a empresa já tem e-CNPJ?"
    - "quem é o sócio administrador?"
    - "a empresa tem filiais?"
    - "quais módulos o cliente vai usar além de Folha, Escrita Fiscal, Contabilidade e Patrimônio?"
  pare_se:
    - "faltar contrato social, cartão CNPJ ou documento de sócio (avisar o gestor, como diz o POP)"
    - "capital social, quotas ou sócios divergem do contrato (ficha_cadastro_dominio.py aponta)"
    - "o CNAE do cartão CNPJ diverge do contrato ou do cadastro do escritório"
    - "o cadastro já existe no Domínio com outro código"
    - "a contadora não informou a data de entrada do cliente no escritório"
  fontes:
    - id: "softwares:DOM-67"
      sustenta: "Central de Soluções 7643: cadastro de empresa e parametrização na Escrita Fiscal"
      observacao: "LACUNA DE FONTE OFICIAL: não há leiaute de importação do cadastro de empresa na base; o cadastro é feito na tela, campo a campo"
    - id: "softwares:DOM-71"
      sustenta: "Central de Soluções 7652: cadastro de empresa, parametrização e plano de contas na Contabilidade"
    - id: "softwares:DOM-17"
      sustenta: "Central de Soluções 11565: acesso ao Domínio Web e plugin"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/ficha_cadastro_dominio.py"
    dados: []
    descricao: "ficha_cadastro_dominio.py cruza cadastro do escritório, cartão CNPJ e contrato (CNPJ, razão social, CNAE, sócios, capital igual à soma das quotas, participação, administrador, inscrições) e monta a ficha aba por aba"
  meio:
    tipo: arquivo_importacao
    caminho: "leiautes/FIS-39-cadastro-empresa.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar a ficha e os documentos em Clientes/<cliente>/FIS-39/"
    - item: dominio_aberto
      para: "a equipe ou a contadora lança a ficha em Controle > Empresas > Novo e confere se o cadastro já existe"
    - item: cadastro_cliente
      para: "pegar CNPJ, CNAEs, sócios, inscrições e perfil do cliente.json"
    - item: dado
      para: "data de entrada do cliente, módulos, e-CNPJ e empresa transmissora"
      modelo: "modelos/FIS-39-pedido-cadastro.exemplo.csv"
    - item: dado
      para: "cartão CNPJ e contrato social lidos em documentos.json"
      como_obter: "pedir ao cliente na entrada (ac-entrada-clientes) o cartão CNPJ e o contrato com todas as alterações; a IA lê e registra os campos"
  entrega: "ficha de cadastro preenchida aba por aba (Empresa, Atividades, Responsável Legal, Quadro Societário, Observações, Certificado, Empresa Transmissora) e lista dos módulos a marcar, mais a lista do que falta pedir ao cliente; o cadastro no Domínio é lançado pela equipe depois do ok da contadora"
  ato_externo: false
  gate_humano: "a contadora confere a ficha e as pendências antes de a equipe lançar o cadastro no Domínio"
  evidencia:
    - "empresa cadastrada no Domínio com código, módulos confirmados e print ou relatório do cadastro salvo na pasta do cliente; ficha.json no pacote"
  reverificar_em: null
  casos_de_borda:
    - "empresa sem e-CNPJ"
    - "vários sócios com cônjuge e regime de bens"
    - "sócio pessoa jurídica ou estrangeiro"
    - "empresa transmissora terceirizada"
    - "migração de outro escritório com cadastro parcial"
    - filial
  caso_teste: "evaluations/casos/FIS-39.md"
  passa_para: "parametrização da empresa no Domínio, FIS-41 (Portal do Cliente) e FIS-40 (procuração no e-CAC)"
  executora: ac-dominio-operador
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, ato_externo, evidencia, casos_de_borda, passa_para]
---

# FIS-39 · POP | Cadastro de nova empresa no Domínio

> **Como a IA ajuda neste POP:** a IA lê o cartão CNPJ e o contrato social, cruza com o cadastro do escritório pelo `ficha_cadastro_dominio.py` (CNPJ, CNAE, sócios, capital e quotas, administrador, inscrições) e monta a ficha aba por aba para a equipe lançar no Domínio. Certificado e senha ficam com a contadora.

## Passo a passo (texto do POP da Day)

> **Objetivo:** cadastrar a nova empresa no sistema Domínio, aba por aba, e deixá-la pronta para a parametrização.

### Informações do processo

- **Processo:** Cadastro de nova empresa (cliente) no sistema Domínio
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Entrada de cliente
- **Quando usar:** na entrada de um cliente, antes da parametrização da empresa no sistema
- **Sistemas e portais:** Domínio (módulos e aba Onvio, Portal do Cliente) e certificado digital da empresa (e-CNPJ)
- **Fonte:** DOC - PASSO A PASSO PARA CADASTRO DE NOVA EMPRESA NO SISTEMA DOMÍNIO.docx · Contabilidade Estruturada, Aula 12 (Fiscal parte 1); DOC - POP CADASTRO DE EMPRESA NA DOMÍNIO.docx · Contabilidade Estruturada, Aula 16 (Legalização e mapeamento)

### Orientações de uso

1. Antes de iniciar os cadastros no sistema, certifique-se de que todos os documentos da empresa estão na pasta, para um cadastro efetivo e completo. Caso esteja faltando algo, comunique o seu gestor.
2. Esta página junta as duas versões do passo a passo (Aulas 12 e 16). Onde elas diferem, as duas orientações aparecem indicadas.

---

### 1. Abrir o cadastro

1. Acessar o sistema Domínio com seu login e senha.
2. Clicar no menu **Controle** → **Empresas**.
3. Vai abrir a janela da empresa que está logada: clicar em **Novo**, na parte inferior da tela.
4. Observar que a tela tem várias abas e começar preenchendo a aba **Empresa**.

---

### 2. Aba Empresa

1. Preencher o nº do CNPJ. O sistema vai dar a opção de importar os dados da Receita Federal: clicar em **Sim** e preencher o resto das informações referentes à empresa.
2. Inserir um **Apelido**, que ficará salvo no Domínio.
3. No campo de início das atividades, informar a data da abertura da empresa; informar também a data em que o cliente entrou (o print mostra os campos **Início Atividades** e **Cliente desde**).
4. Em **Situação**, selecionar **Ativo**.
5. Para localizar o código do município, apertar **F2**.
   - A aba reúne identificação (CNPJ, apelido, nome, razão social, nome fantasia), endereço, contatos, inscrições (estadual, ST, municipal, Suframa e Junta Comercial), natureza jurídica, contador, início das atividades, cliente desde e situação.

---

### 3. Aba Atividades

1. Depois de preenchida a primeira aba, passar para a segunda, **Atividades**.
2. Preencher os CNAEs da empresa conforme constam no **cartão CNPJ**. Caso o sistema puxe os dados da Receita, só confirmar se as atividades estão batendo com as do cartão CNPJ.
3. Preencher o objeto social conforme consta no contrato social.
   - A aba tem os campos CNAE, CNAE 2.3, CAE, Ramo Atividade e Objeto Social, e a lista de atividades secundárias (**Incluir** / **Excluir**).

---

### 4. Aba Responsável Legal

1. Preencher todos os dados do representante legal da empresa, o sócio administrador. Todas as informações constam no contrato social.

---

### 5. Aba Quadro Societário

1. Clicar em **Incluir**. O quadro societário deve ser preenchido mesmo que exista somente um sócio administrador.
2. Preencher todas as informações de cada sócio integrante do contrato social.
3. Para incluir o sócio, selecionar o campo **Código/CPF/CNPJ** e apertar **F7**: o sistema abre a tela de cadastro do sócio. Preencher todas as informações que tiver em mãos (contrato social, documento dos sócios), deixando o cadastro o mais completo possível.
   - A tela do sócio tem as abas Geral, Cônjuge, Comercial/Social, Dependentes, Participações Societárias, Referências, Seguros e Bens.
4. Conferir: as informações de cada sócio, o capital social, a quantidade de quotas etc. devem estar exatamente iguais ao contrato social.

---

### 6. Aba Observações

- **Aula 12:** na aba Observações, você pode preencher informações que sejam relevantes, como acessos de sistema de notas e logins e senhas diversos dos demais departamentos.
- **Aula 16:** não precisa preencher a aba Observações.

---

### 7. Aba Certificado Digital

1. Caso a empresa tenha e-CNPJ, já é possível inseri-lo aqui: clicar nos 3 pontinhos (**...**) e localizar o arquivo do certificado no seu computador.
2. Depois de carregar o arquivo, colocar a senha do certificado e gravar.
3. Caso a empresa não tenha certificado, não incluir nenhum.

---

### 8. Aba Empresa Transmissora

- **Aula 12:** caso você vá entregar as declarações como outro representante da empresa (um terceirizado, por exemplo), aqui têm de estar os dados dele. Se as declarações forem entregues por você mesmo, contador, pule essa etapa e clique em **Gravar**.
- **Aula 16:** não precisa preencher a aba Empresa Transmissora.

---

### 9. Gravar e selecionar os módulos

1. Clicar em **Gravar**. Vai aparecer a tela **Empresas - Módulos**.
2. Selecionar os módulos que vai utilizar para esse cliente. Regra geral, o escritório sempre utiliza **Folha**, **Escrita Fiscal**, **Contabilidade** e **Patrimônio**.
   - A tela também lista Honorários, Atendimento, Atualizar, Lalur, Registro e Ponto Eletrônico, com os botões Todos, Nenhum e Inverter.
3. Na aba **Onvio**, selecionar somente o **Portal do Cliente**.
4. Depois de selecionar os módulos, clicar em **OK**.
5. Pronto: a empresa já está cadastrada. Agora segue-se para a parametrização.

---

### Pontos de atenção

- Depois de realizar o cadastro da empresa, é preciso acessar os parâmetros, para que o sistema seja configurado de acordo com as informações da empresa.
- Capital social, quotas e dados dos sócios devem ficar exatamente iguais ao contrato social.

> **Critério de conclusão:** a empresa está cadastrada no Domínio, com os módulos selecionados e confirmados em OK, pronta para a parametrização.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · dados reais tarjados no PDF · Aula 12 (Fiscal parte 1); outra versão na Aula 16 (Legalização e mapeamento)
