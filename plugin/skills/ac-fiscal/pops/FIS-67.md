---
codigo: FIS-67
titulo: "POP | Certidão de regularidade do FGTS"
departamento: Fiscal
skill_executora: ac-portais-governo
nivel: E3
onda: 1
fonte_notion: 3fe5eecff00883d898e2014da98fd8d6
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "quando for preciso o Certificado de Regularidade do FGTS (CRF) da empresa"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "pedido da certidão (CNPJ, motivo, data em que precisa valer)"
      origem: contadora
      formato: "CSV no modelo modelos/pedido-certidao.exemplo.csv"
      obrigatorio: true
      muda_resultado: true
    - documento: "CNPJ do cliente com 14 dígitos"
      origem: escritorio
      formato: "cadastro do cliente (cliente.json)"
      obrigatorio: true
      muda_resultado: true
  entrevista:
    - "para que será usada a certidão e até quando precisa valer?"
    - "a empresa tem funcionários e depósitos de FGTS em dia?"
    - "já houve certidão anterior irregular?"
  pare_se:
    - "a consulta mostra empresa irregular perante o FGTS (avisar a contadora e o DP antes de qualquer envio)"
    - "o site pedir captcha (a contadora resolve)"
    - "o CNPJ não é encontrado"
    - "controle_certidoes.py apontar validade que vence antes da data de uso"
  fontes:
    - id: "dp:dp-007"
      sustenta: "Lei 8.036/1990: regularidade perante o FGTS comprovada pelo Certificado de Regularidade (CRF) emitido pela Caixa"
      observacao: "compilada da base; artigos não relidos nesta frente. LACUNA DE FONTE OFICIAL para a página de consulta da Caixa e a validade do CRF, que se lê no próprio certificado"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/controle_certidoes.py"
    dados: []
    descricao: "controle_certidoes.py registra número, emissão e validade lidos do CRF, confere se a validade cobre a data de uso e avisa o vencimento"
  meio:
    tipo: receita_portal
    caminho: "portais/fis-67-crf-fgts.md"
  preparo:
    - item: navegador
      para: "consultar a regularidade do empregador no site da Caixa pelo navegador da contadora"
    - item: pasta_escritorio
      para: "guardar o CRF e o controle de certidões em Clientes/<cliente>/FIS-67/"
    - item: pasta_downloads
      para: "pegar o PDF do CRF aberto em Visualizar"
    - item: cadastro_cliente
      para: "pegar o CNPJ com 14 dígitos"
    - item: dado
      para: "motivo e data em que a certidão precisa valer"
      modelo: "modelos/pedido-certidao.exemplo.csv"
  entrega: "PDF do CRF salvo, registro com número e validade no controle de certidões e mensagem pronta ao cliente com a validade; o envio só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora confere número, validade e mensagem antes de mandar ao cliente"
  evidencia:
    - "PDF do CRF com número e validade e certidoes.json no pacote"
  reverificar_em: null
  casos_de_borda:
    - "empresa irregular com pendência de guia"
    - "empresa sem empregados"
    - "certidão perto de vencer"
    - "CNPJ com filiais"
    - "consulta pelo CEI ou CAEPF"
  caso_teste: "evaluations/casos/FIS-67.md"
  passa_para: "DP (se houver pendência de FGTS) e controle de certidões do cliente"
  executora: ac-portais-governo
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, ato_externo, evidencia, casos_de_borda, passa_para]
---

# FIS-67 · POP | Certidão de regularidade do FGTS

> **Como a IA ajuda neste POP:** a IA guia a consulta do CRF no site da Caixa pela receita `portais/fis-67-crf-fgts.md` da ac-portais-governo (o captcha é da contadora) e registra resultado, número e validade com `controle_certidoes.py`, que avisa quando a certidão vence antes da data de uso.

## Passo a passo (texto do POP da Day)

> **Objetivo:** tirar no site da Caixa o Certificado de Regularidade do FGTS (CRF) da empresa e abrir o documento para impressão.

### Informações do processo

- **Processo:** Emissão da certidão de regularidade do FGTS (CRF) da empresa
- **Departamento:** Fiscal e Departamento Pessoal
- **Tipo:** POP (passo a passo) · **Recorrência:** Por demanda
- **Quando usar:** quando for preciso a certidão de regularidade do FGTS da empresa
- **Sistemas e portais:** site da Caixa (Consulta Regularidade do Empregador)
- **Fonte:** PDF - PASSO A PASSO PARA TIRAR CERTIDÃO DE REGULARIDADE DO FGTS.pdf · Contabilidade Estruturada, Aula 14 (Fiscal parte 3); cópia na Aula 15 (Fiscal parte 4); versão em Word na Aula 07 (DP parte 4); POP\_TIRAR\_CERTIDO\_DE\_REGULARIDADE\_DO\_FGTS.pdf · POP do Fiscal que já estava no Notion

---

### Passo a passo

1. Entrar no link [https://consulta-crf.caixa.gov.br/consultacrf/pages/consultaEmpregador.jsf](https://consulta-crf.caixa.gov.br/consultacrf/pages/consultaEmpregador.jsf) ou pesquisar no Google “Consulta Regularidade do Empregador”.
2. Preencher o campo **Inscrição** com o número do CNPJ, com **CNPJ** em **Tipo de inscrição**.
   - A tela orienta: informar a inscrição da empresa (CNPJ ou CEI) somente com números e deixar a UF em branco; para inscrição CAEPF, informar o CEI vinculado; para consultar pelo CNPJ básico, informar também a UF do estabelecimento.
3. Deixar o campo **UF** sem preencher.
4. Preencher os caracteres que o site solicitar → **Consultar**.
5. Clicar em **Certificado de Regularidade do FGTS - CRF** (opção destacada em amarelo no print) para obter o certificado que comprova a regularidade da empresa.
   - Se a empresa estiver regular, a tela **Situação de Regularidade do Empregador** mostra a mensagem “A EMPRESA abaixo identificada está REGULAR perante o FGTS”, com a inscrição, a razão social e a data e hora da consulta.
6. Clicar em **Visualizar**, que abre a opção para impressão do documento.
   - A tela **Certificado de Regularidade do FGTS - CRF** mostra os dados da empresa, a **Validade** e o **Certificado Número**.

---

### Pontos de atenção

- Atenção: não preencher o campo UF.

> **Critério de conclusão:** o certificado foi aberto em Visualizar, pronto para impressão.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · dados reais tarjados no PDF · Aula 14 (Fiscal parte 3); cópias na Aula 15 e na Aula 07 (DP parte 4)
