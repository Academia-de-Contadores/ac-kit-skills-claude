---
codigo: SOC-18
titulo: "POP | Cadastro de procuração no e-CAC"
departamento: Societário
skill_executora: ac-societario
nivel: E1
onda: 3
fonte_notion: 2345eecf-f008-82c6-9d82-019844a8dbfc
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "Na entrada do cliente, quando o escritório precisa de procuração eletrônica no e-CAC"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "CNPJ e razão social do cliente"
      origem: escritorio
      formato: "cadastro do cliente (cliente.json) e cartão CNPJ"
      obrigatorio: true
      muda_resultado: false
    - documento: "titular que vai conceder a autorização (sócio administrador ou representante legal) e o nível da conta gov.br dele"
      origem: cliente
      formato: "nome, CPF e nível prata ou ouro"
      obrigatorio: true
      muda_resultado: true
    - documento: "CPF ou CNPJ do representante digital que vai receber a autorização (contadora ou escritório)"
      origem: escritorio
      formato: texto
      obrigatorio: true
      muda_resultado: false
    - documento: "serviços e prazo da autorização, definidos pela contadora"
      origem: contadora
      formato: "lista de serviços e data final (até 5 anos)"
      obrigatorio: true
      muda_resultado: true
    - documento: "contrato de prestação de serviços assinado"
      origem: escritorio
      formato: pdf
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "quem vai clicar no e-CAC, a contadora ou o cliente?"
    - "o cliente tem gov.br com nível suficiente ou certificado digital?"
    - "é primeira autorização, renovação ou troca de contador?"
    - "quais serviços e por quanto tempo?"
  pare_se:
    - "alguém pede para a IA cadastrar, validar, alterar ou cancelar autorização no Portal de Serviços ou no e-CAC (IN RFB 2.320/2026, art. 13: a IA só orienta)"
    - "cliente sem gov.br prata ou ouro e sem decisão da contadora sobre a procuração digital (art. 7º, II, e arts. 8º e 9º)"
    - "CNPJ do cliente em situação que impede o uso da autorização (art. 14)"
    - "pedido de substabelecer a autorização (vedado, art. 8º, § 3º)"
    - "serviços ou prazo não definidos pela contadora"
    - "o texto da Day ainda descreve a procuração antiga e precisa ser revisto"
  fontes:
    - id: "comum:RFB-28"
      sustenta: "autorização de acesso no Portal de Serviços (art. 6º, parágrafo único), serviços exatos e prazo de até 5 anos (art. 7º, § 1º), validação pelo representante em 30 dias (art. 7º, § 2º), procuração digital para quem não tem prata ou ouro (arts. 7º, II, 8º e 9º), emissão e cancelamento só pela internet (art. 12), automação vedada (art. 13) e situações do CNPJ que impedem o uso (art. 14)"
      vigencia: "IN RFB 2.320/2026, DOU 09/04/2026"
    - id: "comum:RFB-29"
      sustenta: "Guia do Usuário das Autorizações de Acesso: troca do nome procuração eletrônica por autorização de acesso e caminho da procuração digital"
      vigencia: "serviço gov.br modificado em 12/11/2026"
      observacao: "CC BY-ND: citado por id e link, sem copiar o texto"
    - id: "softwares:ECAC-06"
      sustenta: "Termo de Uso da RFB, itens 7.2.2 e 7.2.3: sem robô e sem contornar a autenticação ou a procuração digital"
      vigencia: "atualizado em 11/06/2026"
      observacao: "CC BY-ND: citado por id e link"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: checklist
    caminho: "checklists/SOC-18.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar o checklist, a orientação ao cliente e o comprovante da autorização em Clientes/<cliente>/<AAAA-MM>/SOC-18/"
    - item: cadastro_cliente
      para: "saber CNPJ, razão social e quem é o sócio administrador"
    - item: dado
      para: "autorização a pedir: titular, nível da conta gov.br dele, representante, serviços e prazo definidos pela contadora"
      modelo: "modelos/autorizacao-acesso.exemplo.csv"
  entrega: "checklist preenchido e mensagem pronta ao cliente com o representante, os serviços e o prazo para ele conceder a autorização de acesso no Portal de Serviços pela conta gov.br dele, mais o lembrete para a contadora validar em até 30 dias; quem clica é o cliente e a contadora, e o envio da mensagem só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "comprovante da autorização ativa, com serviços e vigência, salvo pela contadora na pasta do cliente"
    - "mensagem aprovada, data do envio e data da validação pela contadora, no pacote"
  reverificar_em: "2027-05-31"
  casos_de_borda:
    - "cliente MEI sem certificado digital (concede pelo gov.br prata ou ouro)"
    - "autorização antiga ainda vigente de outro contador (o cliente cancela, art. 12)"
    - "cliente pessoa física"
    - "representante legal diferente do sócio"
    - "autorização vencida"
    - "titular sem gov.br prata ou ouro (procuração digital com documentos e entrega em 30 dias)"
  caso_teste: "evaluations/casos/SOC-18.md"
  passa_para: "SOC-19 (Acessórias) e, na transferência, SOC-24 (fluxo de entrada) e a rotina da ac-fiscal"
  executora: ac-societario
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, meio, preparo, entrega, evidencia, reverificar_em, casos_de_borda, caso_teste, passa_para, executora]
---

