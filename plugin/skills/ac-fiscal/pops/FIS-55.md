---
codigo: FIS-55
titulo: "Planilha | Modelo de listagem de notas fiscais"
departamento: Fiscal
skill_executora: ac-notas-fiscais
nivel: E2
onda: 1
fonte_notion: 4dc5eecff00882448beb8141af8e97cc
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "a cada competência, para reunir numa lista as notas fiscais a emitir"
  aplica_a:
    periodicidade: mensal
    meses: []
    dia_limite: null
    regimes: [simples, presumido, real, imune_isenta]
    condicoes: [emite_nfse]
  entradas:
    - documento: "listagem do mês com as 7 colunas do modelo (cliente, CPF ou CNPJ, endereço, e-mail, descrição, valor em reais e quer nota)"
      origem: cliente
      formato: "planilha COMPETENCIA salva em csv (modelo em modelos/FIS-55-listagem-notas.exemplo.csv da ac-notas-fiscais), ou texto do WhatsApp ou e-mail passado para o modelo"
      obrigatorio: true
      muda_resultado: true
    - documento: "competência da listagem"
      origem: contadora
      formato: "AAAA-MM"
      obrigatorio: true
      muda_resultado: false
    - documento: "total do mês informado pelo cliente"
      origem: cliente
      formato: "valor na linha TOTAL da planilha ou na mensagem"
      obrigatorio: false
      muda_resultado: true
    - documento: "serviço da ficha do cliente que vale para as notas do mês"
      origem: contadora
      formato: "chave do serviço na ficha do FIS-63 (ex.: suporte-ti)"
      obrigatorio: false
      muda_resultado: false
  entrevista:
    - "qual a competência e qual o total que o cliente informou?"
    - "todas as notas são do mesmo serviço da ficha?"
    - "algum cliente da lista tem retenção de tributo ou serviço fora do município?"
  pare_se:
    - "faltar CPF ou CNPJ, valor ou descrição de alguma linha (listagem_notas.py devolve incompleta)"
    - "o cliente não informou se quer nota (pergunta)"
    - "houver linha duplicada com o mesmo documento e o mesmo valor (pergunta)"
    - "o total da planilha não bater com a soma das linhas"
    - "cliente MEI (a lista segue para o FIS-59) ou nota de mercadoria (FIS-60)"
  fontes: []
  fontes_nao_se_aplica: "planilha interna do escritório para juntar o pedido de notas do mês; não aplica regra legal. As regras da emissão ficam nos POPs FIS-63, FIS-59 e FIS-60."
  calculo:
    script: "scripts/listagem_notas.py"
    dados: []
    descricao: "listagem_notas.py lê o csv do modelo, classifica cada linha (ok, sem_nota, pergunta, incompleta), soma o total, compara com o TOTAL informado, lista o que pedir ao cliente e grava o pedido.json do FIS-63 só com as linhas ok. Não escolhe serviço, código, local nem retenção"
  meio:
    tipo: script
    caminho: "scripts/listagem_notas.py"
  preparo:
    - item: cadastro_cliente
      para: "saber o município, o regime e se o cliente emite pelo Emissor Nacional (FIS-63) ou é MEI (FIS-59)"
    - item: pasta_escritorio
      para: "guardar a listagem, a conferência e o pedido do FIS-63 em Clientes/<cliente>/<AAAA-MM>/FIS-55/"
    - item: dado
      para: "listagem do mês com as 7 colunas da planilha COMPETENCIA e a linha TOTAL"
      modelo: "modelos/FIS-55-listagem-notas.exemplo.csv"
    - item: dado
      para: "ficha do cliente para notas, para escolher o serviço que vai no pedido do FIS-63"
      modelo: "modelos/ficha-cliente.exemplo.json"
      obrigatorio: false
  entrega: "conferência da listagem (situação de cada linha, total conferido e lista do que pedir ao cliente) e o pedido.json das notas prontas para o lote do FIS-63; a emissão só depois do ok da contadora no FIS-63"
  ato_externo: false
  gate_humano: "a contadora confere a listagem e as pendências antes de mandar o pedido para o lote do FIS-63"
  evidencia:
    - "csv da listagem com sha256 no pacote"
    - "conferencia.json do listagem_notas.py com o total conferido"
    - "pedido.json gerado para o FIS-63"
  reverificar_em: null
  casos_de_borda:
    - "cliente sem CPF ou CNPJ (tomador não identificado)"
    - "mais de 28 linhas no mês (estender a planilha)"
    - "cliente que não quer nota (entra no total, fica fora do pedido)"
    - "valor com desconto"
    - "cliente de outro município (o local da prestação se decide no FIS-63)"
    - "planilha salva com ponto e vírgula e valores com vírgula"
  caso_teste: "evaluations/casos/FIS-55.md"
  passa_para: "FIS-63 (emissão no Emissor Nacional), FIS-59 (MEI) ou FIS-60 (NFA-e do estado), conforme o tipo de nota"
  executora: ac-notas-fiscais
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes_nao_se_aplica, meio, preparo, entrega, evidencia, casos_de_borda, passa_para]
---

# FIS-55 · Planilha | Modelo de listagem de notas fiscais

> **Como a IA ajuda neste POP:** a IA confere a listagem do mês com `listagem_notas.py` (situação de cada linha, total e o que pedir ao cliente) e gera o pedido do lote do FIS-63 só com as linhas prontas. Quem escolhe serviço, local e retenção é a contadora, no FIS-63.

## Passo a passo (texto do POP da Day)

> **Objetivo:** listar, por competência, as notas fiscais a emitir, com os dados de cada cliente, a descrição, o valor e se ele quer nota.

### Informações do processo

- **Processo:** Listagem mensal das notas fiscais a emitir
- **Departamento:** Fiscal
- **Tipo:** Planilha · **Recorrência:** Mensal
- **Quando usar:** a cada competência, para reunir numa lista as notas fiscais a emitir
- **Sistemas e portais:** planilha Excel
- **Fonte:** PLANILHA - MODELO LISTAGEM NOTAS FISCAIS.xlsx · Contabilidade Estruturada, Aula 12 (Fiscal parte 1)

---

### Modelo

A planilha tem uma aba só, **COMPETENCIA**, com o título **LISTAGEM NOTAS FISCAIS**, 28 linhas em branco para preencher e a linha **TOTAL** embaixo da coluna **VALOR R\$** (sem fórmula). O modelo vem vazio, sem dados de exemplo.

| CLIENTE | CPF/CNPJ | ENDEREÇO | EMAIL | DESCRIÇÃO | VALOR R\$ | QUER NOTA? |
| --- | --- | --- | --- | --- | --- | --- |
| \_\_\_\_\_\_ | \_\_\_\_\_\_ | \_\_\_\_\_\_ | \_\_\_\_\_\_ | \_\_\_\_\_\_ | \_\_\_\_\_\_ | \_\_\_\_\_\_ |
| \_\_\_\_\_\_ | \_\_\_\_\_\_ | \_\_\_\_\_\_ | \_\_\_\_\_\_ | \_\_\_\_\_\_ | \_\_\_\_\_\_ | \_\_\_\_\_\_ |
|  |  |  |  |  | **TOTAL** |  |

---

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · Aula 12 (Fiscal parte 1)
