---
codigo: SOC-13
titulo: "POP | Assinatura de processo na Junta Comercial"
departamento: Societário
skill_executora: ac-portais-governo
nivel: E3
onda: 3
fonte_notion: 4fb5eecf-f008-8378-a8ed-012fb6843592
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "Quando o escritório envia ao sócio o link para assinar um processo na Junta Comercial"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "número do protocolo ou do PRP do processo no Empresa Fácil"
      origem: escritorio
      formato: "texto, do pacote do SOC-12, SOC-15 ou SOC-17"
      obrigatorio: true
      muda_resultado: false
    - documento: "lista de assinantes aprovada pela contadora: quem assina e o quê (contrato, CRC do contador, outros documentos)"
      origem: contadora
      formato: "json ou md no pacote do processo"
      obrigatorio: true
      muda_resultado: true
    - documento: "forma de assinatura de cada sócio: certificado A1 ou A3, gov.br prata ou ouro, ou certificado na nuvem"
      origem: cliente
      formato: "na lista de assinantes"
      obrigatorio: true
      muda_resultado: true
    - documento: "contato do sócio para o envio"
      origem: cliente
      formato: "e-mail ou WhatsApp do cadastro do cliente"
      obrigatorio: true
      muda_resultado: false
    - documento: "contadora logada no Empresa Fácil (gov.br ou certificado)"
      origem: contadora
      formato: "acesso ao portal"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "o sócio tem certificado A1 ou A3 (token, cartão ou instalado no computador)?"
    - "tem gov.br prata ou ouro?"
    - "usa Windows?"
    - "o certificado está dentro da validade?"
  pare_se:
    - "sócio sem nenhuma forma de assinar (sem certificado e com gov.br bronze)"
    - "certificado vencido"
    - "link do processo expirado ou processo em exigência"
    - "documento com dado errado antes de assinar"
    - "assinatura pedida em documento que a contadora ainda não aprovou"
    - "assinante no Quadro de Assinantes diferente da lista aprovada"
    - "captcha, login, dois fatores ou pedido de certificado da contadora"
    - "tela do Empresa Fácil diferente da receita (as telas não descritas no POP ficam para conferir na primeira execução)"
  fontes:
    - id: "societario:PR-07"
      sustenta: "formas de assinatura aceitas no Empresa Fácil (gov.br prata ou ouro com verificação em duas etapas, e-CPF A1 ou A3, certificado em nuvem com go-signer) e o erro de PDF que já tem assinatura eletrônica"
      vigencia: "sistema até fev/2026"
    - id: "societario:PR-03"
      sustenta: "documento natodigital com assinatura digital ou eletrônica obrigatória na JUCEPAR desde 01/10/2023 (arts. 2º e 3º)"
      vigencia: "RP 01/2023, alterada pelas RP 1/2024 e 2/2025"
    - id: "societario:PR-16"
      sustenta: "o processo, o quadro de assinantes e o link de assinatura ficam no portal Empresa Fácil (login gov.br)"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: receita_portal
    caminho: "portais/empresa-facil-assinatura.md"
  preparo:
    - item: navegador
      para: "abrir o processo no Empresa Fácil e conferir o Quadro de Assinantes pelo navegador da contadora"
    - item: login_govbr
      para: "entrar no Empresa Fácil com o gov.br da contadora (ou o certificado dela) e deixar o processo aberto"
    - item: pasta_escritorio
      para: "guardar o quadro de assinaturas e o PDF do processo assinado em Clientes/<cliente>/<AAAA-MM>/SOC-13/"
    - item: pasta_downloads
      para: "pegar o PDF do processo com as assinaturas baixado do portal"
    - item: dado
      para: "número do protocolo ou do PRP do processo"
      como_obter: "anotado no pacote do POP que abriu o processo (SOC-12, SOC-15 ou SOC-17)"
    - item: dado
      para: "lista de assinantes aprovada pela contadora, com a forma de assinar e o contato de cada um"
      modelo: "modelos/assinantes.exemplo.csv"
  entrega: "mensagem pronta para cada sócio, com o link e o passo a passo da forma de assinar dele, e quadro de assinaturas com o status de cada assinante conferido no Empresa Fácil; o envio da mensagem só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "quadro de assinaturas com o status de cada assinante e a data da conferência, no pacote"
    - "print ou PDF do processo com todas as assinaturas, salvo na pasta do cliente"
  reverificar_em: "2027-05-31"
  casos_de_borda:
    - "sócio sem certificado (usar gov.br)"
    - "token não reconhecido pelo computador"
    - "sócio fora da cidade"
    - "vários assinantes em ordem diferente"
    - "link vencido que precisa ser gerado de novo"
  caso_teste: "evaluations/casos/SOC-13.md"
  passa_para: "protocolo do processo no SOC-12 (abertura), SOC-15 (alteração) ou SOC-17 (baixa)"
  executora: ac-portais-governo
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, meio, preparo, entrega, evidencia, reverificar_em, casos_de_borda, caso_teste, passa_para]
---

# SOC-13 · POP | Assinatura de processo na Junta Comercial

> **Como a IA ajuda neste POP:** no navegador da contadora e com o login dela, abre o processo no Empresa Fácil, confere o Quadro de Assinantes com a lista aprovada (receita `portais/empresa-facil-assinatura.md` da ac-portais-governo), prepara a mensagem de cada sócio conforme a forma de assinar dele e, depois do envio aprovado, confere o status das assinaturas. Quem assina é o sócio, com o gov.br ou o certificado dele; a IA nunca assina nem lida com senha, PIN ou certificado.

## Passo a passo (texto do POP da Day)

> **Objetivo:** orientar o cliente a assinar, pelo link enviado pelo escritório, o processo da Junta Comercial com certificado digital A1 ou A3.

**Processo:** Assinatura de processo na Junta Comercial (manual de assinatura para o cliente)
**Departamento:** Legalização
**Tipo:** POP (passo a passo) · **Recorrência:** Por demanda
**Quando usar:** quando o escritório envia ao sócio o link para assinar um processo na Junta Comercial
**Sistemas e portais:** Junta Comercial (link de assinatura enviado pelo escritório) e certificado digital A1 ou A3
**Fonte:** DOC - POP ASSINATURA JUNTA COMERCIAL.docx · Contabilidade Estruturada, Aula 10 (Societário); cópia na Aula 16 (Legalização e mapeamento); POP_ASSINATURA_JUNTA_COMERCIAL.pdf · POP que já estava no Notion (Time → funcionario especifico | Fiscal → Processos | POP)

---

### Passo a passo

1. Acessar o link enviado por nós (escritório).
2. Clicar em **Assinar**.
   - No print, o botão **Assinar** em destaque fica na linha do **Contrato**, no quadro **Documentos levados ao registro**; abaixo aparece o quadro **Outros documentos** (CRC e OAB).
3. Assinar com certificado A1 ou A3.
   - Na janela **Escolha o tipo de assinatura digital**, clicar em **Assinar com certificado A1 ou A3** (para quem assina com token, smart card ou aplicativo instalado no computador). As outras opções são **Assinar no GOV.BR** (exige identidade gov.br com nível prata ou ouro) e **Assinar na Nuvem** (certificado digital na nuvem).
4. Selecionar o seu certificado.
   - Abre a janela **Segurança do Windows – Select certificate**, com o certificado instalado no computador.
5. Clicar em **OK**.
6. Pronto, documento assinado.

> **Critério de conclusão:** documento assinado.

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · dados reais tarjados no PDF · Aula 10 (Societário); cópia na Aula 16
