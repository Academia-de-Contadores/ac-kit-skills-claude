---
codigo: FIS-63
titulo: "POP | Emissão de notas fiscais no Portal Nacional da NFS-e"
departamento: Fiscal
skill_executora: ac-notas-fiscais
nivel: E3
onda: 1
fonte_notion: 6945eecff0088237b247014d32d681f7
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "a cada nota fiscal de serviço emitida pelo Portal Nacional e quando for preciso cancelar ou substituir uma nota"
  aplica_a:
    periodicidade: mensal
    meses: []
    dia_limite: null
    regimes: [simples, presumido, real]
    condicoes: [emite_nfse]
  entradas:
    - documento: "pedido do mês: notas a emitir (modelo FIS-55, planilha ou e-mail) com tomador, serviço, valor, local da prestação e descontos"
      origem: cliente
      formato: "planilha ou texto; a skill grava em pedido.json"
      obrigatorio: true
      muda_resultado: true
    - documento: "ficha do cliente: CNPJ, município da sede, regime, código de tributação nacional e NBS por serviço, alíquota do Simples do mês e retenções por tomador"
      origem: escritorio
      formato: "json (modelo em modelos/ficha-cliente.exemplo.json da ac-notas-fiscais)"
      obrigatorio: true
      muda_resultado: true
    - documento: "lote do mês anterior do mesmo cliente (histórico para comparar valor, tomador e retenção)"
      origem: escritorio
      formato: "json (lote.json do pacote anterior)"
      obrigatorio: false
      muda_resultado: false
    - documento: "contrato ou pedido do tomador quando houver retenção de ISS, INSS ou IR"
      origem: cliente
      formato: pdf
      obrigatorio: false
      muda_resultado: true
    - documento: "para cancelar ou substituir: número da nota, competência da nota e motivo"
      origem: cliente
      formato: texto
      obrigatorio: false
      muda_resultado: true
  entrevista:
    - "emitir, cancelar ou substituir?"
    - "algum serviço foi prestado fora do município da sede ou para tomador que retém tributo?"
    - "o cancelamento ou a substituição cai em competência já apurada?"
  pare_se:
    - "faltar código de tributação nacional, NBS ou alíquota do Simples na ficha (a nota fica fora do lote)"
    - "serviço prestado fora do município da sede sem decisão da contadora sobre retenção de ISS"
    - "exportação, imunidade ou não incidência do ISSQN"
    - "cancelamento ou substituição de nota de competência já apurada (avisar o escritório)"
    - "cliente MEI (usar FIS-59) ou portal que não é o Emissor Nacional"
    - "captcha, dois fatores, login, certificado, erro de validação, aviso do portal ou tela diferente da receita: parar e chamar a contadora"
    - "resumo da tela diferente da linha aprovada (montar_lote.py conferir-tela devolve DIVERGE): não clicar em Emitir"
    - "XML baixado diferente do lote (ler_nfse_nacional.py conferir devolve DIVERGE): chamar a contadora antes de passar para a apuração"
    - "procuração ou autorização de acesso no e-CAC: fora de qualquer automação (IN RFB 2.320/2026, art. 13)"
  fontes:
    - id: "fiscal:FIS-KB-007"
      sustenta: "XSD oficiais v1.01 (produção e produção restrita com a NT 009): tags e namespace lidos por ler_nfse_nacional.py; cronograma da NT 009"
      vigencia: "XSD de 09/02/2026; NT 009 em produção em 07/12/2026"
    - id: "fiscal:FIS-KB-020"
      sustenta: "APIs oficiais da NFS-e (Sefin Nacional e ADN): caminho por API com certificado, para depois do piloto"
    - id: "fiscal:FIS-KB-024"
      sustenta: "municípios aderentes ao Emissor Nacional: Curitiba e São José dos Pinhais aderentes (não prova obrigatoriedade)"
      vigencia: "planilha de 24/11/2026"
    - id: "fiscal:FIS-KB-025"
      sustenta: "Anexo VIII: correlação item da LC 116 x NBS, usada para conferir o NBS da ficha (não rejeita nota)"
      vigencia: "v1.02.00 de 26/10/2026"
    - id: "softwares:NFSE-02"
      sustenta: "Emissor Nacional Web: acesso por usuário e senha, certificado ou gov.br"
    - id: "softwares:NFSE-04"
      sustenta: "serviço gov.br Emitir NFS-e Padrão Nacional: etapas da emissão web e credenciamento para API"
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026, art. 13: automação vedada no sistema de autorizações de acesso (procurações); não alcança a emissão no Emissor Nacional"
      vigencia: "vigente desde 09/04/2026"
    - id: "softwares:ECAC-06"
      sustenta: "Termo de Uso da RFB, item 7.2.2 (ferramentas automáticas sem autorização expressa da RFB; sanção prevista: bloqueio do acesso)"
      vigencia: "versão no ar em 30/11/2026 (página atualizada em 11/06/2026)"
      observacao: "automação pelo navegador no Emissor Nacional: decisão da AC de 30/11/2026, ciente do item 7.2.2"
    - id: "fiscal:FIS-KB-150"
      sustenta: "termos de uso do Emissor Nacional: sem termo próprio; a base trata o 7.2.2 da RFB como aplicável; caminho oficial para software é a API"
      vigencia: "páginas conferidas em 30/11/2026"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/montar_lote.py"
    dados: []
    descricao: "montar_lote.py monta o lote (pronta, pergunta ou fora) a partir da ficha do cliente e do pedido, guarda o ok da contadora, gera o quadro campo a campo de cada nota aprovada, confere o resumo da tela antes de Emitir e registra a nota lendo número e chave do XML; ler_nfse_nacional.py confere o XML baixado com o lote. Nenhum imposto é calculado e nenhuma classificação é escolhida pela skill"
  meio:
    tipo: receita_portal
    caminho: "portais/emissor-nacional.md"
  preparo:
    - item: navegador
      para: "emitir as notas no Emissor Nacional pelo navegador da contadora (navegador integrado do app ou Claude in Chrome)"
    - item: certificado_login
      para: "entrar no Emissor Nacional com o e-CNPJ do cliente (ou usuário e senha, ou gov.br) e deixar a tela Acesso Rápido aberta"
    - item: pasta_escritorio
      para: "guardar lote, roteiro, conferências, XML e DANFS-e em Clientes/<cliente>/<AAAA-MM>/FIS-63/"
    - item: pasta_downloads
      para: "pegar o XML e o DANFS-e de cada nota baixados do Emissor Nacional"
    - item: dado
      para: "ficha do cliente para notas: código de tributação nacional e NBS por serviço, alíquota do Simples do mês e retenções por tomador"
      modelo: "modelos/ficha-cliente.exemplo.json"
    - item: dado
      para: "pedido do mês: notas a emitir, cancelar ou substituir, com tomador, serviço, valor e local da prestação"
      modelo: "modelos/pedido-notas-do-mes.exemplo.csv"
  entrega: "lote.json do mês para o ok da contadora (uma linha por nota: tomador, serviço, código de tributação, NBS, local da prestação, valor, desconto, retenção e alíquota, com o estado e o motivo de cada linha); depois do ok, as notas emitidas pela IA no navegador da contadora, com XML, DANFS-e, a conferência do resumo da tela e a conferência XML x lote; roteiro.md campo a campo como modo manual de reserva"
  ato_externo: true
  gate_humano: "a contadora aprova o lote (ou nota a nota) antes de qualquer emissão; a IA confere o resumo da tela com a linha aprovada antes de clicar em Emitir; cancelar ou substituir: uma nota por vez, com ok próprio"
  evidencia:
    - "conferência do resumo da tela (montar_lote.py conferir-tela OK) antes de cada Emitir"
    - "XML e DANFS-e de cada NFS-e baixados do Emissor Nacional e salvos no pacote do mês"
    - "número e chave da nota lidos do XML (montar_lote.py registrar --xml) e registrados no lote"
    - "valor do XML igual ao da linha aprovada no lote (ler_nfse_nacional.py conferir sem DIVERGE)"
  reverificar_em: "2026-12-07"
  casos_de_borda:
    - "tomador no exterior"
    - "tomador não informado (pessoa física sem CPF)"
    - "serviço com retenção de ISS em outro município"
    - "substituição em vez de cancelamento"
    - "data de competência da nota caindo no mês seguinte ao do serviço"
    - "novo leiaute da NT 009 a partir de 07/12/2026 (CNPJ alfanumérico; refazer o roteiro de telas)"
    - "emissão por API com certificado (Sefin Nacional): fase futura, só com ok da AC"
    - "grupos de IBS e CBS na NFS-e do Simples a partir de 01/01/2027"
  caso_teste: "evaluations/casos-teste.md"
  passa_para: "apuração do mês na ac-fiscal com o XML das notas emitidas"
  executora: ac-notas-fiscais
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, meio, preparo, entrega, evidencia, casos_de_borda, passa_para]
---

