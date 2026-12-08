---
codigo: FIS-57
titulo: "POP | Download do XML das notas de serviço em São José dos Pinhais"
departamento: Fiscal
skill_executora: ac-notas-fiscais
nivel: E3
onda: 1
fonte_notion: 9cb5eecff008833a929a019f98a6995c
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "quando precisar do XML das NFS-e antigas, emitidas no ISS Online de São José dos Pinhais antes da adesão ao Emissor Nacional"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: [simples, presumido, real, imune_isenta]
    condicoes: [emite_nfse]
  entradas:
    - documento: "exercício e mês das notas pedidas, anteriores à adesão ao Emissor Nacional"
      origem: contadora
      formato: "AAAA-MM"
      obrigatorio: true
      muda_resultado: true
    - documento: "CNPJ e inscrição municipal do cliente"
      origem: escritorio
      formato: "cadastro do cliente (cliente.json)"
      obrigatorio: true
      muda_resultado: false
    - documento: "contadora logada no ISS Online com a inscrição municipal e a senha do cliente (quem digita é ela)"
      origem: contadora
      formato: "sessão no navegador da contadora"
      obrigatorio: true
      muda_resultado: false
    - documento: "quantidade de notas esperada (informação do cliente)"
      origem: portal
      formato: "número ou relatório"
      obrigatorio: false
      muda_resultado: false
  entrevista:
    - "a competência é de antes ou depois da adesão de São José dos Pinhais ao Emissor Nacional?"
    - "o XML é para apuração, retificação ou consulta?"
    - "o cliente sabe quantas notas emitiu no mês?"
  pare_se:
    - "a competência é recente e as notas saem pelo Emissor Nacional (usar FIS-63)"
    - "modo guiado: a IA não opera a tela até a Day confirmar o uso do portal (aviso do POP)"
    - "o portal pedir login (a contadora faz)"
    - "tela, menu ou aviso diferente da receita (conferir na primeira execução)"
    - "o XML não abrir, vier sem notas ou sem o CNPJ do cliente (inventario_xml.py com pendência)"
    - "a quantidade de notas não bater com o que o cliente informou"
  fontes:
    - id: "fiscal:FIS-KB-024"
      sustenta: "São José dos Pinhais aderente ao Emissor Nacional com convênio ativo (início de vigência 31/12/2025): notas novas saem pelo Emissor Nacional"
      vigencia: "planilha de 24/11/2026"
    - id: "comum:RFB-23"
      sustenta: "Res. CGSN 191/2026: o Simples emite NFS-e só pelo Emissor Nacional desde 01/11/2026"
      observacao: "a base registra o ato, mas o texto da 191 não foi lido; a Day confere o artigo no DOU"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/inventario_xml.py"
    dados: []
    descricao: "inventario_xml.py registra nome, tamanho e sha256 de cada XML baixado, se abre, quantos elementos de nota tem e se o CNPJ do cliente aparece; o leiaute municipal não está na base, então nenhum campo de nota é lido"
  meio:
    tipo: receita_portal
    caminho: "portais/sjp-iss-xml.md"
  preparo:
    - item: navegador
      para: "acompanhar a tela do ISS Online de São José dos Pinhais no navegador da contadora (modo guiado: ela clica)"
      obrigatorio: false
    - item: login_portal
      para: "entrar no ISS Online com a inscrição municipal e a senha do cliente, digitadas pela contadora"
    - item: cadastro_cliente
      para: "pegar o CNPJ e a inscrição municipal do cliente"
    - item: pasta_escritorio
      para: "guardar o XML e o inventário em Clientes/<cliente>/<AAAA-MM>/FIS-57/"
    - item: pasta_downloads
      para: "pegar o arquivo XML baixado no quadro Arquivo gerado"
    - item: dado
      para: "pedido: competência antiga das notas e quantidade que o cliente diz ter emitido"
      modelo: "modelos/pedido-xml.exemplo.csv"
  entrega: "XML das notas da competência pedida salvo na pasta do cliente, com o inventário (sha256, quantidade de notas, CNPJ encontrado) e a comparação com a quantidade informada"
  ato_externo: false
  gate_humano: "a contadora faz o login e clica no portal; a IA só guia e confere o arquivo"
  evidencia:
    - "XML salvo na pasta do cliente, com sha256 no inventario.json"
    - "tela do arquivo gerado (Período de Competência conferido) descrita no pacote"
  reverificar_em: null
  casos_de_borda:
    - "notas canceladas ou substituídas no mês"
    - "competência dividida entre o portal antigo e o Emissor Nacional"
    - "mês sem notas"
    - "arquivo XML muito grande ou em ZIP"
  caso_teste: "evaluations/casos/FIS-57.md"
  passa_para: "FIS-64 ou FIS-65 (importação no Domínio) e a apuração do mês pedido; notas novas: FIS-63"
  executora: ac-notas-fiscais
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, meio, preparo, entrega, ato_externo, evidencia, casos_de_borda, passa_para]
---

