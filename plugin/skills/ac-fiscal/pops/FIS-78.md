---
codigo: FIS-78
titulo: "Guia | Tabela de alíquotas de ISS de Curitiba"
departamento: Fiscal
skill_executora: ac-fiscal
nivel: E0
onda: 2
fonte_notion: aa55eecff008828b9e1181cc94c92751
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "para conferir a alíquota do ISS de Curitiba e as regras de incidência de um serviço, pelo código CNAE da atividade ou pelo subitem da lista de serviços"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: []
    condicoes: [presta_servico]
  entradas:
    - documento: "código CNAE da atividade do cliente e/ou subitem da lista de serviços"
      origem: escritorio
      formato: "cadastro do cliente (JSON)"
      obrigatorio: true
      muda_resultado: true
    - documento: "descrição do serviço prestado"
      origem: cliente
      formato: "texto da nota ou do contrato"
      obrigatorio: true
      muda_resultado: true
    - documento: "onde o serviço é prestado e onde está o tomador"
      origem: cliente
      formato: texto
      obrigatorio: false
      muda_resultado: true
    - documento: "regime do cliente (Simples ou outro)"
      origem: escritorio
      formato: "cadastro do cliente (JSON)"
      obrigatorio: true
      muda_resultado: true
    - documento: "PDF da tabela de ISS de Curitiba"
      origem: escritorio
      formato: PDF
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "qual o CNAE e o serviço exato?"
    - "o mesmo CNAE aparece em mais de um subitem, qual se aplica?"
    - "o serviço é prestado dentro ou fora de Curitiba?"
    - "o tomador retém ISS?"
  pare_se:
    - "a tabela é de 2020 e as alíquotas, a incidência ou a retenção podem ter mudado (conferir a alíquota atual no site da Prefeitura)"
    - "o serviço cai em mais de um subitem e a escolha é da contadora"
    - "o local de incidência é no tomador e há dispositivo suspenso na tabela"
    - "o cliente é do Simples (o ISS segue o DAS e não esta tabela)"
  fontes:
    - id: "fiscal:FIS-KB-006"
      sustenta: "LC 116/2003: lista de serviços do ISS e local de incidência"
      vigencia: "compilada, em vigor"
    - id: "fiscal:FIS-KB-010"
      sustenta: "página de Legislação Tributária de Curitiba com o índice do ISS"
    - id: "fiscal:FIS-KB-021"
      sustenta: "LC 40/2001 de Curitiba (Código Tributário Municipal): ISS do município"
    - id: "fiscal:FIS-KB-042"
      sustenta: "base de atos municipais de Curitiba para conferir a alíquota vigente"
    - id: "fiscal:FIS-KB-053"
      sustenta: "manuais e orientações do ISS de Curitiba (retenção e emissão)"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica (consulta de alíquota na tabela)"
  meio:
    tipo: modelo
    caminho: "modelos/resposta-consultiva-guia.md"
  preparo:
    - item: cadastro_cliente
      para: "ler CNAE, regime e município do cliente"
    - item: dado
      para: "pergunta ou serviço a consultar, com a descrição da nota"
      modelo: "modelos/consulta-cliente.exemplo.md"
  entrega: "ficha de consulta pronta para a contadora conferir: CNAE, subitem, alíquota, local de incidência, dedução, isenção, imunidade e retenção, com a linha copiada da tabela e a conferência da alíquota vigente; o uso na nota ou na apuração só depois do ok da contadora"
  ato_externo: false
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "ficha de consulta salva na pasta do cliente com a linha da tabela usada e a data da conferência da alíquota"
  reverificar_em: null
  casos_de_borda:
    - "CNAE com mais de um subitem"
    - "subitem de saúde com alíquota de 2% quando prestado ao SUS"
    - "serviço com incidência no domicílio do tomador"
    - "serviço de espetáculo ou evento com alíquota de 2%"
    - "subitem que mudou de alíquota por lei municipal"
  caso_teste: "evaluations/casos/FIS-78.md"
  passa_para: "FIS-63 (emissão da NFS-e no Emissor Nacional), FIS-34 (DAM em Curitiba) ou FIS-36 (apuração do Simples), conforme o caso"
  executora: ac-fiscal
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, evidencia, casos_de_borda, caso_teste, passa_para]
---

# FIS-78 · Guia | Tabela de alíquotas de ISS de Curitiba