# SOC-18 · POP | Cadastro de procuração no e-CAC

> **Atualização de legislação (30/11/2026):** A IN RFB 2.320/2026 trocou a procuração do e-CAC pela **Autorização de Acesso** e proíbe automatizar essa autorização. A IA só orienta: quem clica é a contadora ou o cliente. O texto da Day abaixo ainda descreve a procuração antiga e precisa ser revisto.

> **Como a IA ajuda neste POP:** prepara o checklist `checklists/SOC-18.md` e a mensagem ao cliente com o representante, os serviços e o prazo da autorização de acesso. Não abre o Portal de Serviços nem o e-CAC: a IN RFB 2.320/2026, art. 13, proíbe automação de navegador nas autorizações de acesso. Quem concede é o cliente, pela conta gov.br dele; quem valida em até 30 dias é a contadora, no navegador dela. Por isso o POP passou de E3 para E1 (30/11/2026).

## Passo a passo (texto do POP da Day)

> **Objetivo:** cadastrar no e-CAC a procuração eletrônica para o procurador, com vigência de 5 anos e todos os serviços, e assiná-la com o certificado digital.

**Processo:** Cadastro de procuração no e-CAC
**Departamento:** Legalização
**Tipo:** POP (passo a passo) · **Recorrência:** Entrada de cliente
**Quando usar:** na entrada do cliente, quando o escritório precisa de procuração eletrônica no e-CAC
**Sistemas e portais:** e-CAC (Receita Federal), [Gov.br](http://Gov.br) e certificado digital
**Fonte:** PDF - POP PROCURAÇÃO.pdf · Contabilidade Estruturada, Aula 10 (Societário); cópia na Aula 16 (Legalização e mapeamento)

---

### Passo a passo

1. Acessar o link: https://cav.receita.fazenda.gov.br/ecac/
2. Entrar com o certificado digital.
   - No print da tela de entrada do e-CAC, o botão em destaque é **Entrar com [gov.br](http://gov.br)**.
3. Clicar em **Senhas e Procurações** → **Cadastro, Consulta e Cancelamento – Procuração para e-CAC**.
   - O link fica no bloco **Procuração para o Portal e-CAC – Eletrônica**.
4. Clicar em **Cadastrar Procuração** (as outras opções da tela são Consultar por Outorgante, Consultar por Procurador e Cancelar Procuração).
5. Preencher os dados do procurador (CPF/CNPJ), preencher a vigência (5 anos) e marcar a opção de todos os serviços.
   - Em **Dados do Procurador**, escolher **Pessoa Física** ou **Pessoa Jurídica** e preencher o CPF ou o CNPJ.
   - Em **Dados da Procuração**, a data inicial da **Vigência** já aparece preenchida no print; preencher a data final (formato ddmmaaaa).
   - Em **Opções de Atendimento Permitidas para Delegação**, marcar a caixa **Todos os serviços existentes e os que…** (texto cortado no print).
6. Por fim, cadastrar a procuração: marcar **Não sou um robô** e clicar em **Cadastrar Procuração**.
7. Assinar com o certificado.

---

### Pontos de atenção

- O documento destaca em vermelho: marcar a opção de todos os serviços.

> **Critério de conclusão:** procuração cadastrada no e-CAC e assinada com o certificado.

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · Aula 10 (Societário); cópia na Aula 16 (Legalização e mapeamento)
