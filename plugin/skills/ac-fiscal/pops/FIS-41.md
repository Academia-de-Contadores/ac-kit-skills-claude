---
codigo: FIS-41
titulo: "POP | Cadastro do cliente no Portal do Cliente Onvio"
departamento: Fiscal
skill_executora: ac-dominio-operador
nivel: E3
onda: 4
fonte_notion: d1d5eecff0088255b5c9811055d6e440
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "na entrada de um cliente, para liberar o acesso dele ao Portal do Cliente"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "nome completo, CPF, telefone e e-mail que o responsável acessa com frequência"
      origem: cliente
      formato: "CSV no modelo modelos/FIS-41-usuario-portal.exemplo.csv"
      obrigatorio: true
      muda_resultado: true
    - documento: "CNPJ e razão social da empresa a liberar"
      origem: escritorio
      formato: "cadastro do cliente (cliente.json)"
      obrigatorio: true
      muda_resultado: true
    - documento: "departamentos a liberar (conferir com a Day quais, o POP marca A VALIDAR)"
      origem: contadora
      formato: "lista no CSV do modelo (campo departamentos)"
      obrigatorio: true
      muda_resultado: true
    - documento: "contadora logada no Onvio"
      origem: contadora
      formato: "sessão dela no navegador; a IA não entra nem digita senha"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "quem é o responsável que vai acessar?"
    - "o e-mail dele é o que ele mais usa?"
    - "a empresa já está cadastrada no Domínio com o Portal do Cliente marcado?"
    - "o cliente já tem outro usuário no portal?"
  pare_se:
    - "a empresa não está cadastrada no Domínio com o Portal do Cliente (ver FIS-39)"
    - "o e-mail ou o CPF estão em dúvida"
    - "os departamentos a liberar não estão definidos (o POP marca A VALIDAR)"
    - "o cliente já tem usuário com outro e-mail"
    - "a tela do Onvio pede login, código de verificação ou está diferente da receita"
  fontes:
    - id: "softwares:ONV-20"
      sustenta: "Central de Soluções 6602: como cadastrar usuário de cliente no Portal do Cliente"
      observacao: "título visto no índice; página não aberta no levantamento: a tela da receita vem do POP da Day"
    - id: "softwares:ONV-17"
      sustenta: "Central de Soluções 6326: como habilitar a empresa no Portal do Cliente"
    - id: "softwares:ONV-38"
      sustenta: "Central de Soluções 10961: usuário com e-mail já utilizado"
    - id: "softwares:ONV-35"
      sustenta: "Central de Soluções 10376: autenticação de dois fatores no Onvio (o código é da contadora ou do cliente)"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica: não há conta; a IA confere os campos da ficha do usuário com o cadastro do cliente"
  meio:
    tipo: receita_portal
    caminho: "portais/fis-41-onvio-usuario-cliente.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar a ficha do usuário e o print do cadastro em Clientes/<cliente>/FIS-41/"
    - item: onvio
      para: "a contadora entra no Onvio com o login do escritório e abre Portal do Cliente > Usuários; a IA não entra"
    - item: cadastro_cliente
      para: "pegar CNPJ e razão social e confirmar que a empresa tem o Portal do Cliente marcado no Domínio"
    - item: dado
      para: "nome, CPF, telefone, e-mail e departamentos do responsável"
      modelo: "modelos/FIS-41-usuario-portal.exemplo.csv"
  entrega: "ficha do usuário preenchida pelas 5 abas (Geral, Departamentos, Clientes, Permissões, Notificações) com as opções usadas pelo escritório e a mensagem de aviso ao cliente para criar a senha; o cadastro no Onvio e o convite só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora confere a ficha e clica para concluir o cadastro e mandar o convite; a mensagem ao cliente pede novo ok"
  evidencia:
    - "usuário cadastrado e convite enviado, com print ou registro na ficha do cliente e data do aviso"
  reverificar_em: null
  casos_de_borda:
    - "cliente com mais de uma empresa"
    - "e-mail compartilhado entre pessoas"
    - "troca de responsável"
    - "cliente que perdeu o convite"
    - "usuário que precisa de acesso a departamento extra"
  caso_teste: "evaluations/casos/FIS-41.md"
  passa_para: "FIS-39 (se a empresa ainda não está no Domínio) e rotina de publicação de documentos no portal"
  executora: ac-dominio-operador
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, ato_externo, evidencia, casos_de_borda, passa_para]
---

