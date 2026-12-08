---
codigo: FIS-71
titulo: "POP | Emissão da guia de parcelamento do Simples Nacional"
departamento: Fiscal
skill_executora: ac-integra-contador
nivel: A
onda: 2
fonte_notion: 3dd5eecff008836390ff019283dc2030
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "sempre que precisar emitir o DAS da parcela de um parcelamento do Simples Nacional de um cliente"
  aplica_a:
    periodicidade: mensal
    meses: []
    dia_limite: null
    regimes: [simples]
    condicoes: [tem_parcelamento]
  entradas:
    - documento: "CNPJ da empresa do Simples"
      origem: escritorio
      formato: "cadastro do cliente (JSON)"
      obrigatorio: true
      muda_resultado: true
    - documento: "número do parcelamento"
      origem: contadora
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: "mês da parcela a emitir"
      origem: contadora
      formato: AAAA-MM
      obrigatorio: true
      muda_resultado: true
    - documento: "comprovantes das parcelas anteriores"
      origem: cliente
      formato: "comprovantes (PDF)"
      obrigatorio: true
      muda_resultado: true
    - documento: "contadora logada no e-CAC pelo certificado do escritório com procuração (nunca pedir senha)"
      origem: contadora
      formato: "sessão aberta pela contadora"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "qual o mês da parcela?"
    - "as parcelas anteriores foram pagas?"
    - "o cliente quer antecipar parcelas?"
    - "há mais de um parcelamento do mesmo CNPJ?"
  pare_se:
    - "há parcela anterior em atraso"
    - "o parcelamento está rescindido ou consolidado de outra forma"
    - "a pasta de destino está marcada A VALIDAR no POP (cita MEI num POP do Simples)"
    - "o portal pedir captcha ou mostrar tela diferente"
    - "qualquer acesso ao e-CAC (a contadora logada faz; nunca automatizar)"
  fontes:
    - id: "fiscal:FIS-KB-002"
      sustenta: "Resolução CGSN 140/2018: regulamento do Simples Nacional (apuração, declaração, parcelamento)"
      vigencia: multivigente
    - id: "fiscal:FIS-KB-003"
      sustenta: "manuais oficiais do PGDAS-D, do PGMEI e dos parcelamentos do Simples, que descrevem as telas que a contadora usa"
    - id: "fiscal:FIS-KB-019"
      sustenta: "documentação do Integra Contador por serviço (PGMEI, PGDASD, PARCSN, PARCMEI, SICALC, DCTFWEB, MIT), para a troca do checklist pela API quando a AC contratar"
    - id: "softwares:IC-01"
      sustenta: "catálogo de serviços do Integra Contador (idSistema e idServico) para conferir qual serviço da API substitui este checklist"
    - id: "softwares:IC-02"
      sustenta: "procuração do e-CAC exigida por serviço do Integra Contador, condição para usar a API no lugar do checklist"
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação"
    - id: "softwares:ECAC-06"
      sustenta: "Termo de Uso da RFB, item 7.2: condutas vedadas, entre elas robôs e contornar procuração; por isso a IA prepara e a contadora clica no sistema da Receita"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica (o valor da parcela vem do portal)"
  meio:
    tipo: checklist
    caminho: "checklists/FIS-71.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar o DAS da parcela, a tabela de controle e a mensagem em Clientes/<cliente>/<AAAA-MM>/FIS-71/"
    - item: cadastro_cliente
      para: "ler o CNPJ e se há procuração no e-CAC"
    - item: dado
      para: "parcela pedida: número do parcelamento, mês, vencimento e se as anteriores foram pagas"
      modelo: "modelos/FIS-70-71-parcela.exemplo.csv"
  entrega: "DAS da parcela emitido em PDF, salvo como PARC.SIMPLES NACIONAL, competência e nome do cliente, com tabela de controle (parcela, vencimento, valor, situação) e mensagem pronta ao cliente; o envio e o pagamento só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora confere o quadro preparado, entra no sistema da Receita com o login dela e transmite ou emite ela mesma; a IA não entra no sistema"
  evidencia:
    - "PDF do DAS da parcela salvo na pasta de parcelamentos e tabela de controle atualizada"
  reverificar_em: null
  casos_de_borda:
    - "parcela em atraso"
    - "antecipação de parcelas"
    - "vencimento no último dia útil"
    - "cliente que migrou de regime com parcelamento ativo"
    - "parcelamento de MEI (usar o FIS-70)"
  caso_teste: "evaluations/casos/FIS-71.md"
  passa_para: "FIS-36 ou FIS-37 (apuração mensal do Simples) e controle de pagamentos do cliente"
  executora: ac-integra-contador
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, gate_humano, evidencia, casos_de_borda, caso_teste, passa_para]
---

