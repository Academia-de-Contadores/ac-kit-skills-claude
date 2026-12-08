---
codigo: FIS-66
titulo: "POP | Lançamento de recibos"
departamento: Fiscal
skill_executora: ac-dominio-operador
nivel: D
onda: 4
fonte_notion: 5795eecff00883db9adf01b134406805
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "no fechamento do mês de empresa prestadora de serviços que tem receitas em recibos"
  aplica_a:
    periodicidade: mensal
    meses: []
    dia_limite: null
    regimes: [simples]
    condicoes: [presta_servico]
  entradas:
    - documento: "recibos da competência (PDF, planilha ou fotos legíveis) com data, valor e nome do cliente"
      origem: cliente
      formato: "CSV no modelo modelos/FIS-66-recibos.exemplo.csv, montado pela IA a partir dos recibos"
      obrigatorio: true
      muda_resultado: true
    - documento: "soma total dos recibos conferida"
      origem: cliente
      formato: "valor em reais informado pelo cliente ou pela contadora"
      obrigatorio: false
      muda_resultado: true
    - documento: "confirmação do acumulador a usar (o POP usa 300, prestação de serviços à vista, Anexo III)"
      origem: contadora
      formato: "código do acumulador"
      obrigatorio: true
      muda_resultado: true
    - documento: "notas da prefeitura do mês já importadas"
      origem: sistema
      formato: "Domínio (FIS-65)"
      obrigatorio: false
      muda_resultado: false
  entrevista:
    - "quais recibos entram na competência?"
    - "o cliente emite nota de algum deles?"
    - "a atividade é do Anexo III ou de outro anexo?"
    - "o acumulador 300 é o correto para esta empresa?"
  pare_se:
    - "a atividade não é do Anexo III ou há Fator R a conferir (a escolha do acumulador e do anexo fica com a contadora)"
    - "os recibos não somam o valor informado (recibos_dominio.py aponta)"
    - "há recibo de mercadoria e não de serviço"
    - "recibo sem identificação do cliente em valor alto"
    - "recibo fora da competência ou repetido"
  fontes:
    - id: "softwares:DOM-68"
      sustenta: "Central de Soluções 7644: cadastro de acumuladores e configuração de importação na Escrita Fiscal"
      observacao: "título visto no índice; página não aberta no levantamento: o acumulador 300 vem do POP da Day e a contadora confirma"
    - id: "contabil:ctb-020"
      sustenta: "Central de Soluções 672: leiaute TXT com separador do Domínio (lançamentos contábeis)"
      observacao: "LACUNA DE FONTE OFICIAL: não há na base leiaute de importação de nota de serviço na Escrita Fiscal; o lançamento é feito na tela (Movimentos > Serviços > Novo)"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/recibos_dominio.py"
    dados: []
    descricao: "recibos_dominio.py confere competência, tipo, identificação e repetição dos recibos, soma o total e monta os campos do lançamento (emissão no último dia do mês, valor, acumulador, espécie NFS-e, CLIENTES DIVERSOS)"
  meio:
    tipo: arquivo_importacao
    caminho: "leiautes/FIS-66-recibos.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar a planilha dos recibos e o quadro do lançamento em Clientes/<cliente>/<AAAA-MM>/FIS-66/"
    - item: pasta_downloads
      para: "pegar os recibos que o cliente mandou"
    - item: dominio_aberto
      para: "a contadora ou a equipe lança a nota em Movimentos > Serviços > Novo, na empresa e na competência certas"
    - item: cadastro_cliente
      para: "confirmar regime, anexo e que o cliente presta serviço"
    - item: dado
      para: "recibos da competência em planilha"
      modelo: "modelos/FIS-66-recibos.exemplo.csv"
    - item: dado
      para: "acumulador confirmado pela contadora"
      como_obter: "perguntar à contadora; o POP usa 300 (prestação de serviço à vista, Anexo III), mas a escolha é dela"
  entrega: "planilha dos recibos com a soma total e o lançamento pronto para o Domínio (emissão no último dia do mês, valor total, acumulador, espécie NFS-e, cliente CLIENTES DIVERSOS), para a contadora conferir; o lançamento e o fechamento só depois do ok da contadora"
  ato_externo: false
  gate_humano: "a contadora confere a soma e o acumulador antes do lançamento no Domínio"
  evidencia:
    - "tela da nota de serviço lançada no Domínio e a planilha de recibos salvas na pasta do cliente com a competência"
  reverificar_em: null
  casos_de_borda:
    - "recibo de pessoa física sem CPF"
    - "recibos de meses diferentes na mesma pasta"
    - "recibo cancelado"
    - "receita com mais de um tipo de serviço"
    - "empresa que deveria emitir nota e usa recibo"
  caso_teste: "evaluations/casos/FIS-66.md"
  passa_para: "FIS-36 (apuração do Simples com movimento) e FIS-32 (se há Fator R)"
  executora: ac-dominio-operador
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, ato_externo, evidencia, casos_de_borda, passa_para]
---

# FIS-66 · POP | Lançamento de recibos

> **Como a IA ajuda neste POP:** a IA passa os recibos para a planilha e o `recibos_dominio.py` confere competência, tipo e repetição, soma o total e monta o quadro do lançamento. O acumulador é decisão da contadora; o lançamento na tela do Domínio é dela ou da equipe.

## Passo a passo (texto do POP da Day)

> **Objetivo:** lançar no Domínio Fiscal o valor total dos recibos do mês como nota de serviço, para depois apurar e fechar a empresa como prestadora de serviços.

### Informações do processo

- **Processo:** Lançamento de recibos no Domínio Fiscal
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Mensal
- **Quando usar:** no fechamento do mês de empresa prestadora de serviços que tem receitas em recibos
- **Sistemas e portais:** Domínio (módulo Fiscal) e notas da prefeitura
- **Fonte:** POP\_LANAMENTO\_DE\_RECIBOS.pdf · POP do Fiscal que já estava no Notion (Time → POPs → Fiscal)

---

### Passo a passo

1. Acessar o sistema Domínio Fiscal → **Movimentos** → **Serviços**.
2. Na tela **Notas de Serviço**, clicar em **Novo**.
3. Preencher os campos e gravar:
   - **Emissão:** o último dia do mês
   - **Valor Serviços:** o valor da soma total dos recibos
   - **Acumulador:** 300 (no print, “300 - PRESTAÇÃO SERVIÇOS A VISTA / ANEXO III”)
   - No print, a nota fica com espécie **NFS-e** e cliente **CLIENTES DIVERSOS**.
   - Clicar em **Gravar**.
4. Importar as notas da prefeitura e, por fim, apurar e fechar normalmente como uma prestadora de serviços.

> **Critério de conclusão:** os recibos do mês estão lançados e a empresa foi apurada e fechada como prestadora de serviços.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · POP do Fiscal que já estava no Notion
