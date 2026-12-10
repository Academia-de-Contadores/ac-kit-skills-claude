---
codigo: FIS-40
titulo: "POP | Cadastro de procuração eletrônica no e-CAC"
departamento: Fiscal
skill_executora: ac-fiscal
nivel: E1
onda: 3
fonte_notion: 1ee5eecff008820c8a9801fa8c72d208
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "quando o cliente (outorgante) precisar dar ao escritório a autorização de acesso (antiga procuração eletrônica) no e-CAC, como na entrada de um cliente"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "ficha da autorização (outorgante, procurador, vigência, serviços, nível do gov.br do outorgante)"
      origem: contadora
      formato: "CSV no modelo modelos/FIS-40-pedido-autorizacao.exemplo.csv"
      obrigatorio: true
      muda_resultado: true
    - documento: "CNPJ ou CPF do cliente outorgante"
      origem: escritorio
      formato: "cadastro do cliente (cliente.json)"
      obrigatorio: true
      muda_resultado: true
    - documento: "gov.br prata ou ouro ou certificado digital do outorgante, usado por ele na hora (nunca enviar arquivo ou senha)"
      origem: cliente
      formato: "acesso do próprio cliente"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "o cliente tem gov.br prata ou ouro ou certificado digital válido?"
    - "quem será o procurador (CPF ou CNPJ)?"
    - "já existe autorização antiga a cancelar?"
    - "o cliente é pessoa física ou jurídica?"
  pare_se:
    - "o outorgante não tem gov.br prata ou ouro nem certificado (caminho da Solicitação de Procuração Digital, com documentos)"
    - "o procurador informado está errado"
    - "a pergunta com a opção Não do POP antigo aparecer e estiver em dúvida (A VALIDAR)"
    - "alguém pedir senha ou arquivo de certificado"
    - "a ficha não diz com exatidão quais serviços o cliente autoriza (IN RFB 2.320/2026, art. 7º, § 1º, I)"
    - "a autorização foi concedida e o escritório ainda não validou: o prazo é de 30 dias da concessão (art. 7º, § 2º); passou do prazo, a contadora avisa o cliente para conceder de novo"
    - "qualquer ação no portal: a contadora ou o cliente fazem; a IA não clica, não preenche e não valida"
  fontes:
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026: autorização de acesso com os serviços autorizados indicados com exatidão e prazo de no máximo 5 anos (art. 7º, § 1º, I e IV), validada pelo representante em até 30 dias (art. 7º, § 2º); art. 13 veda automação para outorgar, alterar ou revogar"
    - id: "comum:RFB-29"
      sustenta: "guia do usuário: Autorização de Acesso (gov.br prata ou ouro) e Solicitação de Procuração Digital (sem prata ou ouro)"
    - id: "softwares:ECAC-08"
      sustenta: "serviço gov.br Cadastrar Autorização de Acesso: quem pode, etapas e validade"
    - id: "softwares:ECAC-06"
      sustenta: "Termo de Uso da RFB, item 7.2.2: bots e scrapers vedados"
    - id: "fiscal:FIS-KB-061"
      sustenta: "IN RFB 2.320/2026 na base fiscal (procuração vira Autorização de Acesso)"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica: sem conta; a IA confere a ficha com o cadastro"
  meio:
    tipo: checklist
    caminho: "checklists/FIS-40.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar a ficha, a instrução ao cliente e o comprovante em Clientes/<cliente>/FIS-40/"
    - item: cadastro_cliente
      para: "conferir o CNPJ ou CPF do outorgante e se ele tem certificado ou gov.br"
    - item: login_govbr
      para: "o cliente entra no gov.br dele (prata ou ouro) para cadastrar a autorização; a IA não entra"
    - item: dado
      para: "ficha da autorização: procurador, vigência e serviços"
      modelo: "modelos/FIS-40-pedido-autorizacao.exemplo.csv"
  entrega: "ficha da autorização conferida (outorgante, procurador, vigência, serviços) e instrução ao cliente para cadastrar com o gov.br ou o certificado dele; o cadastro e a assinatura são do outorgante ou da contadora, depois do ok"
  ato_externo: true
  gate_humano: "a contadora confere a ficha e a instrução antes de mandar ao cliente, e confere o resumo da tela antes de quem estiver nela confirmar"
  evidencia:
    - "ficha e instrução no pacote"
    - "comprovante da autorização (consulta por outorgante) salvo pela contadora, com vigência e procurador"
    - "comprovante da validação pelo escritório (representante) dentro de 30 dias da concessão"
  reverificar_em: null
  casos_de_borda:
    - "cliente sem certificado e sem gov.br prata ou ouro"
    - "autorização anterior ativa"
    - "sócio que tem o certificado da empresa"
    - "vigência menor que 5 anos pedida pelo cliente"
    - "troca de procurador"
  caso_teste: "evaluations/casos/FIS-40.md"
  passa_para: "FIS-39 (cadastro no Domínio) e demais POPs de e-CAC (FIS-35, FIS-36, FIS-37)"
  executora: ac-fiscal
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, meio, preparo, entrega, ato_externo, evidencia, casos_de_borda, passa_para]
---