# FIS-57 · POP | Download do XML das notas de serviço em São José dos Pinhais

> **Atualização de legislação (30/11/2026)**
>
> São José dos Pinhais adotou a **NFS-e nacional**, e o Simples emite só pelo Emissor Nacional desde 01/11/2026 (Res. CGSN 191/2026). O portal municipal fica para **consulta de notas antigas**. Para notas novas, baixar o XML pelo Emissor Nacional (FIS-63). **A executora não automatiza este portal até a Day confirmar o uso.**
>
> Base: `references/legislacao-vigente.md` desta skill.

> **Como a IA ajuda neste POP:** modo guiado: a contadora faz o login e clica no ISS Online; a IA guia pela receita `portais/sjp-iss-xml.md` e confere o arquivo baixado com `inventario_xml.py`. Só para notas antigas; nota nova sai pelo Emissor Nacional (FIS-63).

## Passo a passo (texto do POP da Day)

> **Objetivo:** baixar o arquivo XML das notas de serviços prestados de um cliente, por competência, no sistema de ISS da Prefeitura de São José dos Pinhais.

### Informações do processo

- **Processo:** download do XML das notas de serviços prestados em São José dos Pinhais
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Mensal
- **Quando usar:** a cada competência, para pegar os XML das notas de serviços prestados por um cliente de São José dos Pinhais
- **Sistemas e portais:** ISS Online da Prefeitura de São José dos Pinhais (acesso com a inscrição municipal do cliente)
- **Fonte:** PDF - POP MANUAL PARA BAIXAR XML DE NOTAS - SÃO JOSÉ DOS PINHAIS.pdf · Contabilidade Estruturada, Aula 13 (Fiscal parte 2); POP\_BAIXAR\_XML\_SJP.pdf · POP do Fiscal que já estava no Notion (Time → POPs → Fiscal)

---

### Passo a passo

1. Acessar o link: [https://nfe.sjp.pr.gov.br/servicos/issOnline2/](https://nfe.sjp.pr.gov.br/servicos/issOnline2/)
2. Preencher o acesso do ISS.
   - Na tela de login, escolher o **Tipo de Acesso** (no exemplo, "Inscrição Municipal - IM"), preencher a **Inscrição Municipal** e a **Senha** e clicar em **Entrar**.
3. Preencher a competência desejada.
   - No quadro **Competência atual**, informar o **Mês** e o **Ano** e clicar em **Alterar**.
4. Selecionar a opção **Web Service** → **Exportar RPS/XML**.
5. Clicar em **Buscar Notas/XML**.
   - Na tela **Exportar NFSE/XML**, conferir o **Período de Competência** (no exemplo, do primeiro ao último dia do mês). Os campos **Nota Fiscal** (de/até) aparecem logo abaixo.
6. Baixar o arquivo gerado (ícone XML no quadro **Arquivo gerado**).

> **Critério de conclusão:** o arquivo XML gerado foi baixado.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · Aula 13 (Fiscal parte 2)
