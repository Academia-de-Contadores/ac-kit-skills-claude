---
codigo: FIS-36
titulo: "POP | Simples Nacional com movimento"
departamento: Fiscal
skill_executora: ac-integra-contador
nivel: A
onda: 1
fonte_notion: be25eecff008836a94c2813973062df6
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "todo mês, na apuração do Simples Nacional da empresa que teve notas de serviço na competência"
  aplica_a:
    periodicidade: mensal
    meses: []
    dia_limite: null
    regimes: [simples]
    condicoes: []
  entradas:
    - documento: "competência (mês e ano)"
      origem: contadora
      formato: AAAA-MM
      obrigatorio: true
      muda_resultado: true
    - documento: "XML das notas de serviço do mês exportado do ISS (São José dos Pinhais ou Curitiba) em Exportar RPS/XML"
      origem: portal
      formato: "XML exportado do ISS ou do Emissor Nacional"
      obrigatorio: true
      muda_resultado: true
    - documento: "confirmação do cliente de que não há notas de mercadoria ou outras receitas no mês"
      origem: cliente
      formato: "confirmação escrita (MD ou mensagem)"
      obrigatorio: true
      muda_resultado: true
    - documento: "relatório de Fator R, folha dos últimos 12 meses, se a empresa tem Fator R"
      origem: sistema
      formato: "resultado do fator_r.py (FIS-32)"
      obrigatorio: false
      muda_resultado: true
    - documento: "contadora logada no ISS, no Domínio e no e-CAC"
      origem: contadora
      formato: "sessão aberta pela contadora"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "qual a competência?"
    - "há notas canceladas ou substituídas no mês?"
    - "o cliente teve receita de mercadoria, exportação ou retenção de ISS?"
    - "a empresa está sujeita ao Fator R?"
    - "o município é SJP ou Curitiba?"
  pare_se:
    - "o XML do ISS não bate com o faturamento informado pelo cliente"
    - "a receita acumulada chega perto do sublimite ou do limite do Simples"
    - "o valor da apuração no Domínio diverge da expectativa"
    - "há nota fora do mês de competência"
    - "qualquer transmissão no PGDAS ou entrada no e-CAC (a contadora logada faz; nunca automatizar)"
  fontes:
    - id: "fiscal:FIS-KB-001"
      sustenta: "LC 123/2006: regras do Simples Nacional e do MEI que este POP aplica"
      vigencia: "compilada, em vigor"
    - id: "fiscal:FIS-KB-002"
      sustenta: "Resolução CGSN 140/2018: regulamento do Simples Nacional (apuração, declaração, parcelamento)"
      vigencia: multivigente
    - id: "fiscal:FIS-KB-003"
      sustenta: "manuais oficiais do PGDAS-D, do PGMEI e dos parcelamentos do Simples, que descrevem as telas que a contadora usa"
    - id: "fiscal:FIS-KB-004"
      sustenta: "Perguntão do Simples Nacional e do MEI: interpretação oficial das regras do regime"
      observacao: "o Perguntão do MEI está desatualizado frente à LC 238/2026"
    - id: "fiscal:FIS-KB-011"
      sustenta: "Agenda Tributária da RFB: vencimento de cada tributo federal no mês, conferido antes de marcar a data na guia"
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
    script: "scripts/fator_r.py"
    dados:
      - "dados/simples-fator-r-2026.json"
    descricao: "Fator r e anexo conferidos pelo FIS-32 (fator_r.py); o valor do DAS vem do Domínio ou do PGDAS-D (tabelas dos Anexos fora da base)"
  meio:
    tipo: checklist
    caminho: "checklists/FIS-36.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar a planilha de apuração, a declaração e o recibo em Clientes/<cliente>/<AAAA-MM>/FIS-36/"
    - item: cadastro_cliente
      para: "ler regime, anexos, Fator r e município do ISS"
    - item: dominio_aberto
      para: "conferir a apuração do Simples da competência no Domínio"
    - item: dado
      para: "XML das notas de serviço do mês"
      como_obter: "a contadora exporta em Exportar RPS/XML no ISS do município ou baixa do Emissor Nacional"
    - item: dado
      para: "confirmação do cliente de que não houve outra receita no mês"
      modelo: "modelos/FIS-36-confirmacao-receitas.exemplo.md"
  entrega: "apuração do mês conferida e pronta para transmitir: planilha com número e valor das notas, receita bruta do período, RBT12, anexo, Fator r quando houver, valor a recolher e vencimento, mais o rascunho da mensagem ao cliente com a guia; a transmissão no PGDAS e o envio ao cliente só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora confere o quadro preparado, entra no sistema da Receita com o login dela e transmite ou emite ela mesma; a IA não entra no sistema"
  evidencia:
    - "declaração e recibo do PGDAS-D em PDF salvos no portal do cliente e no Drive, mais o relatório de serviços do Domínio"
  reverificar_em: null
  casos_de_borda:
    - "mês com nota cancelada"
    - "nota de serviço com ISS retido (não entra na guia)"
    - "empresa com atividade de dois anexos"
    - "retificação de mês já declarado"
    - "mudança de município ou de código de serviço"
  caso_teste: "evaluations/casos/FIS-36.md"
  passa_para: "FIS-32 (se a empresa tem Fator R, fazer antes da apuração); FIS-37 se não houver receita no mês"
  executora: ac-integra-contador
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, gate_humano, evidencia, casos_de_borda, caso_teste, passa_para]
---

