---
codigo: FIS-65
titulo: "POP | Importação de NFS-e no Domínio"
departamento: Fiscal
skill_executora: ac-dominio-operador
nivel: D
onda: 4
fonte_notion: a395eecff0088209b04e81cebb34e830
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "todo mês, para levar ao Domínio as notas fiscais de serviço prestado da empresa, a partir do XML exportado"
  aplica_a:
    periodicidade: mensal
    meses: []
    dia_limite: null
    regimes: []
    condicoes: [emite_nfse]
  entradas:
    - documento: "arquivo XML das NFS-e de serviço prestado da competência, baixado do ISS ou do Emissor Nacional (FIS-56, FIS-57 ou FIS-63)"
      origem: portal
      formato: "pasta com os XML (padrão nacional; ABRASF a contadora confere)"
      obrigatorio: true
      muda_resultado: true
    - documento: "código ou apelido da empresa no Domínio"
      origem: escritorio
      formato: "cadastro do cliente (cliente.json) e tela do Domínio"
      obrigatorio: true
      muda_resultado: false
    - documento: "relação das notas esperadas"
      origem: escritorio
      formato: "CSV numero,valor no modelo modelos/FIS-64-notas-esperadas.exemplo.csv"
      obrigatorio: false
      muda_resultado: true
    - documento: "contadora logada no Domínio Web"
      origem: contadora
      formato: "sessão dela; a IA não importa"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "qual a competência e a empresa?"
    - "o XML é de serviço prestado, tomado ou cancelado?"
    - "a identificação da empresa é por inscrição federal e municipal?"
    - "há notas de outro município no arquivo?"
  pare_se:
    - "o CNPJ do XML não é o da empresa selecionada"
    - "o layout do XML não é o nacional (ABRASF de prefeitura: organizar_xml.py não lê; a contadora confere)"
    - "falta nota na sequência"
    - "as notas importadas não fecham com o faturamento informado"
    - "o Domínio acusa falta de relação de acumulador para a tributação do ISS"
  fontes:
    - id: "fiscal:FIS-KB-007"
      sustenta: "NFS-e Nacional: documentação atual (leiaute do XML que o organizar_xml.py lê)"
    - id: "softwares:DOM-130"
      sustenta: "Central de Soluções 9176: como importar as NFS-e no Domínio"
      observacao: "título visto em resultado de busca; página não aberta no levantamento: o menu do leiaute vem do POP da Day"
    - id: "softwares:DOM-101"
      sustenta: "Central de Soluções 13120: erro de relação de acumulador na importação da NFS-e padrão nacional"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/organizar_xml.py"
    dados: []
    descricao: "organizar_xml.py da ac-dominio-operador separa as NFS-e pelo CNPJ e pela competência, conta, soma o total de serviços e gera o zip e o resumo; a IA confere com a relação esperada"
  meio:
    tipo: arquivo_importacao
    caminho: "leiautes/FIS-65-nfse-xml.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar o lote organizado e o relatório de importação em Clientes/<cliente>/<AAAA-MM>/FIS-65/"
    - item: pasta_downloads
      para: "pegar os XML baixados do ISS ou do Emissor Nacional"
    - item: dominio_aberto
      para: "a contadora importa o lote na tela de importação de NFS-e do leiaute, na empresa e na competência certas"
    - item: cadastro_cliente
      para: "pegar o CNPJ e a inscrição municipal que identificam o prestador"
    - item: dado
      para: "relação das notas esperadas no mês (número e valor)"
      modelo: "modelos/FIS-64-notas-esperadas.exemplo.csv"
      obrigatorio: false
  entrega: "lote de XML conferido (quantidade, CNPJ, período e total) com o relatório de importação do Domínio e a lista das notas com divergência; a importação definitiva só depois do ok da contadora"
  ato_externo: false
  gate_humano: "a contadora confere o resumo do lote antes de importar no Domínio"
  evidencia:
    - "resumo.json do organizar_xml.py e relatório de importação do Domínio salvos na pasta do cliente com a competência, a quantidade e o total conferido"
  reverificar_em: null
  casos_de_borda:
    - "notas canceladas"
    - "XML de serviço tomado misturado ao prestado"
    - "Emissor Nacional com layout diferente do ABRASF"
    - "empresa com mais de um município"
    - "mês sem notas"
  caso_teste: "evaluations/casos/FIS-65.md"
  passa_para: "FIS-36 (apuração do Simples com movimento) ou apuração do mês no regime do cliente"
  executora: ac-dominio-operador
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, ato_externo, evidencia, casos_de_borda, passa_para]
---

# FIS-65 · POP | Importação de NFS-e no Domínio

> **Como a IA ajuda neste POP:** a IA organiza os XML das NFS-e com o `organizar_xml.py` da ac-dominio-operador (CNPJ, competência, quantidade e total) e confere com a relação esperada. A importação no Domínio é da contadora, pelo leiaute `leiautes/FIS-65-nfse-xml.md`.

## Passo a passo (texto do POP da Day)

> **Objetivo:** importar no Domínio o XML exportado das notas fiscais de serviço prestado (NFS-e) da empresa.

### Informações do processo

- **Processo:** Importação do XML das NFS-e de serviço prestado no Domínio (Importação padrão NFS-e Arquivo XML - ABRASF)
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Mensal
- **Quando usar:** todo mês, para levar ao Domínio as notas fiscais de serviço prestado da empresa, a partir do XML exportado
- **Sistemas e portais:** Domínio Web
- **Fonte:** PDF - POP IMPORTAR NFSE.pdf · Contabilidade Estruturada, Aula 14 (Fiscal parte 3); POP\_IMPORTAR\_NFS-e.pdf · POP do Fiscal que já estava no Notion

---

### Passo a passo

1. Acessar o link [https://www.dominioweb.com.br](https://www.dominioweb.com.br).
2. Entrar com o módulo Fiscal.
3. Selecionar a empresa desejada na janela **Troca de empresas**.
   - A busca é por **Código** ou por **Apelido**; em **Empresas**, ficam marcadas as opções **Só deste módulo** e **Ocultar inativas**.
4. Clicar em **Utilitários** → **Importação** → **Importação padrão** → **NFS-e Arquivo XML - ABRASF** → **...** → **...** → procurar a pasta do download com o XML exportado.
   - Na janela **Importação Padrão - NFS-e Arquivo XML - ABRASF**, o botão **...** fica ao lado do campo **Caminho**, no quadro **Arquivo**. No print, o campo **Identificação da empresa** está em “Inscrição federal e municipal”.
5. Escolher, depois de achar o XML, a opção **Notas fiscais de serviço prestado** no quadro **Importar** → **Importar**.
   - O quadro **Importar** tem as opções Notas fiscais de serviço tomado, Notas fiscais de serviço prestado e Notas fiscais de serviço cancelada. O quadro **Empresa a ser importada** mostra o nome e o CNPJ da empresa.

---

> **Critério de conclusão:** as notas fiscais de serviço prestado do XML foram importadas no Domínio.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · dados reais tarjados no PDF · Aula 14 (Fiscal parte 3)