# FIS-71 · POP | Emissão da guia de parcelamento do Simples Nacional

> **Como a IA ajuda neste POP:** a IA confere as parcelas anteriores e a situação do parcelamento, deixa o checklist para a contadora emitir o DAS da parcela logada e, depois, salva o PDF, atualiza a tabela de controle e escreve a mensagem ao cliente. Sem automação no sistema da Receita.

## Passo a passo (texto do POP da Day)

> **Objetivo:** emitir no e-CAC o DAS da parcela do parcelamento do Simples Nacional e salvar o arquivo na pasta de parcelamentos do Fiscal.

### Informações do processo

- **Processo:** emissão da guia (DAS) de parcelamento do Simples Nacional
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Por demanda
- **Quando usar:** sempre que precisar emitir o DAS da parcela de um parcelamento do Simples Nacional de um cliente
- **Sistemas e portais:** e-CAC (Receita Federal) com login [Gov.br](http://Gov.br) e certificado digital do escritório, área do Simples Nacional
- **Fonte:** DOC - POP PARCELAMENTO SIMPLES NACIONAL.docx (versão mais recente, base desta página) · Contabilidade Estruturada, Aula 15 (Fiscal parte 4); PDF - POP EMISSÃO DE GUIA DE PARCELAMENTO SIMPLES NACIONAL.pdf (versão de 2023) · Aula 14 (Fiscal parte 3); POP\_EMISSAO\_DE\_PARCELAMENTO\_SIMPLES\_NACIONAL.pdf (mesma versão de 2023) · POP do Fiscal que já estava no Notion (Time → POPs → Fiscal)

---

### Passo a passo

1. Entrar no link [https://cav.receita.fazenda.gov.br/autenticacao/login](https://cav.receita.fazenda.gov.br/autenticacao/login)
2. Clicar em **Entrar com** [**gov.br**](http://gov.br); em outras opções de identificação, selecionar **Seu certificado digital** e, em seguida, escolher o certificado do escritório (no documento, o da Soluconte).
   - Na janela **Selecionar um certificado**, escolher o certificado na lista e clicar em **OK**.
3. Clicar em **Alterar perfil de acesso**, digitar o CNPJ em **Procurador de pessoa jurídica – CNPJ** e clicar em **Alterar**.
4. Seguir o caminho **Simples Nacional** → **Parcelamento (Simples e Simei)** → **Solicitar, acompanhar e emitir DAS de parcelamento**.
   - No bloco **Parcelamento (Simples e Simei)** da aba Simples Nacional, esse link é o último da lista.
5. Clicar em **Emissão de Parcela** (as outras opções do menu são Pedido de Parcelamento, Consulta Pedidos de Parcelamento e Desistência do Parcelamento).
6. Na janela **Emissão de Parcela**, marcar **Sou humano** e clicar em **Continuar**.
7. Em **Parcelas disponíveis para impressão**, conferir a parcela e o valor e clicar em **Continuar**.
   - A tela tem a opção **Antecipar parcelas?** e avisa: "Selecione 'continuar' para emitir os documentos de arrecadação das parcelas exibidas".
8. Na coluna **DAS**, clicar em **Imprimir** (a outra opção é **Pagar Online**).
9. O arquivo é baixado na pasta de downloads e também abre em PDF (Adobe).
10. Criar a pasta e salvar o arquivo como "PARC.SIMPLES NACIONAL competência que está tirando e nome do cliente". Exemplo: PARC.SIMPLES NACIONAL 062025 NOME DO CLIENTE.
11. Salvar o arquivo na pasta Fiscal → Parcelamentos → Ano vigente → Competência vigente → MEI. \[A VALIDAR: a pasta indicada é a do MEI, num POP do Simples Nacional\]

> **Critério de conclusão:** o DAS da parcela foi impresso e salvo na pasta de parcelamentos do ano e da competência vigentes.

### Versão em PDF

O PDF abaixo é a versão de 2023, com o título "Emissão de guia de parcelamento Simples Nacional MEI": entra pelo e-CAC com [Gov.br](http://Gov.br) nível Ouro, altera o perfil em "Responsável Legal do CNPJ perante a RFB" e segue Simples Nacional → Parcelamento - Microempreendedor Individual → Emissão de Parcela → Continuar → Imprimir.

(anexo no Notion)

> **Controle:** Revisar: pasta do arquivo cita MEI · dados reais tarjados no PDF · Aula 14 (Fiscal parte 3); versão nova na Aula 15 (Fiscal parte 4)