# FIS-41 · POP | Cadastro do cliente no Portal do Cliente Onvio

> **Como a IA ajuda neste POP:** a IA prepara a ficha do usuário pelas 5 abas e guia a contadora no Onvio pela receita `portais/fis-41-onvio-usuario-cliente.md` da ac-dominio-operador (modo guiado: login, código e cliques são dela). O aviso ao cliente fica pronto para o ok da contadora.

## Passo a passo (texto do POP da Day)

> **Objetivo:** cadastrar um cliente no Portal do Cliente Onvio e enviar o aviso para ele criar a senha e acessar o portal.

### Informações do processo

- **Processo:** Cadastro do usuário do cliente no Portal do Cliente Onvio
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Entrada de cliente
- **Quando usar:** na entrada de um cliente, para liberar o acesso dele ao Portal do Cliente
- **Sistemas e portais:** Onvio (Onvio Gestão e Portal do Cliente)
- **Fonte:** DOC - COMO CADASTRAR CLIENTE NO PORTAL DO CLIENTE ONVIO.docx · Contabilidade Estruturada, Aula 12 (Fiscal parte 1)

---

### Passo a passo

1. Acessar o Portal do Cliente: [https://onvio.com.br/staff/#/dashboard-core-center](https://onvio.com.br/staff/#/dashboard-core-center).
2. Clicar nas barrinhas (menu) e selecionar a opção **Portal do Cliente** (em **Minhas aplicações**).
3. Ir em **Configurações** → **Usuários de Clientes**.
4. Clicar em **Novo Usuário**.
5. Na primeira aba (**1 Geral**), preencher os dados da pessoa que será responsável pela empresa: **Nome**, **CPF**, **Telefone** e **E-mail de contato**.
   - **Atenção:** solicitar ao cliente um e-mail que ele acesse com frequência e, depois, clicar na opção **Ativar** (em **Acesso ao Portal do Cliente**).
6. Vai aparecer a tela **Enviar um convite para "nome da empresa"?**, para enviar o aviso para o cliente criar a senha dele e poder acessar o portal: clicar em **Envie agora** e avisar o cliente.
   - A tela também tem os botões **Enviar mais tarde** e **Cancelar**.
7. Na segunda aba (**2 Departamentos**), selecionar os departamentos a que o cliente terá acesso. O documento diz que o escritório usa os departamentos destacados em amarelo. \[A VALIDAR: o print não tem destaque em amarelo; nele estão habilitados Administrativo, Contábil, Patrimônio, Pessoal e GERAL, e desabilitados Financeiro, Fiscal e Registro de Empresas.\]
8. Na terceira aba (**3 Clientes**), selecionar a empresa a que o cliente terá acesso (somente a dele).
9. Na quarta aba (**4 Permissões**), selecionar as permissões do cliente. O escritório usa apenas a primeira, **Habilitar a Manifestação de NF-e** (a outra é **Visualiza solicitações de serviços de outros usuários**) → **Avançar**.
10. Na última aba (**5 Notificações**), selecionar as notificações que o cliente vai receber. O escritório usa somente as duas primeiras:
    - **Notificar a cada trâmite realizado nas solicitações de serviço**
    - **Notificar sobre documentos publicados antes do vencimento e sobre documentos publicados não visualizados**
    - Ficam desligadas: **Notificar a cada CND consultada** e **Encaminhar um e-mail mensal com o total de notas armazenadas no BOX-e por empresa**.
11. Clicar em **Concluir**, avisar o cliente de que ele vai receber um e-mail e orientá-lo, caso precise de auxílio.

---

> **Critério de conclusão:** o cadastro foi concluído e o cliente foi avisado de que vai receber o e-mail para acessar o portal.

### Versão em PDF

(anexo no Notion)

> **Controle:** Revisar: departamentos do passo 7 a validar · dados reais tarjados no PDF · Aula 12 (Fiscal parte 1)