> **Como a IA ajuda neste POP:** a IA localiza o CNAE ou o subitem na tabela de ISS de Curitiba, monta a ficha de consulta com alíquota, local de incidência e retenção, e marca que a tabela é de 2020: a alíquota vigente é conferida pela contadora na legislação municipal. Cliente do Simples recolhe o ISS no DAS.

## Passo a passo (texto do POP da Day)

> **Objetivo:** consultar, para cada código CNAE e subitem da lista de serviços, a alíquota do ISS de Curitiba, o local de incidência e se a dedução, a isenção, a imunidade e a retenção na fonte são habilitadas.

### Informações do processo

- **Processo:** Consulta da tabela de alíquotas de ISS de Curitiba (CNAE e subitem da lista de serviços)
- **Departamento:** Fiscal
- **Tipo:** Manual ou guia · **Recorrência:** Por demanda
- **Quando usar:** para conferir a alíquota do ISS de Curitiba e as regras de incidência de um serviço, pelo código CNAE da atividade ou pelo subitem da lista de serviços
- **Sistemas e portais:** a tabela cita o manual de integração (webservice) do ISS no site da Prefeitura de Curitiba
- **Fonte:** PDF - TABELA DE ALÍQUOTAS ISS CURITIBA.pdf · Contabilidade Estruturada, Aula 15 (Fiscal parte 4); TABELA\_DE\_ALIQUOTAS\_ISS\_CURITIBA.pdf · material do Fiscal que já estava no Notion

> O conteúdo completo está na versão em PDF.

---

### 1. Colunas da tabela

A tabela tem 135 páginas, com uma linha para cada combinação de código CNAE e subitem da lista de serviços, em ordem de subitem (de 01.01 a 40.01). As colunas são:

| Coluna | O que mostra |
| --- | --- |
| CNAE Código | Código da atividade (ex.: 6920-6/01) |
| CNAE Descrição | Nome da atividade no CNAE |
| Subitem da Lista de Serviços anexa à LCM nº 40/2002 | Número do subitem da lista de serviços (ex.: 17.19) |
| Descrição do Subitem da Lista de Serviços anexa à LCM nº 40/2001 | Texto do subitem; alguns trazem notas de alteração de regra ou de alíquota |
| Alíquota | Alíquota do ISS: 5,0%, 4,0%, 2,5% ou 2,0% |
| Local de Incidência - Estabelecimento Prestador | "Estabelecimento Prestador" quando o ISS incide no estabelecimento do prestador; senão, "Não" |
| Local de Incidência - Execução dos Serviços | "Local da Prestação" quando o ISS incide no local da prestação; senão, "Não" |
| Local de Incidência - Domicílio do Tomador | "Domicílio do Tomador (…)" ou "Estabelecimento do Tomador" quando o ISS incide no tomador; senão, "Não" |
| Dedução | "Habilita" ou "Não Habilita" |
| Isenção | "Habilita" ou "Não Habilita" |
| Imunidade | "Habilita" ou "Não Habilita" |
| Retenção fonte | "Habilita" ou "Não Habilita" |

Em cada linha, só uma das três colunas de Local de Incidência vem preenchida; as outras duas mostram "Não". Nas quatro últimas colunas, "Habilita" aparece em verde e "Não Habilita" em vermelho.

---

### 2. Como consultar

1. Abrir o PDF da tabela (seção **Versão em PDF**, no fim desta página) e buscar (**Ctrl+F**) o código CNAE da atividade (ex.: 6920-6/01) ou o número do subitem da lista de serviços (ex.: 17.19).
2. Escolher a linha do subitem que corresponde ao serviço prestado.
   - O mesmo CNAE pode aparecer em mais de um subitem. Ex.: 6920-6/02 (Atividades de consultoria e auditoria contábil e tributária) aparece nos subitens 17.01, 17.09 e 17.16.
   - O mesmo subitem pode ter alíquotas diferentes conforme o CNAE. Ex.: no 11.02, a linha do CNAE 8011-1/01 tem 2,5% e as outras, 5,0%.
3. Ler a **Alíquota** e a **Descrição do Subitem**: algumas descrições citam outra alíquota para casos específicos (veja a seção 4).
4. Ver qual das três colunas de **Local de Incidência** está preenchida: é o local de incidência do ISS daquele serviço.
5. Ver se **Dedução**, **Isenção**, **Imunidade** e **Retenção fonte** aparecem como "Habilita" ou "Não Habilita".

---

### 3. Linhas de exemplo

Cinco linhas copiadas da tabela. Na coluna Local de incidência está o valor da coluna preenchida entre as três do original.

