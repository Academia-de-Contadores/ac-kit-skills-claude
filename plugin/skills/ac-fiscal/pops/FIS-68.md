---
codigo: FIS-68
titulo: "POP | Certidão negativa de débitos federais"
departamento: Fiscal
skill_executora: ac-fiscal
nivel: E1
onda: 1
fonte_notion: 09c5eecff008821fb9bf818b62b63ad7
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "quando for preciso a certidão de débitos relativos a tributos federais e à dívida ativa da União da empresa"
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
    - documento: "PDF da certidão ou tela do resultado, salvos pela contadora"
      origem: contadora
      formato: "PDF ou print"
      obrigatorio: false
      muda_resultado: true
  entrevista:
    - "para que será usada a certidão e até quando precisa valer?"
    - "a empresa tem declarações em atraso ou parcelamento?"
    - "já teve certidão positiva ou com efeito de negativa?"
  pare_se:
    - "a tela diz que as informações são insuficientes para emitir pela internet (a contadora consulta as pendências no e-CAC)"
    - "a certidão sai positiva ou com efeito de negativa (a contadora avalia)"
    - "o CNPJ não é encontrado"
    - "controle_certidoes.py apontar validade que vence antes da data de uso"
    - "qualquer passo no portal da Receita: a contadora faz; a IA não entra"
  fontes:
    - id: "comum:RFB-30"
      sustenta: "serviço gov.br da certidão de regularidade fiscal perante a Fazenda Nacional (CND, CPEND e CPD conjunta RFB e PGFN)"
    - id: "softwares:ECAC-04"
      sustenta: "lista de serviços do e-CAC: consulta das pendências quando a certidão não sai"
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026, art. 13: vedada automação nos serviços digitais da RFB"
    - id: "softwares:ECAC-06"
      sustenta: "Termo de Uso da RFB, item 7.2.2: bots e scrapers vedados"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/controle_certidoes.py"
    dados: []
    descricao: "controle_certidoes.py registra o resultado (negativa, efeito de negativa, positiva ou insuficiente), o código de controle e a validade lidos da certidão e confere a data de uso"
  meio:
    tipo: checklist
    caminho: "checklists/FIS-68.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar a certidão e o controle de certidões em Clientes/<cliente>/FIS-68/"
    - item: pasta_downloads
      para: "pegar o PDF da certidão que a contadora salvar"
    - item: cadastro_cliente
      para: "pegar o CNPJ com 14 dígitos"
    - item: dado
      para: "motivo e data em que a certidão precisa valer"
      modelo: "modelos/pedido-certidao.exemplo.csv"
  entrega: "certidão registrada no controle (resultado, código, validade) e mensagem pronta ao cliente; quando não sai, registro da pendência para a contadora; o envio só depois do ok"
  ato_externo: true
  gate_humano: "a contadora emite a certidão e confere o registro e a mensagem antes de mandar ao cliente"
  evidencia:
    - "PDF da certidão com código de controle e validade, ou registro da pendência, e certidoes.json no pacote"
  reverificar_em: null
  casos_de_borda:
    - "empresa com parcelamento em dia (certidão com efeito de negativa)"
    - "pendência de declaração não entregue"
    - "débito de matriz e filiais"
    - "empresa MEI"
    - "certidão perto de vencer"
  caso_teste: "evaluations/casos/FIS-68.md"
  passa_para: "regularização da pendência pela contadora (FIS-69, se houver parcelamento da dívida ativa) e controle de certidões"
  executora: ac-fiscal
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, ato_externo, evidencia, casos_de_borda, passa_para]
---

# FIS-68 · POP | Certidão negativa de débitos federais

> **Como a IA ajuda neste POP:** a contadora emite a certidão federal pelo checklist `checklists/FIS-68.md`; a IA lê o resultado, registra código e validade com `controle_certidoes.py` e redige a mensagem ao cliente. Serviço da Receita e da PGFN, sem automação.

## Passo a passo (texto do POP da Day)

> **Objetivo:** tirar no site da Receita Federal a certidão negativa de débitos federais da empresa e imprimir ou salvar em PDF.

### Informações do processo

- **Processo:** Emissão da certidão negativa de débitos relativos aos tributos federais e à Dívida Ativa da União (pessoa jurídica)
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Por demanda
- **Quando usar:** quando for preciso a certidão negativa de débitos federais da empresa
- **Sistemas e portais:** site da Receita Federal (emissão de certidão de pessoa jurídica)
- **Fonte:** PDF - POP PASSO A PASSO PARA TIRAR CERTIDÃO NEGATIVA DE DÉBITOS FEDERAL.pdf · Contabilidade Estruturada, Aula 15 (Fiscal parte 4); POP\_TIRAR\_CERTIDO\_NEGATIVA\_DE\_DEBITOS\_FEDERAL.pdf · POP do Fiscal que já estava no Notion

---

### Passo a passo

1. Acessar o link [https://solucoes.receita.fazenda.gov.br/Servicos/certidaointernet/PJ/Emitir](https://solucoes.receita.fazenda.gov.br/Servicos/certidaointernet/PJ/Emitir) ou pesquisar no Google “Certidão negativa de débitos federal pessoa jurídica”.
   - No resultado do Google, o link destacado no print é **Servicos/certidaointernet/PJ/Emitir**, do site [fazenda.gov.br](http://fazenda.gov.br).
2. Preencher o CNPJ da empresa no campo **Informe o CNPJ** → **Consultar**.
   - A tela **Certidão de Débitos Relativos a Créditos Tributários Federais e à Dívida Ativa da União** → **Emissão da Certidão** avisa que o número do CNPJ deve ser informado com os 14 dígitos numéricos.
3. Conferir a tela que aparece depois da consulta.
   - Tela **Resultado da Consulta**, dizendo que as informações disponíveis na Receita Federal sobre o contribuinte são insuficientes para a emissão de certidão pela internet: a empresa tem pendências com a Receita Federal, que podem ser declarações ou até mesmo débitos de impostos. A própria tela indica consultar a situação fiscal no e-CAC.
   - Tela da **Certidão Negativa de Débitos Relativos aos Tributos Federais e à Dívida Ativa da União**: não tem nada pendente, e essa é a certidão negativa.
4. Imprimir a certidão negativa ou salvar em PDF.

---

> **Critério de conclusão:** a certidão negativa apareceu na tela e foi impressa ou salva em PDF.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · Aula 15 (Fiscal parte 4)