# FIS-63 · POP | Emissão de notas fiscais no Portal Nacional da NFS-e

> **Atualização de legislação (30/11/2026)**
>
> - Desde **01/11/2026** ME e EPP do Simples emitem NFS-e só pelo Emissor Nacional (Res. CGSN 191/2026).
> - Grupos de **IBS/CBS na NFS-e** (Ato Conjunto RFB/CGIBS nº 7, DOU 13/11/2026): regime normal, serviços do ISS desde 01/10/2026; bens imateriais, condomínio, locações e demais serviços em **01/01/2027**; **Simples Nacional em 01/01/2027**; plataformas digitais e subitens 1.03, 1.05, 1.09 e 16.01 em 01/03/2027. Até 31/12/2026 a falta do grupo não rejeita a nota.
> - Novo leiaute (NT SE/CGNFS-e 009 v1.01): Releases 1 a 3 em produção em **07/12/2026** e Release 4 em **24/12/2026** (cronograma oficial de 27/11/2026; `fiscal:FIS-KB-007`). A tela pode mudar: refazer o roteiro de telas antes da primeira emissão depois de 07/12/2026.
> - **Como a IA ajuda neste POP:** monta o lote para o ok da contadora, emite nota a nota no Emissor Nacional pelo navegador dela (navegador integrado do app Claude ou Claude in Chrome, com o login dela), confere o resumo da tela antes de clicar em Emitir e depois confere o XML baixado contra o lote. Automação pelo navegador: decisão da AC de 30/11/2026, ciente do Termo de Uso da RFB, item 7.2.2 (`softwares:ECAC-06`, `fiscal:FIS-KB-150`; sanção prevista: bloqueio do acesso). Procurações e autorizações de acesso no e-CAC ficam fora de qualquer automação (IN RFB 2.320/2026, art. 13). Modo manual de reserva: o roteiro campo a campo (`montar_lote.py roteiro`). Emissão por API com certificado: fase futura, com ok da AC.
> - **NBS:** é informado junto com o indicador de operação (cIndOp) e o cClassTrib no layout da reforma. Quem escolhe NBS, cIndOp e cClassTrib é a contadora. A frase antiga "a partir de 2026 será obrigatório" foi ajustada abaixo.
>
> Base: `references/legislacao-vigente.md` desta skill.