# FIS-36 · POP | Simples Nacional com movimento

> **Como a IA ajuda neste POP:** a IA soma as notas do XML, confere com a confirmação do cliente e com a apuração do Domínio, usa o Fator r do FIS-32 e monta a planilha da apuração com o rascunho da mensagem. A transmissão no PGDAS-D e a guia ficam com a contadora logada, sem automação; a API do Integra Contador só com o ok da AC.

## Passo a passo (texto do POP da Day)

> **Objetivo:** apurar o Simples Nacional da empresa com movimento no mês: exportar o XML das notas de serviço no ISS da prefeitura, importar no Domínio, processar a apuração, emitir a guia do PGDAS e guardar a declaração e o recibo.

### Informações do processo

- **Processo:** Apuração mensal do Simples Nacional de empresa com movimento
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Mensal
- **Quando usar:** todo mês, na apuração do Simples Nacional da empresa que teve notas de serviço na competência
- **Sistemas e portais:** ISS da Prefeitura de São José dos Pinhais ou de Curitiba, Domínio Web, e-CAC (PGDAS), portal do cliente e Drive
- **Fonte:** PDF - POP MANUAL SIMPLES NACIONAL COM MOVIMENTO.pdf · Contabilidade Estruturada, Aula 14 (Fiscal parte 3); POP\_SIMPLES\_COM\_MOVIMENTO.pdf · POP do Fiscal que já estava no Notion

---

### Passo a passo

1. Acessar o ISS de São José dos Pinhais (SJP) ou de Curitiba.
2. Preencher a competência desejada em **Competência atual** (**Mês** e **Ano**) → **Alterar**.
3. Selecionar **Web Service** → **Exportar RPS/XML**.
4. Preencher o **Período de competência** (de … até …) na tela **Exportar NFS-e/XML** → **Buscar Notas/XML**.
   - No exemplo, o campo **Nota fiscal** (de … até …) fica em branco.
5. Baixar o arquivo gerado, que aparece no quadro **Arquivo gerado**.
6. Acessar o link [https://www.dominioweb.com.br](https://www.dominioweb.com.br).
7. Entrar com o módulo Fiscal.
8. Selecionar a empresa desejada na janela **Troca de empresas**.
   - A busca é por **Código** ou por **Apelido**; em **Empresas**, ficam marcadas as opções **Só deste módulo** e **Ocultar inativas**.
9. Importar o XML: **Utilitários** → **Importação** → **Importação padrão** → **NFS-e e XML** → **...** → **...** → procurar a pasta do download com o XML exportado.
10. Apurar: **Movimentos** → **Apuração**.
11. Escolher a competência desejada em **Período** (**Inicial** e **Final**) → **Processa período**.
12. Verificar os valores e emitir a guia do PGDAS.
13. Clicar em **Relatórios** → **Acompanhamento** → **Serviços** → **OK**.
14. Entrar no e-CAC e pegar a declaração e o recibo do PGDAS.
15. Colocar no portal do cliente e no Drive.

---

> **Critério de conclusão:** a declaração e o recibo do PGDAS foram pegos no e-CAC e colocados no portal do cliente e no Drive.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · Aula 14 (Fiscal parte 3)
