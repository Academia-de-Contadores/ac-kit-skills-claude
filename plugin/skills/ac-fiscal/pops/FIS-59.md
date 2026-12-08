---
codigo: FIS-59
titulo: "POP | Emissão de NFS-e do MEI"
departamento: Fiscal
skill_executora: ac-notas-fiscais
nivel: E3
onda: 1
fonte_notion: ee65eecff00883118e6a013eb98c1554
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "a cada nota fiscal de serviço que o MEI precisar emitir"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: [mei]
    condicoes: [emite_nfse]
  entradas:
    - documento: "pedido da nota: tomador (CPF ou CNPJ e nome), serviço, descrição, valor, data e local da prestação"
      origem: cliente
      formato: "csv do modelo modelos/pedido-nota-mei.exemplo.csv da ac-notas-fiscais (ou pedido-mei.json)"
      obrigatorio: true
      muda_resultado: true
    - documento: "cadastro do MEI: CNPJ, município, razão social e serviços com código de tributação nacional e NBS"
      origem: escritorio
      formato: "cliente.json"
      obrigatorio: true
      muda_resultado: true
    - documento: "faturamento do ano até a nota, por mês"
      origem: escritorio
      formato: "csv com competencia e valor (modelo modelos/faturamento-mei.exemplo.csv; controle do FIS-03)"
      obrigatorio: true
      muda_resultado: true
    - documento: "MEI ou contadora logada no Emissor Nacional (gov.br, senha ou certificado; quem digita é ela)"
      origem: contadora
      formato: "sessão no navegador da contadora"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "qual o serviço, o valor e quem é o tomador?"
    - "o serviço foi prestado em outro município?"
    - "é caso de exportação, imunidade ou não incidência?"
  pare_se:
    - "o faturamento do ano mais esta nota passa do teto do MEI do ano da nota (nota_mei.py devolve fora: alerta de desenquadramento)"
    - "não há teto do MEI para o ano da nota em dados/teto-mei-2026.json"
    - "o serviço não está no cadastro ou falta código de tributação nacional"
    - "exportação, imunidade ou não incidência (a contadora decide)"
    - "tomador sem CPF ou CNPJ ou serviço em outro município (pergunta para a contadora)"
    - "a opção no Simples não aparecer como MEI na tela (seguir o FIS-63 com a contadora)"
    - "captcha, código do gov.br, login, erro, aviso do portal ou tela diferente da receita"
    - "resumo da tela ou XML diferente do rascunho aprovado"
  fontes:
    - id: "fiscal:FIS-KB-001"
      sustenta: "LC 123/2006, art. 18-A, §§ 1º e 2º: teto do MEI de R$ 81.000,00 e R$ 6.750,00 por mês no ano de início (2026)"
      vigencia: "até 31/12/2026"
      observacao: "número de 2026 conforme a redação da LC 155/2016; a compilação da base não foi relida para ele (ver dados/teto-mei-2026.json)"
    - id: "fiscal:FIS-KB-005"
      sustenta: "LC 238/2026: teto do MEI de R$ 110.000,00 em 2027 e R$ 140.000,00 a partir de 2028"
      vigencia: "publicada em 21/10/2026"
    - id: "fiscal:FIS-KB-009"
      sustenta: "lista do código de tributação nacional de 6 dígitos (ex.: 060101 para o item 6.01)"
    - id: "fiscal:FIS-KB-007"
      sustenta: "XSD oficiais da NFS-e: tags lidas por ler_nfse_nacional.py na conferência do XML; cronograma da NT 009"
      vigencia: "NT 009 em produção em 07/12/2026"
    - id: "softwares:NFSE-02"
      sustenta: "Emissor Nacional Web: acesso por gov.br, usuário e senha ou certificado"
    - id: "softwares:ECAC-06"
      sustenta: "Termo de Uso da RFB, item 7.2.2 (ferramentas automáticas; sanção prevista: bloqueio do acesso)"
      observacao: "automação pelo navegador no Emissor Nacional: decisão da AC de 30/11/2026, ciente do item 7.2.2"
    - id: "fiscal:FIS-KB-150"
      sustenta: "termos de uso do Emissor Nacional: sem termo próprio; a base trata o 7.2.2 da RFB como aplicável"
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026, art. 13: procuração e autorização de acesso fora de automação; não alcança a emissão"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/nota_mei.py"
    dados: ["dados/teto-mei-2026.json"]
    descricao: "nota_mei.py soma o faturamento do ano com a nota e compara com o teto do ano da nota (tabela datada), monta o rascunho com os dados do cadastro e do pedido e guarda o ok da contadora; ler_nfse_nacional.py confere o XML baixado com o rascunho"
  meio:
    tipo: receita_portal
    caminho: "portais/emissor-nacional-mei.md"
  preparo:
    - item: navegador
      para: "emitir a NFS-e do MEI no Emissor Nacional pelo navegador da contadora"
    - item: login_govbr
      para: "entrar no Emissor Nacional com a conta gov.br da MEI (ou da contadora com acesso) e deixar a tela Acesso Rápido aberta"
    - item: cadastro_cliente
      para: "pegar CNPJ, município e serviços da MEI com código de tributação nacional e NBS"
    - item: pasta_escritorio
      para: "guardar rascunho, XML, DANFS-e e conferência em Clientes/<cliente>/<AAAA-MM>/FIS-59/"
    - item: pasta_downloads
      para: "pegar o XML e o DANFS-e baixados do Emissor Nacional"
    - item: dado
      para: "pedido da nota: tomador, serviço, descrição, valor, data e local"
      modelo: "modelos/pedido-nota-mei.exemplo.csv"
    - item: dado
      para: "faturamento do ano da MEI até a nota, mês a mês (controle do FIS-03)"
      modelo: "modelos/faturamento-mei.exemplo.csv"
  entrega: "rascunho da NFS-e do MEI com a conferência do teto do ano, aprovado pela contadora; depois do ok, a nota emitida pela IA no navegador da contadora, com XML, DANFS-e e a conferência XML x rascunho"
  ato_externo: true
  gate_humano: "a contadora aprova o rascunho (nota_mei.py aprovar) antes da emissão; a IA confere o resumo da tela com o rascunho antes de clicar em Emitir NFS-e"
  evidencia:
    - "rascunho.json com o limite do ano e o ok da contadora"
    - "XML e DANFS-e da nota salvos na pasta do cliente"
    - "conferência do XML com o rascunho (ler_nfse_nacional.py conferir sem DIVERGE)"
  reverificar_em: "2026-12-07"
  casos_de_borda:
    - "tomador não identificado"
    - "tomador no exterior"
    - "nota de valor alto que ultrapassa o teto"
    - "MEI que começou a atividade no ano (teto proporcional)"
    - "nota de janeiro de 2027 (teto de R$ 110 mil)"
    - "cancelamento ou substituição"
    - "MEI de atividade de comércio (nota de mercadoria: FIS-60)"
  caso_teste: "evaluations/casos/FIS-59.md"
  passa_para: "FIS-03 (controle do limite e resumo mensal do MEI) e FIS-31 (DAS do mês)"
  executora: ac-notas-fiscais
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, meio, preparo, entrega, evidencia, casos_de_borda, passa_para]
---