## Passo a passo (texto do POP da Day)

> **Objetivo:** emitir a nota fiscal de serviço (NFS-e) no Emissor Nacional do Portal Nacional da NFS-e e saber cancelar ou substituir uma nota emitida.

### Informações do processo

- **Processo:** Emissão, cancelamento e substituição de NFS-e no Emissor Nacional (Portal Nacional da NFS-e)
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Por demanda
- **Quando usar:** a cada nota fiscal de serviço emitida pelo Portal Nacional e quando for preciso cancelar ou substituir uma nota
- **Sistemas e portais:** Emissor Nacional da NFS-e ([nfse.gov.br](http://nfse.gov.br)), com usuário e senha ou certificado digital (e-CNPJ)
- **Fonte:** PDF - EMISSÃO DE NOTAS FISCAIS PORTAL NACIONAL.pdf · Contabilidade Estruturada, Aula 15 (Fiscal parte 4)

---

### 1. Emissão da nota

1. Acessar o link [https://www.nfse.gov.br/EmissorNacional/Login?ReturnUrl=%2fEmissorNacional](https://www.nfse.gov.br/EmissorNacional/Login?ReturnUrl=%2fEmissorNacional).
2. Acessar com usuário e senha: preencher seu CNPJ e sua senha em **Acesso com usuário/senha** → **Entrar**, ou acessar via certificado digital (e-CNPJ) em **Acesso com certificado digital**.
3. Clicar em **Nova NFS-e** no quadro **Acesso Rápido** (primeiro ícone, destacado no print).
4. Selecionar em **Data de Competência** a data em que está emitindo a nota (no dia atual).
5. Conferir os seus dados em **Emitente da NFS-e**: eles vão puxar automaticamente, mas sempre conferir.
   - O quadro mostra “Você irá emitir esta NFS-e como?” (Prestador, Tomador ou Intermediário), **Município**, **CNPJ**, **Razão Social** e **Opção no Simples Nacional**.
6. Preencher o campo de regime de apuração (**Regime de Apuração dos Tributos no Simples Nacional**) com a primeira opção (pelo Simples Nacional).
   - No print, a **Opção no Simples Nacional** é “Optante - Microempresa ou Empresa de Pequeno Porte (ME/EPP)” e o regime escolhido é “Regime de apuração dos tributos federais e municipal pelo Simples Nacional”.
   - Caso não seja desse regime, ele irá deixar como NÃO OPTANTE automaticamente.
7. Preencher os dados do tomador (quem recebe o serviço) em **Tomador do serviço**.
   - Caso não queira informar o tomador, preencher a opção **Tomador não informado**.
8. Preencher a opção **Intermediário não informado** em **Intermediário do serviço**.
9. Selecionar o município em **Local da prestação do serviço** (**País** e **Município**).
   - Local da Prestação de Serviço é o local onde o serviço foi efetivamente executado. É importante lembrar que alguns serviços estão sujeitos à retenção de ISS, cujo recolhimento do tributo deve ocorrer no município onde o serviço foi prestado. Para isso, é necessária a análise da legislação municipal e do tipo de serviço realizado. Quando o serviço for prestado no mesmo município da sede da empresa, não haverá retenção de ISS.
10. Selecionar o serviço prestado em **Código de Tributação Nacional**, ou clicar na estrelinha caso suas atividades estejam salvas.
    - No print, foi usada uma atividade mais genérica, só como exemplo.
11. Preencher como **Não** a opção “O serviço prestado é um caso de: exportação, imunidade ou não incidência do ISSQN?”.
12. Colocar a descrição do seu serviço prestado em **Descrição do Serviço**.
13. Rolar até o final e ir para o próximo passo.
14. Preencher o valor do serviço prestado em **Valores do serviço prestado** → **Valor do serviço prestado**.
15. Informar, na aba de tributação, o valor do serviço, possíveis descontos e retenções tributárias, se tiver.
    - O print mostra **Valores do serviço prestado** (valor do serviço, valor recebido pelo intermediário, desconto incondicionado e desconto condicionado) e **Tributação municipal** (tributação do ISSQN sobre o serviço prestado, regime especial de tributação e as perguntas sobre exigibilidade suspensa, retenção do ISSQN pelo tomador ou intermediário e benefício municipal, todas com “Não” no exemplo).
16. Marcar **Informar alíquota do Simples Nacional** em **Valor aproximado dos tributos** e utilizar a alíquota de ISS no campo **Alíquota no Simples Nacional**.
17. Ver o resumo da nota e emitir em **Emitir NFS-e**.

---

### 2. Cancelamento e substituição de notas

1. Clicar na nota, na listagem de notas emitidas, para ver as opções.
   - O menu da nota tem **Visualizar**, **Substituir**, **Cancelar NFS-e**, **Download XML** e **Download DANFS-e**.

---

### Pontos de atenção

- Campo NBS: informar junto com o indicador de operação e o cClassTrib do layout da reforma; quem escolhe é a contadora (atualizado em 30/11/2026; o original dizia "a partir de 2026 será obrigatório").
- As notas devem ser canceladas dentro do mês. Notas canceladas na competência seguinte à emissão devem ser comunicadas ao escritório, devido à apuração dos tributos.

> **Critério de conclusão:** a NFS-e foi emitida em Emitir NFS-e, depois do resumo da nota.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · Aula 15 (Fiscal parte 4) · cita regra de 2026 (campo NBS); conferir as regras atuais
