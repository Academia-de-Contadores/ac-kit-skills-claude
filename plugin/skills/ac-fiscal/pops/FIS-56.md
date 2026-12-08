---
codigo: FIS-56
titulo: "POP | Download do XML das notas de serviço em Curitiba"
departamento: Fiscal
skill_executora: ac-notas-fiscais
nivel: E3
onda: 1
fonte_notion: af55eecff008836d8dca8150c8e19e6a
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "quando precisar do XML das NFS-e antigas, emitidas no portal do ISS de Curitiba antes da migração ao Emissor Nacional"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: [simples, presumido, real, imune_isenta]
    condicoes: [emite_nfse]
  entradas:
    - documento: "exercício e mês das notas pedidas, anteriores à migração"
      origem: contadora
      formato: "AAAA-MM"
      obrigatorio: true
      muda_resultado: true
    - documento: "CNPJ e inscrição municipal do cliente"
      origem: escritorio
      formato: "cadastro do cliente (cliente.json)"
      obrigatorio: true
      muda_resultado: false
    - documento: "contadora logada no portal do ISS de Curitiba (usuário, senha e caracteres de validação são dela)"
      origem: contadora
      formato: "sessão no navegador da contadora"
      obrigatorio: true
      muda_resultado: false
    - documento: "quantidade de notas esperada (relatório do portal ou informação do cliente)"
      origem: portal
      formato: "número ou relatório"
      obrigatorio: false
      muda_resultado: false
  entrevista:
    - "a competência é de antes ou depois da migração de Curitiba ao Emissor Nacional?"
    - "o XML é para apuração, retificação ou consulta?"
    - "o cliente sabe quantas notas emitiu no mês?"
  pare_se:
    - "a competência é recente e as notas saem pelo Emissor Nacional (usar FIS-63)"
    - "modo guiado: a IA não opera a tela até a Day confirmar o uso do portal (aviso do POP)"
    - "o portal pedir login ou caracteres de validação (a contadora faz)"
    - "tela, menu ou aviso diferente da receita (conferir na primeira execução)"
    - "o XML não abrir, vier sem notas ou sem o CNPJ do cliente (inventario_xml.py com pendência)"
    - "a quantidade de notas não bater com o relatório do portal"
  fontes:
    - id: "fiscal:FIS-KB-024"
      sustenta: "Curitiba aderente ao Emissor Nacional com convênio ativo (início de vigência 30/08/2023): notas novas saem pelo Emissor Nacional"
      vigencia: "planilha de 24/11/2026"
    - id: "comum:RFB-23"
      sustenta: "Res. CGSN 191/2026: o Simples emite NFS-e só pelo Emissor Nacional desde 01/11/2026"
      observacao: "a base registra o ato, mas o texto da 191 não foi lido; a Day confere o artigo no DOU"
    - id: "fiscal:FIS-KB-010"
      sustenta: "índice da legislação tributária de Curitiba, com as portarias da NFS-e Nacional (05 e 06/2026)"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/inventario_xml.py"
    dados: []
    descricao: "inventario_xml.py registra nome, tamanho e sha256 de cada XML baixado, se abre, quantos elementos de nota tem e se o CNPJ do cliente aparece; o leiaute municipal não está na base, então nenhum campo de nota é lido"
  meio:
    tipo: receita_portal
    caminho: "portais/curitiba-iss-xml.md"
  preparo:
    - item: navegador
      para: "acompanhar a tela do portal do ISS de Curitiba no navegador da contadora (modo guiado: ela clica)"
      obrigatorio: false
    - item: login_portal
      para: "entrar no portal do ISS de Curitiba com o usuário, a senha e os caracteres de validação da contadora"
    - item: cadastro_cliente
      para: "pegar o CNPJ e a inscrição municipal do cliente"
    - item: pasta_escritorio
      para: "guardar o XML e o inventário em Clientes/<cliente>/<AAAA-MM>/FIS-56/"
    - item: pasta_downloads
      para: "pegar o XML gerado pelo botão Gerar Arquivo XML"
    - item: dado
      para: "pedido: competência antiga das notas e quantidade que o cliente diz ter emitido"
      modelo: "modelos/pedido-xml.exemplo.csv"
  entrega: "XML das notas da competência pedida salvo na pasta do cliente, com o inventário (sha256, quantidade de notas, CNPJ encontrado) e a comparação com o relatório do portal"
  ato_externo: false
  gate_humano: "a contadora faz o login e clica no portal; a IA só guia e confere o arquivo"
  evidencia:
    - "XML salvo na pasta do cliente, com sha256 no inventario.json"
    - "relatório do portal com a quantidade de notas, quando gerado"
  reverificar_em: null
  casos_de_borda:
    - "notas canceladas ou substituídas no mês"
    - "competência dividida entre o portal antigo e o Emissor Nacional"
    - "mês sem notas"
    - "arquivo XML muito grande ou em ZIP"
  caso_teste: "evaluations/casos/FIS-56.md"
  passa_para: "FIS-64 ou FIS-65 (importação no Domínio) e a apuração do mês pedido; notas novas: FIS-63"
  executora: ac-notas-fiscais
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, meio, preparo, entrega, ato_externo, evidencia, casos_de_borda, passa_para]
---

