---
codigo: FIS-70
titulo: "POP | Emissão da guia de parcelamento do MEI"
departamento: Fiscal
skill_executora: ac-integra-contador
nivel: A
onda: 2
fonte_notion: 9485eecff00882969aac01c681778114
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "sempre que precisar emitir o DAS da parcela de um parcelamento do MEI de um cliente. Os POPs de origem trazem três caminhos: pelo e-CAC com o certificado digital do escritório (1), pelo e-CAC com CPF e senha do [Gov.br](http://Gov.br) (2) e pelo Portal do Simples Nacional com código de acesso (3)."
  aplica_a:
    periodicidade: mensal
    meses: []
    dia_limite: null
    regimes: [mei]
    condicoes: [tem_parcelamento]
  entradas:
    - documento: "CNPJ do MEI e CPF do responsável"
      origem: escritorio
      formato: "cadastro do cliente (JSON)"
      obrigatorio: true
      muda_resultado: true
    - documento: "número do parcelamento (ou confirmação de que existe pedido ativo)"
      origem: contadora
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: "mês da parcela a emitir"
      origem: contadora
      formato: AAAA-MM
      obrigatorio: true
      muda_resultado: true
    - documento: "situação das parcelas anteriores (comprovantes)"
      origem: cliente
      formato: "comprovantes (PDF)"
      obrigatorio: true
      muda_resultado: true
    - documento: "contadora logada no e-CAC pelo certificado do escritório com procuração do cliente, ou o cliente logado (nunca pedir senha do gov.br nem código de acesso)"
      origem: contadora
      formato: "sessão aberta pela contadora"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "qual o mês da parcela?"
    - "as parcelas anteriores foram pagas?"
    - "o MEI tem dívida constituída até 13/10/2026 que pode entrar na remissão de 2027?"
    - "o cliente quer antecipar parcelas?"
  pare_se:
    - "a parcela é de 2027 em diante e o parcelamento pode ter sido extinto pela remissão (conferir antes, conforme o aviso do POP)"
    - "há parcela anterior em atraso (risco de rescisão)"
    - "o MEI não tem procuração nem acesso"
    - "o portal pedir captcha ou mostrar tela diferente"
    - "qualquer acesso ao e-CAC (a contadora logada faz; nunca automatizar)"
  fontes:
    - id: "fiscal:FIS-KB-002"
      sustenta: "Resolução CGSN 140/2018: regulamento do Simples Nacional (apuração, declaração, parcelamento)"
      vigencia: multivigente
    - id: "fiscal:FIS-KB-003"
      sustenta: "manuais oficiais do PGDAS-D, do PGMEI e dos parcelamentos do Simples, que descrevem as telas que a contadora usa"
    - id: "fiscal:FIS-KB-005"
      sustenta: "LC 238/2026: limites de receita do MEI de 2027 (R$ 110.000,00) e 2028 (R$ 140.000,00) e remissão de dívidas do MEI"
      vigencia: "publicada em 21/10/2026"
    - id: "comum:RFB-24"
      sustenta: "LC 238/2026: novo teto do MEI e remissão de dívidas; em 2026 o limite continua R$ 81.000,00"
      vigencia: "publicada em 21/10/2026"
      observacao: "art. 3º condiciona a ampliação do teto à previsão orçamentária: reconferir antes de usar o teto de 2027"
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
    caminho: "checklists/FIS-70.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar o DAS da parcela, a tabela de controle e a mensagem em Clientes/<cliente>/<AAAA-MM>/FIS-70/"
    - item: cadastro_cliente
      para: "ler o CNPJ do MEI e se há procuração no e-CAC"
    - item: dado
      para: "parcela pedida: número do parcelamento, mês, vencimento e se as anteriores foram pagas"
      modelo: "modelos/FIS-70-71-parcela.exemplo.csv"
  entrega: "DAS da parcela do mês emitido em PDF, salvo como PARC.MEI, competência e nome do cliente (o prefixo do nome do arquivo está marcado A VALIDAR no POP) na pasta Fiscal, Parcelamentos, ano, competência, MEI, com tabela de controle (parcela, vencimento, valor, situação) e mensagem pronta ao cliente; o envio e o pagamento só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora confere o quadro preparado, entra no sistema da Receita com o login dela e transmite ou emite ela mesma; a IA não entra no sistema"
  evidencia:
    - "PDF do DAS da parcela salvo na pasta de parcelamentos e tabela de controle atualizada com o comprovante de pagamento quando chegar"
  reverificar_em: "2027-01-04"
  casos_de_borda:
    - "dívida que entra na remissão a partir de 01/01/2027"
    - "primeira parcela ainda não paga (as demais só liberam depois)"
    - "parcela atrasada"
    - "antecipação de parcelas"
    - "parcelamento especial, RELP ou PERT-MEI"
  caso_teste: "evaluations/casos/FIS-70.md"
  passa_para: "FIS-31 (DAS do mês do MEI) e FIS-03 (rotina mensal do acompanhamento)"
  executora: ac-integra-contador
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, gate_humano, evidencia, reverificar_em, casos_de_borda, caso_teste, passa_para]
---