# FIS-59 · POP | Emissão de NFS-e do MEI

> **Atualização de legislação (30/11/2026)**
>
> Teto do MEI: R$ 81 mil até 31/12/2026, **R$ 110 mil em 2027** e **R$ 140 mil em 2028** (LC 238/2026). O alerta de desenquadramento usa o teto do ano da nota. A NFS-e do MEI continua pelo Emissor Nacional.
>
> Base: `references/legislacao-vigente.md` desta skill.

> **Como a IA ajuda neste POP:** a IA monta o rascunho da nota com `nota_mei.py` e confere o teto do MEI do ano da nota; depois do ok da contadora, emite no Emissor Nacional pelo navegador dela (receita `portais/emissor-nacional-mei.md`) e confere o XML com o rascunho.

## Passo a passo (texto do POP da Day)

> **Objetivo:** emitir a nota fiscal de serviço (NFS-e) do MEI no Portal Contribuinte da NFS-e ([nfse.gov.br](http://nfse.gov.br)).

### Informações do processo

- **Processo:** Emissão da nota fiscal de serviço eletrônica (NFS-e) do MEI no portal nacional
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Por demanda
- **Quando usar:** a cada nota fiscal de serviço que o MEI precisar emitir
- **Sistemas e portais:** Portal Contribuinte da NFS-e ([nfse.gov.br](http://nfse.gov.br)), com acesso pelo [gov.br](http://gov.br)
- **Fonte:** PDF - POP EMISSÃO DE NFS E MEI.pdf · Contabilidade Estruturada, Aula 14 (Fiscal parte 3); cópias na Aula 15 (Fiscal parte 4) e na Aula 10 (Societário); POP\_EMISSO\_NFS\_MEI.pdf · POP do Fiscal que já estava no Notion

---

### Passo a passo

1. Acessar o link **NFS-e \| Portal Contribuinte** ([nfse.gov.br](http://nfse.gov.br)).
2. Acessar com o [gov.br](http://gov.br): em **Acesso via** [**gov.br**](http://gov.br), clicar em **Entrar com** [**gov.br**](http://gov.br) e preencher seu CPF e sua senha.
   - A tela **Portal de Gestão NFS-e - Contribuinte** também mostra as opções **Acesso com usuário/senha** e **Acesso com certificado digital**.
3. Clicar em **Nova NFS-e** no quadro **Acesso Rápido** (primeiro ícone, destacado no print).
4. Selecionar a data de hoje em **Data de Competência**.
5. Preencher você como **Prestador** na pergunta “Você irá emitir esta NFS-e como?”.
6. Conferir os seus dados.
   - O quadro mostra **Município**, **Inscrição Municipal**, **CNPJ**, **Razão Social** e **Opção no Simples Nacional** (no exemplo, “Optante - Microempreendedor Individual (MEI)”), com o botão **Exibir detalhes do emitente**.
7. Preencher os dados do tomador (quem recebe o serviço) em **Tomador do serviço**.
   - Caso não queira informar o tomador, preencher a opção de tomador não identificado (no print, **Tomador não informado**).
   - O quadro pede onde está localizado o estabelecimento/domicílio (Tomador não informado, Brasil ou Exterior), **CPF/CNPJ**, **Inscrição Municipal**, **Nome/Razão Social**, **Telefone** e **E-mail**, com a opção **Informar endereço**.
8. Preencher a opção **Intermediário não informado** em **Intermediário do serviço**.
9. Selecionar o seu município em **Local da prestação do serviço** (**País** e **Município**).
10. Selecionar o serviço prestado em **Código de Tributação Nacional**, ou clicar na estrelinha caso suas atividades estejam salvas.
11. Preencher como **Não** a opção “O serviço prestado é um caso de: exportação, imunidade ou não incidência do ISSQN?”.
    - No print, o campo **Descrição do Serviço** também aparece destacado.
12. Rolar até o final e ir para o próximo passo → **Avançar**.
13. Preencher o valor do serviço prestado em **Valores do serviço prestado** → **Valor do serviço prestado**.
14. Selecionar, no final da página, em **Valor aproximado dos tributos**, a opção “Não informar nenhum valor estimado para os Tributos (Decreto 8.264/2014)” → **Avançar**.
15. Conferir os dados da nota.
16. Emitir a NFS-e.

---

> **Critério de conclusão:** a NFS-e foi emitida depois da conferência dos dados da nota.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · Aula 14 (Fiscal parte 3); cópias na Aula 15 e na Aula 10 (Societário)