# FIS-40 · POP | Cadastro de procuração eletrônica no e-CAC

> **Atualização de legislação (10/12/2026)**
>
> - **IN RFB 2.320/2026 (DOU 09/04/2026):** a procuração eletrônica virou **Autorização de Acesso**, concedida pelo titular com gov.br prata ou ouro, ou **Solicitação de Procuração Digital** para quem não tem prata ou ouro. A autorização indica com exatidão os serviços autorizados, vale no máximo 5 anos e precisa ser **validada pelo escritório (representante) em até 30 dias** da concessão (art. 7º; `comum:RFB-28`). O art. 13 veda automação.
> - A tela "Procuração para e-CAC" dos passos 4 a 7 é a antiga; a tela nova está no checklist `checklists/FIS-40.md` e no guia do usuário (`comum:RFB-29`). O critério de conclusão foi ajustado.
>
> Base: `references/legislacao-vigente.md` desta skill.

> **Como a IA ajuda neste POP:** fora de qualquer automação (IN RFB 2.320/2026, art. 13): a IA só prepara a ficha da autorização de acesso, explica o checklist `checklists/FIS-40.md` e confere o comprovante. Quem cadastra a autorização é o outorgante ou a contadora, no e-CAC.

## Passo a passo (texto do POP da Day)

> **Objetivo:** cadastrar no e-CAC a procuração eletrônica do outorgante (cliente) para o procurador, com vigência de 5 anos e todos os serviços, assinada com o certificado do outorgante.

### Informações do processo

- **Processo:** cadastro de procuração eletrônica no e-CAC
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Entrada de cliente
- **Quando usar:** quando o cliente (outorgante) precisar dar procuração eletrônica no e-CAC a um procurador, como na entrada de um cliente
- **Sistemas e portais:** e-CAC (Receita Federal) e certificado digital do outorgante
- **Fonte:** PDF - POP CADASTRAR PROCURAÇÃO.pdf · Contabilidade Estruturada, Aula 13 (Fiscal parte 2); POP\_CADASTRAR\_PROCURAO.pdf · POP do Fiscal que já estava no Notion (Time → POPs → Fiscal)

---

### Passo a passo

1. Acessar o link: [https://cav.receita.fazenda.gov.br/ecac/](https://cav.receita.fazenda.gov.br/ecac/)
2. Entrar com o certificado digital.
   - No print da tela de entrada do e-CAC, o botão em destaque é **Entrar com** [**gov.br**](http://gov.br).
3. Alterar o perfil de acesso, colocando o CNPJ/CPF do outorgante.
   - O botão **Alterar perfil de acesso** fica no alto da tela, à direita, ao lado de "Acesse a sua caixa postal".
4. Clicar em **Senhas e Procurações** → **Cadastro, Consulta e Cancelamento – Procuração para e-CAC**.
   - O link fica no bloco **Procuração para o Portal e-CAC – Eletrônica**.
5. Clicar em **Cadastrar Procuração** (as outras opções são Consultar por Outorgante, Consultar por Procurador e Cancelar Procuração).
6. Preencher os dados do procurador (CPF/CNPJ), preencher a vigência (5 anos) e marcar a opção **Todos os serviços**.
   - Em **Dados do Procurador**, escolher **Pessoa Física** ou **Pessoa Jurídica** e preencher o CPF ou o CNPJ.
   - Em **Dados da Procuração**, a data inicial da **Vigência** aparece preenchida no print; preencher a data final (formato ddmmaaaa).
   - Em **Opções de Atendimento Permitidas para Delegação**, marcar a caixa de todos os serviços existentes.
7. Por fim, cadastrar a procuração, assinar com o certificado do outorgante e assinalar a opção **Não**. \[A VALIDAR: o documento não diz em que pergunta fica a opção "Não"; o print logo abaixo destaca a caixa "Não sou um robô"\]
   - O print mostra a caixa **Não sou um robô** (reCAPTCHA) e os botões **Voltar**, **Limpar** e **Cadastrar Procuração**, com o último em destaque.

> **Critério de conclusão:** a procuração foi cadastrada e assinada com o certificado do outorgante, e validada pelo escritório em até 30 dias (IN RFB 2.320/2026, art. 7º, § 2º; atualizado em 10/12/2026).

### Versão em PDF

(anexo no Notion)

> **Controle:** Revisar: confirmar a que se refere a opção "Não" do passo 7 · Aula 13 (Fiscal parte 2)
