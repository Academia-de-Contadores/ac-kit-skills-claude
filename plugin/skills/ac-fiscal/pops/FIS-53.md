---
codigo: FIS-53
titulo: "POP | Cópia da declaração do Imposto de Renda Pessoa Física"
departamento: Fiscal
skill_executora: ac-fiscal
nivel: E1
onda: 2
fonte_notion: 7745eecff0088227b47801a490f391bb
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "quando for preciso a cópia da declaração do Imposto de Renda Pessoa Física de um ano"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "pedido da cópia (CPF, nome, ano-calendário, exercício, finalidade, acesso)"
      origem: contadora
      formato: "CSV no modelo modelos/FIS-53-pedido-copia-irpf.exemplo.csv"
      obrigatorio: true
      muda_resultado: true
    - documento: "procuração ativa para o CPF do cliente ou e-CPF do cliente"
      origem: escritorio
      formato: "registro da autorização de acesso (FIS-40) ou certificado do cliente"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "de qual exercício é a cópia?"
    - "para que o cliente precisa (financiamento, conferência, retificação)?"
    - "a contadora tem procuração ou o cliente tem e-CPF?"
  pare_se:
    - "não há procuração nem e-CPF (pedir a autorização de acesso pelo FIS-40)"
    - "a declaração do ano não aparece ou está com pendência"
    - "alguém pedir a senha do gov.br do cliente"
    - "qualquer passo no e-CAC: a contadora faz; a IA não entra"
  fontes:
    - id: "softwares:ECAC-04"
      sustenta: "lista de serviços do e-CAC: Meu Imposto de Renda e Cópia de Declaração"
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026, art. 13: vedada automação no e-CAC; a contadora faz"
    - id: "softwares:ECAC-06"
      sustenta: "Termo de Uso da RFB, item 7.2.2: bots e scrapers vedados"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica: sem conta; a IA confere CPF, nome e exercício no PDF e renomeia o arquivo"
  meio:
    tipo: checklist
    caminho: "checklists/FIS-53.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar a cópia da declaração em Clientes/<cliente>/FIS-53/"
    - item: pasta_downloads
      para: "pegar o PDF que a contadora baixar do e-CAC"
    - item: certificado_login
      para: "a contadora entra no e-CAC com o certificado dela e muda o perfil para o CPF do cliente; a IA não entra"
    - item: dado
      para: "CPF, exercício e finalidade da cópia"
      modelo: "modelos/FIS-53-pedido-copia-irpf.exemplo.csv"
  entrega: "pedido de cópia conferido (CPF, exercício, finalidade), checklist preenchido para a contadora e, depois que ela baixar, o PDF conferido e renomeado com a mensagem ao cliente; o envio só depois do ok"
  ato_externo: true
  gate_humano: "a contadora revê o PDF e a mensagem antes de mandar ao cliente"
  evidencia:
    - "PDF da cópia da declaração salvo na pasta do cliente com o exercício no nome"
  reverificar_em: null
  casos_de_borda:
    - "ano muito antigo sem cópia disponível"
    - "declaração retificada (cópia da última)"
    - "declaração com pendência"
    - "cliente que só tem o recibo"
  caso_teste: "evaluations/casos/FIS-53.md"
  passa_para: "FIS-20 (uso da cópia na nova declaração) ou FIS-54 (se o pedido era para pagamento de quota)"
  executora: ac-fiscal
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, meio, preparo, entrega, ato_externo, evidencia, casos_de_borda, passa_para]
---

# FIS-53 · POP | Cópia da declaração do Imposto de Renda Pessoa Física

> **Como a IA ajuda neste POP:** a IA confere o pedido e a procuração, explica o checklist `checklists/FIS-53.md`, confere o PDF que a contadora salvar (CPF, nome, exercício) e redige a mensagem ao cliente. O e-CAC é da contadora, sem automação.

## Passo a passo (texto do POP da Day)

> **Objetivo:** tirar no e-CAC a cópia da declaração do Imposto de Renda Pessoa Física do ano desejado.

### Informações do processo

- **Processo:** Cópia da declaração do Imposto de Renda Pessoa Física pelo e-CAC
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Por demanda
- **Quando usar:** quando for preciso a cópia da declaração do Imposto de Renda Pessoa Física de um ano
- **Sistemas e portais:** e-CAC (Receita Federal), [gov.br](http://gov.br) e certificado digital e-CPF
- **Fonte:** PDF - POP MANUAL DA PREFEITURA - CÓPIA DO EMPOSTO DE RENDA.pdf · Contabilidade Estruturada, Aula 14 (Fiscal parte 3); POP\_IMPOSTO\_DE\_RENDA.pdf · POP do Fiscal que já estava no Notion

### Orientações de uso

1. Ter o certificado digital e-CPF instalado na máquina.

---

### Passo a passo

1. Acessar o link [https://cav.receita.fazenda.gov.br/ecac/](https://cav.receita.fazenda.gov.br/ecac/).
2. Logar com o certificado digital e-CPF.
   - A tela de entrada do e-CAC mostra o quadro **Acesso** [**gov.br**](http://gov.br), com o botão **Entrar com** [**gov.br**](http://gov.br); no [gov.br](http://gov.br), o certificado é escolhido na janela **Selecionar um certificado** → **OK**.
3. Clicar, no canto esquerdo, em **Meu Imposto de Renda (Extrato da DIRPF)**.
4. Selecionar o ano desejado nas abas de ano (2022, 2021, 2020…).
   - Cada aba mostra a situação da declaração (no exemplo, “Processada”) e a área **Serviços**, com os grupos Processamento, Declaração, Pagamento, Restituição, Documentos e Outros.
5. Clicar em **Cópia da Declaração**.
   - No print, a opção aparece na lista que abre abaixo da declaração do ano, em **Declarações**, junto de Extrato do Processamento, Preencher Declaração Online, Baixar Arquivo da Declaração Entregue, Consultar e Alterar Conta para Crédito de Restituição e Cópia do Recibo de Entrega. Ela também aparece no grupo **Documentos** da área Serviços.

---

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · dados reais tarjados no PDF · Aula 14 (Fiscal parte 3)