| CNAE | Subitem | Alíquota | Local de incidência | Dedução | Isenção | Imunidade | Retenção fonte |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 6920-6/01 · Atividades de contabilidade | 17.19 · Contabilidade, inclusive serviços técnicos e auxiliares. | 5,0% | Estabelecimento Prestador | Não Habilita | Não Habilita | Não Habilita | Não Habilita |
| 4120-4/00 · Construção de edifícios | 07.02 · Execução, por administração, empreitada ou subempreitada, de obras de construção civil, hidráulica ou elétrica e de outras obras semelhantes (…) | 5,0% | Local da Prestação | Habilita | Habilita | Não Habilita | Habilita |
| 4619-2/00 · Representantes comerciais e agentes do comércio de mercadorias em geral não especializado | 10.09 · Representação de qualquer natureza, inclusive comercial. | 2,5% | Estabelecimento Prestador | Não Habilita | Não Habilita | Não Habilita | Não Habilita |
| 8513-9/00 · Ensino fundamental | 08.01 · Ensino regular pré-escolar, fundamental, médio e superior. | 2,0% | Estabelecimento Prestador | Não Habilita | Não Habilita | Habilita | Não Habilita |
| 6550-2/00 · Planos de saúde | 04.22 · Planos de medicina de grupo ou individual e convênios para prestação de assistência médica, hospitalar, odontológica e congêneres. (…) | 4,0% | Domicílio do Tomador (a partir de 01/01/2018 - alterado pela LC157/2016 - dispositivo suspenso pela ADIN 5.835 STF) | Habilita | Não Habilita | Não Habilita | Habilita |

---

### 4. Alíquotas diferentes de 5,0%

A maior parte das linhas tem alíquota de 5,0%. Na coluna Alíquota, as outras aparecem nestes subitens:

- **4,0%:** 04.22 e 04.23 (planos de saúde) e 21.01 (serviços de registros públicos, cartorários e notariais)
- **2,5%:** 07.10 (limpeza, manutenção e conservação de vias e logradouros públicos, imóveis, chaminés, piscinas, parques, jardins e congêneres), 10.09 (representação de qualquer natureza, inclusive comercial), 11.02 (só na linha do CNAE 8011-1/01, atividades de vigilância e segurança privada), 13.05 (composição gráfica) e 14.04 (recauchutagem ou regeneração de pneus)
- **2,0%:** 08.01 (ensino regular pré-escolar, fundamental, médio e superior); 12.01, 12.03, 12.04, 12.07, 12.08, 12.10, 12.11 e 12.13 (espetáculos teatrais e circenses, programas de auditório, shows, feiras e exposições, corridas e competições, produção de eventos); 15.09 (arrendamento mercantil – leasing); 16.01 (transporte coletivo municipal de passageiros)

Algumas descrições citam outra alíquota para casos específicos, com a coluna Alíquota em 5,0%:

- 04.02, 04.03, 04.17, 04.19 e 04.20: "Quando prestados ao SUS 2%" (acrescentado pela LCM 106/2017); no 04.03, a descrição traz "Clínicas, laboratórios, ambulatórios e congeneres.(5%) Hospitais, sanatórios, manicômios, casas de saúde, prontos-socorros (4%)"
- 12.16: "5% até 05/07/2018 LC 40/2001; 2% a partir de 06/07/18 LC 112/18, exceto exibição de filmes que tem subitem 12.2 5%"

---

### Pontos de atenção

- Observação no fim da tabela: "Desenvolvedores devem observar as regras de validação de arquivos XML (integração webservice) constante no manual de integração pag.19-21 no link: [https://www.curitiba.pr.gov.br/conteudo/iss-manuais/3094](https://www.curitiba.pr.gov.br/conteudo/iss-manuais/3094)".
- Nos subitens 04.22, 04.23, 05.09, 10.04, 15.01 e 15.09, o local de incidência é "Domicílio do Tomador (a partir de 01/01/2018 - alterado pela LC157/2016 - dispositivo suspenso pela ADIN 5.835 STF)".
- Vários subitens do grupo 12 trazem a nota "5% até 05/07/2018 LC 40/2001; 2% a partir de 06/07/18 LC 112/18".

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · Aula 15 (Fiscal parte 4) · material de 2020 (data do arquivo; as notas da tabela vão até 2018); conferir alíquotas atuais · os cabeçalhos citam a LCM nº 40/2002 (subitem) e a LCM nº 40/2001 (descrição), como no original