# FIS-70 · POP | Emissão da guia de parcelamento do MEI

> **Atualização de legislação (30/11/2026)**
>
> Dívidas federais do MEI constituídas até 13/10/2026, inclusive parceladas, terão **remissão de 100% a partir de 01/01/2027**, se o DAS ficar em dia nos 6 meses seguintes (LC 238/2026; a PGFN regulamenta). Antes de emitir parcela de 2027 em diante, conferir se o parcelamento foi extinto pela remissão.
>
> Base: `references/legislacao-vigente.md` desta skill.

> **Como a IA ajuda neste POP:** a IA confere se a parcela ainda existe depois da remissão da LC 238/2026 e se há parcela anterior em atraso, deixa o checklist para a contadora emitir o DAS da parcela logada e, depois, salva o PDF, atualiza a tabela de controle e escreve a mensagem ao cliente. Nunca pede senha do gov.br nem código de acesso; sem automação.

## Passo a passo (texto do POP da Day)

> **Objetivo:** emitir a guia (DAS) da parcela do mês do parcelamento do MEI e imprimir para pagar ou pagar online.

### Informações do processo

- **Processo:** emissão da guia (DAS) de parcelamento do MEI
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Por demanda
- **Quando usar:** sempre que precisar emitir o DAS da parcela de um parcelamento do MEI de um cliente. Os POPs de origem trazem três caminhos: pelo e-CAC com o certificado digital do escritório (1), pelo e-CAC com CPF e senha do [Gov.br](http://Gov.br) (2) e pelo Portal do Simples Nacional com código de acesso (3).
- **Sistemas e portais:** e-CAC (Receita Federal), com login [Gov.br](http://Gov.br) por certificado digital do escritório ou por CPF e senha; Portal do Simples Nacional (serviços com código de acesso)
- **Fonte:** DOC - POP PARCELAMENTO MEI.docx (caminho 1, versão mais recente) e PDF - POP TIRAR PARCELAMENTO DO MEI.pdf (caminho 3, versão mais antiga) · Contabilidade Estruturada, Aula 15 (Fiscal parte 4); DOC - POP PARA EMISSÃO DE PARCELAMENTO DE MEI.docx (caminho 2) · Contabilidade Estruturada, Aula 10 (Societário)

---

### 1. Pelo e-CAC com o certificado digital do escritório

1. Entrar no link [https://cav.receita.fazenda.gov.br/autenticacao/login](https://cav.receita.fazenda.gov.br/autenticacao/login)
2. Clicar em **Entrar com** [**gov.br**](http://gov.br); em outras opções de identificação, selecionar **Seu certificado digital** e, em seguida, escolher o certificado do escritório (no documento, o da Soluconte).
   - Na janela **Selecionar um certificado**, escolher o certificado na lista e clicar em **OK**.
3. Clicar em **Alterar perfil de acesso**, digitar o CNPJ em **Procurador de pessoa jurídica – CNPJ** e clicar em **Alterar**.
   - A janela **Alterar perfil de acesso** também tem a opção **Procurador de pessoa física - CPF**.
4. Seguir o caminho **Simples Nacional** → **Parcelamento (Simples e Simei)** → **Parcelamento - Microempreendedor Individual**.
   - O documento traz o link direto do serviço: [https://cav.receita.fazenda.gov.br/ecac/Aplicacao.aspx?id=188&origem=menu](https://cav.receita.fazenda.gov.br/ecac/Aplicacao.aspx?id=188&origem=menu)
5. Clicar em **Emissão de Parcela** (as outras opções do menu são Pedido de Parcelamento, Consulta Pedidos de Parcelamento e Desistência do Parcelamento).
6. Na janela **Emissão de Parcela**, marcar **Sou humano** e clicar em **Continuar**.
7. Em **Parcelas disponíveis para impressão**, conferir a parcela e o valor e clicar em **Continuar**.
   - A tela tem a opção **Antecipar parcelas?** e avisa: "Selecione 'continuar' para emitir os documentos de arrecadação das parcelas exibidas".
8. Na coluna **DAS**, clicar em **Imprimir** (a outra opção é **Pagar Online**).
9. O arquivo é baixado na pasta de downloads e também abre em PDF (Adobe).
10. Criar a pasta e salvar o arquivo como "PARC.MEI competência que está tirando e nome do cliente". \[A VALIDAR: o exemplo do documento é "PARC.SIMPLES NACIONAL 062025 NOME DO CLIENTE", com o prefixo do Simples Nacional\]
11. Salvar o arquivo na pasta Fiscal → Parcelamentos → Ano vigente → Competência vigente → MEI.

---

### 2. Pelo e-CAC com CPF e senha

1. Acessar o portal do e-CAC pelo site [https://cav.receita.fazenda.gov.br/ecac/](https://cav.receita.fazenda.gov.br/ecac/)
   - O print mostra a busca "e cac" no Google e o resultado **Portal e-CAC**.
2. Clicar em **Entrar com** [**gov.br**](http://gov.br) (quadro **Acesso GOVBR**).
3. Informar o **CPF** e clicar em **Continuar**; depois, digitar a **Senha** e clicar em **Entrar**.
   - Nos prints, o login é feito com o CPF e a senha [Gov.br](http://Gov.br) do próprio titular do MEI: no alto do e-CAC aparecem o titular do acesso e o CNPJ do qual ele é responsável legal.
4. Clicar em **Pagamentos e Parcelamentos**.
5. No bloco **Parcelamentos do MEI**, clicar em **Parcelamento - Microempreendedor Individual**.
   - O bloco também traz Parcelamento Especial - Microempreendedor Individual, Parcelar dívidas do MEI pela LC 193/2022 (RELP) e Programa Especial de Regularização Tributária - PERT-MEI.
6. Clicar em **Emissão de Parcela**.
   - A tela **Parcelamento do MEI** mostra os dados do contribuinte (nome empresarial e CNPJ) e as opções Pedido de Parcelamento, Emissão de Parcela, Consulta Pedidos de Parcelamento, Desistência do Parcelamento e Débito Automático.
7. Clicar em **Continuar**.
   - Em **Parcelas disponíveis para impressão**, a tela mostra parcela, data do pedido, vencimento e valor. No exemplo, a primeira parcela ainda não venceu, e o portal avisa: "Mensalmente, após a confirmação do pagamento da primeira parcela, estarão disponíveis os documentos para pagamento das demais."
8. Clicar em **Imprimir** (coluna **DAS**; a outra opção é **Pagar Online**).

---

### 3. Pelo Portal do Simples Nacional com código de acesso

1. Entrar no link [http://www8.receita.fazenda.gov.br/SimplesNacional/Servicos/Grupo.aspx?grp=t&area=2](http://www8.receita.fazenda.gov.br/SimplesNacional/Servicos/Grupo.aspx?grp=t&area=2)
2. Em **Parcelamento** → **Serviços Disponíveis**, clicar em **Parcelamento - Microempreendedor Individual**.
   - Cada serviço da lista tem as colunas **Código de Acesso** e **Certificado Digital** (CPF - CNPJ); no POP, a tela seguinte é a do código de acesso.
   - A lista também traz Programa de Reescalonamento do Pagamento de Débitos - RELP-MEI, Programa Especial de Regularização Tributária - PERT-MEI e Parcelamento Especial - Microempreendedor Individual.
3. Colocar os dados pedidos: **Número do CNPJ**, **Número do CPF do Responsável**, **Código de Acesso** e os caracteres da imagem; clicar em **Continuar**.
   - A tela avisa: "Caso você não tenha Código de Acesso ou precise alterá-lo, Clique Aqui".
4. Na pergunta sobre mensagens não lidas no Domicílio Tributário Eletrônico do Simples Nacional ("Deseja lê-la(s) agora?"), clicar em **Não**.
5. Clicar em **Emissão de Parcela**.
6. Escolher a parcela do respectivo mês em **Parcelas disponíveis para impressão**.
7. Clicar em **Continuar** e em **Imprimir**.
8. Salvar no computador e imprimir para pagar, ou selecionar a opção **Pagar Online**.

---

> **Critério de conclusão:** o DAS da parcela do mês foi impresso para pagamento (ou pago pela opção Pagar Online) e, no caminho 1, salvo na pasta Fiscal → Parcelamentos → Ano vigente → Competência vigente → MEI.

### Versão em PDF

(anexo no Notion)

(anexo no Notion)

(anexo no Notion)

> **Controle:** Revisar: exemplo do nome do arquivo usa o prefixo do Simples · dados reais tarjados nos PDFs · Aula 10 (Societário); mais duas versões na Aula 15 (Fiscal parte 4)
