---
codigo: FIS-64
titulo: "POP | Importação de NF-e no Domínio"
departamento: Fiscal
skill_executora: ac-dominio-operador
nivel: D
onda: 4
fonte_notion: 7685eecff0088275aa1301d10b85f4d5
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "todo mês, para levar ao Domínio as notas fiscais eletrônicas da empresa, a partir do XML exportado"
  aplica_a:
    periodicidade: mensal
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "arquivos XML das NF-e do período (entrada e saída), exportados do emissor ou do sistema do cliente, em pasta com o nome da competência"
      origem: cliente
      formato: "pasta com os XML (NF-e modelo 55 e eventos de cancelamento)"
      obrigatorio: true
      muda_resultado: true
    - documento: "código ou apelido da empresa no Domínio"
      origem: escritorio
      formato: "cadastro do cliente (cliente.json) e tela do Domínio"
      obrigatorio: true
      muda_resultado: false
    - documento: "relação das notas esperadas para conferir a quantidade"
      origem: cliente
      formato: "CSV no modelo modelos/FIS-64-notas-esperadas.exemplo.csv"
      obrigatorio: false
      muda_resultado: true
    - documento: "contadora logada no Domínio Web"
      origem: contadora
      formato: "sessão dela; a IA não importa"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "qual a competência e a empresa?"
    - "os XML são de notas de entrada, de saída ou os dois?"
    - "há notas canceladas ou inutilizadas?"
    - "a empresa é correta na janela Empresa a ser importada?"
  pare_se:
    - "o CNPJ do XML não é o da empresa selecionada (organizar_xml.py separa em outros_cnpj)"
    - "o Domínio acusa erro de cadastro de produto ou de participante"
    - "faltam notas na sequência ou a quantidade não bate com a relação esperada"
    - "o XML é de modelo diferente (NFC-e ou CT-e)"
    - "a classificação fiscal (CFOP, NCM, CST) das notas importadas fica com a contadora"
  fontes:
    - id: "fiscal:FIS-KB-057"
      sustenta: "Portal NF-e: esquemas XML (XSD) que o organizar_xml.py lê"
    - id: "fiscal:FIS-KB-058"
      sustenta: "Portal NF-e: manual de orientação (MOC) e notas técnicas, inclusive o evento de cancelamento"
    - id: "softwares:DOM-15"
      sustenta: "Central de Soluções 2095: formas de importação de notas na Escrita Fiscal"
    - id: "softwares:DOM-34"
      sustenta: "Central de Soluções 1195: configuração da importação NF-e Arquivo XML"
      observacao: "título visto no índice; página não aberta no levantamento: o menu do leiaute vem do POP da Day"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/organizar_xml.py"
    dados: []
    descricao: "organizar_xml.py da ac-dominio-operador separa entrada, saída e canceladas pelo CNPJ e pela competência, conta, soma e gera o zip e o resumo; a IA confere a quantidade com a relação esperada"
  meio:
    tipo: arquivo_importacao
    caminho: "leiautes/FIS-64-nfe-xml.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar o lote organizado e o relatório de importação em Clientes/<cliente>/<AAAA-MM>/FIS-64/"
    - item: pasta_downloads
      para: "pegar os XML que o cliente mandou ou que a contadora exportou do emissor"
    - item: dominio_aberto
      para: "a contadora importa o zip em Utilitários > Importação > Importação Padrão > NF-e Arquivo XML, na empresa e na competência certas"
    - item: cadastro_cliente
      para: "pegar o CNPJ que o organizar_xml.py usa para separar entrada e saída"
    - item: dado
      para: "relação das notas esperadas no mês"
      modelo: "modelos/FIS-64-notas-esperadas.exemplo.csv"
      obrigatorio: false
  entrega: "lote de XML conferido (quantidade, CNPJ e período) com relatório de importação do Domínio e lista das notas que deram erro ou ficaram sem cadastro; a importação definitiva no Domínio só depois do ok da contadora"
  ato_externo: false
  gate_humano: "a contadora confere o resumo do lote antes de importar no Domínio"
  evidencia:
    - "resumo.json do organizar_xml.py e relatório de importação do Domínio salvos na pasta do cliente com a competência, a quantidade de notas e a conferência contra a lista esperada"
  reverificar_em: null
  casos_de_borda:
    - "notas canceladas e inutilizadas"
    - "nota de outro estabelecimento"
    - "produto sem cadastro"
    - "XML duplicado"
    - "competência com muitas notas (importar em partes)"
  caso_teste: "evaluations/casos/FIS-64.md"
  passa_para: "FIS-47 ou FIS-50 (EFD) e apuração do mês, conforme o regime do cliente"
  executora: ac-dominio-operador
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, ato_externo, evidencia, casos_de_borda, passa_para]
---

# FIS-64 · POP | Importação de NF-e no Domínio

> **Como a IA ajuda neste POP:** a IA organiza a pasta de XML com o `organizar_xml.py` da ac-dominio-operador (entrada, saída e canceladas pelo CNPJ e pela competência, quantidade e total) e confere com a relação esperada. A importação no Domínio é da contadora, pelo leiaute `leiautes/FIS-64-nfe-xml.md`.

## Passo a passo (texto do POP da Day)

> **Objetivo:** importar no Domínio o XML exportado das notas fiscais eletrônicas (NF-e) da empresa.

### Informações do processo

- **Processo:** Importação do XML das NF-e no Domínio (Importação padrão NF-e Arquivo XML)
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Mensal
- **Quando usar:** todo mês, para levar ao Domínio as notas fiscais eletrônicas da empresa, a partir do XML exportado
- **Sistemas e portais:** Domínio Web
- **Fonte:** PDF - POP IMPORTAR NFE.pdf · Contabilidade Estruturada, Aula 14 (Fiscal parte 3); POP\_IMPORTAR\_NF-e.pdf · POP do Fiscal que já estava no Notion

---

### Passo a passo

1. Acessar o link [https://www.dominioweb.com.br](https://www.dominioweb.com.br).
2. Entrar com o módulo Fiscal.
3. Selecionar a empresa desejada na janela **Troca de empresas**.
   - A busca é por **Código** ou por **Apelido**; em **Empresas**, ficam marcadas as opções **Só deste módulo** e **Ocultar inativas**.
4. Clicar em **Utilitários** → **Importação** → **Importação padrão** → **NF-e Arquivo XML** → **...** → **...** → procurar a pasta do download com o XML exportado.
   - Na janela **Importação Padrão - NF-e Arquivo XML**, o botão **...** fica ao lado do campo **Caminho**, no quadro **Arquivo**.
5. Escolher, depois de achar o XML, a opção **Todos** no quadro **Importar** → **Importar**.
   - O quadro **Importar** tem as opções Notas de entradas e cadastros, Notas de saídas e cadastros, Notas canceladas, Notas inutilizadas, Somente cadastros e Todos.
   - No print, o quadro **Processamento** está em **Importar todos os arquivos simultaneamente**, e o quadro **Empresa a ser importada** mostra o nome e o CNPJ da empresa.

---

> **Critério de conclusão:** as notas do XML foram importadas no Domínio com a opção Todos.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · dados reais tarjados no PDF · Aula 14 (Fiscal parte 3)
