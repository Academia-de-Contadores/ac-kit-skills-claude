---
codigo: SOC-31
titulo: "Modelo | Distrato de serviços contábeis"
departamento: Societário
skill_executora: ac-societario
nivel: E2
onda: 2
fonte_notion: 5d15eecf-f008-83ce-8b21-81fe03812e8a
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "Quando o cliente decide não continuar com o contrato de prestação de serviços contábeis"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "contrato de prestação de serviços em vigor"
      origem: escritorio
      formato: pdf
      obrigatorio: true
      muda_resultado: true
    - documento: "CNPJ, endereço e representante legal das duas partes"
      origem: escritorio
      formato: "modelos/distrato-dados.exemplo.md"
      obrigatorio: true
      muda_resultado: false
    - documento: "RG e CRC da contadora e RG e CPF do representante do cliente"
      origem: escritorio
      formato: texto
      obrigatorio: true
      muda_resultado: false
    - documento: "última competência prestada"
      origem: contadora
      formato: AAAA-MM
      obrigatorio: true
      muda_resultado: true
    - documento: "comarca do foro"
      origem: contadora
      formato: texto
      obrigatorio: true
      muda_resultado: false
    - documento: "situação dos honorários em aberto"
      origem: escritorio
      formato: "relatório do financeiro"
      obrigatorio: true
      muda_resultado: true
    - documento: "pedido do cliente por escrito, se houver"
      origem: cliente
      formato: "e-mail ou mensagem"
      obrigatorio: false
      muda_resultado: false
    - documento: "cláusulas da Res. CFC 1.590/2020 que a contadora decidiu incluir"
      origem: contadora
      formato: "modelos/distrato-dados.exemplo.md"
      obrigatorio: true
      muda_resultado: true
  entrevista:
    - "quem pediu o fim do contrato e quando?"
    - "qual foi o último mês prestado?"
    - "há honorários em aberto ou multa prevista no contrato?"
    - "como serão entregues os documentos e as obrigações em andamento?"
  pare_se:
    - "honorários em aberto ou multa contratual (decisão da contadora e do financeiro)"
    - "obrigações em andamento sem plano de transição"
    - "quem assina não é o representante legal"
    - "contrato com aviso prévio ainda correndo"
  fontes:
    - id: "contabil:ctb-024"
      sustenta: "Res. CFC 1.590/2020: distrato obrigatório ou notificação (art. 6º), recebimento dos documentos pelo cliente (art. 7º), comunicação ao novo responsável (art. 8º), forma e prazo da devolução e demonstrações do período (art. 9º) e obrigações acessórias das competências do contrato (art. 10)"
      vigencia: "vigente desde 01/07/2020; art. 11 revogado pela Res. CFC 1.703/2023"
    - id: "societario:RFB-12"
      sustenta: "serviço Meus Clientes: renúncia irretratável do vínculo do profissional contábil com o CNPJ na Redesim"
      vigencia: "página modificada em 23/07/2026"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: modelo
    caminho: "modelos/SOC-31-distrato-servicos-contabeis.md"
  preparo:
    - item: pasta_escritorio
      para: "ler o contrato em vigor e guardar o distrato, a carta de entrega e o pacote em Clientes/<cliente>/<AAAA-MM>/SOC-31/"
    - item: cadastro_cliente
      para: "saber razão social, CNPJ, endereço e representante legal do cliente"
    - item: dado
      para: "dados do distrato: representante, última competência, honorários em aberto, cláusulas da Res. CFC 1.590/2020 e foro"
      modelo: "modelos/distrato-dados.exemplo.md"
    - item: dado
      para: "contrato de prestação de serviços em vigor"
      como_obter: "pasta do cliente no escritório"
  entrega: "distrato preenchido em duas vias pronto para assinatura, com as cláusulas da Res. CFC 1.590/2020 que a contadora escolheu, lista de pendências e carta de entrega de documentos com protocolo; o envio só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "distrato assinado pelas duas partes e protocolo de entrega dos documentos salvos na pasta do cliente, e baixa do cliente no Notion e no Asaas"
  reverificar_em: "2027-05-31"
  casos_de_borda:
    - "cliente com multa por rescisão antecipada"
    - "cliente inadimplente"
    - "cliente que some sem assinar"
    - "cliente que quer só transferir para outro contador"
    - "contrato sem cláusula de aviso prévio"
  caso_teste: "evaluations/casos/SOC-31.md"
  passa_para: "SOC-16 se for baixar a empresa, e financeiro para cancelar a cobrança no Asaas"
  executora: ac-societario
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, pare_se, fontes, meio, preparo, entrega, reverificar_em, caso_teste]
---

# SOC-31 · Modelo | Distrato de serviços contábeis

> **Como a IA ajuda neste POP:** preenche o distrato `modelos/SOC-31-distrato-servicos-contabeis.md` com o texto abaixo e, se a contadora decidir, as cláusulas que a Res. CFC 1.590/2020 pede (documentos, devolução, demonstrações e obrigações acessórias); prepara a carta de entrega de documentos e a notificação para quando o cliente não assina. Renúncia no Meus Clientes da Receita fica com a contadora. Envio só com o ok dela.

## Passo a passo (texto do POP da Day)

> **Objetivo:** formalizar o distrato do contrato de prestação de serviços profissionais entre o escritório contábil (contratada) e o cliente (contratante).

**Processo:** Distrato de contrato de prestação de serviços profissionais (contábeis)
**Departamento:** Legalização
**Tipo:** Modelo de documento · **Recorrência:** Saída de cliente
**Quando usar:** quando o cliente decide não continuar com o contrato de prestação de serviços contábeis
**Sistemas e portais:** não se aplica (documento para assinatura das duas partes)
**Fonte:** DOC - DISTRATO DE SERVIÇOS CONTÁBEIS.docx · Contabilidade Estruturada, Aula 16 (Legalização e mapeamento)

---

### Modelo

**DISTRATO DE CONTRATO DE PRESTAÇÃO DE SERVIÇOS PROFISSIONAIS**

**CONTRATADA:** ______, inscrita no CNPJ nº ______, situada a ______, CEP ______, na cidade de ______/__. Neste ato por sua representante legal Sra. ______, Contadora, portadora da Cédula de Identidade RG nº ______ SSP/__ e CRC ______.

**CONTRATANTE:** ______, inscrita no CNPJ nº ______, situada a ______, na cidade de ______/__. Neste ato por sua representante legal Sra. ______, portadora da Cédula de Identidade RG nº ______ SSP/__ e CPF nº ______.

Pelo presente Instrumento Particular, as partes acima devidamente qualificadas, doravante denominadas simplesmente **CONTRATANTE** e **CONTRATADA**, na melhor forma de direito, **distratam** a Prestação de Serviços Profissionais.

**CLÁUSULA PRIMEIRA** – A **CONTRATADA**, por força do instrumento ora distratado à Empresa, executou serviços até o mês de ______/____.

**CLÁUSULA SEGUNDA** – A **CONTRATANTE**, por razões internas e próprias, decidiu desistir da continuidade do Contrato até agora vigente.

**CLÁUSULA TERCEIRA** – As partes elegem o Foro da Comarca em ______ para dirimir eventuais litígios decorrentes do ora acordado.

Assim, as partes assinam o presente instrumento em 02 (duas) vias de igual teor.

______, __ de ______ de ____.

______________________________          ______________________________
**CONTRATADA**                            **CONTRATANTE**

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · dados reais tarjados no PDF · Aula 16 (Legalização e mapeamento)