# FIS-56 · POP | Download do XML das notas de serviço em Curitiba

> **Atualização de legislação (30/11/2026)**
>
> Curitiba migrou a emissão de NFS-e para o **Emissor Nacional** (escalonado de out/2025 a 01/01/2026), e o Simples emite só pelo Emissor Nacional desde 01/11/2026 (Res. CGSN 191/2026). O portal municipal fica para **consulta e download de notas antigas** e para o DAM. Para notas novas, baixar o XML pelo Emissor Nacional (FIS-63). **A executora não automatiza este portal até a Day confirmar o uso.**
>
> Base: `references/legislacao-vigente.md` desta skill.

> **Como a IA ajuda neste POP:** modo guiado: a contadora faz o login e clica no portal de Curitiba; a IA guia pela receita `portais/curitiba-iss-xml.md` e confere o arquivo baixado com `inventario_xml.py` (sha256, quantidade de notas, CNPJ). Só para notas antigas; nota nova sai pelo Emissor Nacional (FIS-63).

## Passo a passo (texto do POP da Day)

> **Objetivo:** pegar no portal do ISS de Curitiba o XML das notas de serviços prestados da competência desejada.

### Informações do processo

- **Processo:** Download do XML das notas fiscais de serviços prestados (NFS-e) em Curitiba
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Mensal
- **Quando usar:** quando precisar do XML das NFS-e emitidas por um cliente de Curitiba em uma competência
- **Sistemas e portais:** portal da Prefeitura de Curitiba (acesso do ISS e NFS-e)
- **Fonte:** PDF - POP MANUAL DE BAIXAR XML BLING - CURITIBA.pdf · Contabilidade Estruturada, Aula 12 (Fiscal parte 1); POP\_BAIXAR\_XML\_CURITIBA.pdf · POP do Fiscal que já estava no Notion

---

### Passo a passo

1. Acessar o link [https://www.curitiba.pr.gov.br](https://www.curitiba.pr.gov.br).
2. Preencher o acesso do ISS na tela **Acesso ao Sistema**: **Usuário**, **Senha** e os caracteres de validação → **Entrar**.
3. Clicar em **NFS-e**.
4. Clicar em **Pesquisar NFS-e emitidas/Cancelar NFS-e** (menu **Nota Fiscal de Serviços Eletrônica**).
5. Selecionar a competência desejada (**Exercício** e **Mês**) e gerar/importar o XML pelo botão **Gerar Arquivo XML**.
   - Na mesma tela ficam os botões **Gerar Links NFS-e**, **Gerar Relatório** e **Impressão em Massa de NFS-e**.

---

> **Critério de conclusão:** o XML das notas da competência selecionada foi gerado em Gerar Arquivo XML.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · Aula 12 (Fiscal parte 1)
