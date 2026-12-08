---
codigo: FIS-69
titulo: "POP | Emissão da guia de parcelamento da dívida ativa"
departamento: Fiscal
skill_executora: ac-portais-governo
nivel: E3
onda: 3
fonte_notion: c855eecff00883ddb54b01b7d671ca3a
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "sempre que precisar emitir a guia de uma parcela do parcelamento simplificado da dívida ativa da União de um cliente"
  aplica_a:
    periodicidade: mensal
    meses: []
    dia_limite: null
    regimes: []
    condicoes: [tem_parcelamento]
  entradas:
    - documento: "tabela de controle das parcelas (negociação, modalidade, situação da conta, parcela, vencimento, valor, pagamento)"
      origem: escritorio
      formato: "CSV no modelo modelos/FIS-69-parcelas.exemplo.csv"
      obrigatorio: true
      muda_resultado: true
    - documento: "mês da parcela a emitir"
      origem: contadora
      formato: "AAAA-MM"
      obrigatorio: true
      muda_resultado: true
    - documento: "CNPJ do cliente devedor"
      origem: escritorio
      formato: "cadastro do cliente (cliente.json)"
      obrigatorio: true
      muda_resultado: false
    - documento: "acesso gov.br nível ouro do titular ou procuração da contadora (nunca pedir senha)"
      origem: contadora
      formato: "sessão dela; a IA não entra"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "qual a negociação e o mês da parcela?"
    - "a negociação está deferida?"
    - "as parcelas anteriores foram pagas?"
    - "o cliente quer antecipar parcelas?"
  pare_se:
    - "controle_parcelas.py apontar parcela vencida sem pagamento (risco de rescisão; a contadora decide)"
    - "a negociação não está deferida"
    - "o valor da prestação ou os juros divergem da tabela"
    - "o acesso gov.br não é nível ouro"
    - "qualquer passo no e-CAC ou na PGFN: modo guiado, a contadora clica"
  fontes:
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026, art. 13: vedada automação no e-CAC, porta de entrada do sistema da PGFN; modo guiado"
    - id: "softwares:ECAC-06"
      sustenta: "Termo de Uso da RFB, item 7.2.2: bots e scrapers vedados"
    - id: "softwares:ECAC-04"
      sustenta: "lista de serviços do e-CAC: dívida ativa da União, pagamento e parcelamento"
      observacao: "LACUNA DE FONTE OFICIAL: a norma do parcelamento e da transação na PGFN e as regras de rescisão não estão na base; vencimento e situação vêm da tela"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/controle_parcelas.py"
    dados: []
    descricao: "controle_parcelas.py confere na tabela a situação da conta, as parcelas vencidas sem pagamento e a parcela do mês, e registra valor e vencimento lidos da guia emitida; não calcula juros"
  meio:
    tipo: receita_portal
    caminho: "portais/fis-69-parcelamento-divida-ativa.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar a guia e a tabela de controle em Clientes/<cliente>/<AAAA-MM>/FIS-69/"
    - item: pasta_downloads
      para: "pegar o PDF da guia que a contadora emitir"
    - item: login_govbr
      para: "o titular ou a contadora entram no gov.br nível ouro e abrem o e-CAC; a IA não entra"
    - item: cadastro_cliente
      para: "pegar o CNPJ do devedor e confirmar que ele tem parcelamento"
    - item: dado
      para: "tabela de controle das parcelas da negociação"
      modelo: "modelos/FIS-69-parcelas.exemplo.csv"
  entrega: "tabela de controle conferida, receita lida com a contadora, guia da parcela salva em PDF e registrada na tabela, e mensagem ao cliente com valor e vencimento; o envio e o pagamento só depois do ok"
  ato_externo: true
  gate_humano: "a contadora confere a tabela e o demonstrativo e decide emitir; envio ao cliente e pagamento pedem novo ok"
  evidencia:
    - "PDF da guia da parcela e tabela de controle atualizada no pacote"
  reverificar_em: null
  casos_de_borda:
    - "parcela em atraso"
    - "vencimento no último dia útil do mês"
    - "parcelamento de terceiros"
    - "mais de um parcelamento do mesmo CNPJ"
    - "parcelamento previdenciário (outro fluxo)"
  caso_teste: "evaluations/casos/FIS-69.md"
  passa_para: "controle de pagamentos do cliente e FIS-68 (certidão, se o parcelamento regulariza a empresa)"
  executora: ac-portais-governo
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, ato_externo, evidencia, casos_de_borda, passa_para]
---

# FIS-69 · POP | Emissão da guia de parcelamento da dívida ativa

> **Como a IA ajuda neste POP:** a IA confere a tabela de parcelas com `controle_parcelas.py` (conta deferida, parcela em atraso, parcela do mês) e guia a contadora pela receita `portais/fis-69-parcelamento-divida-ativa.md` da ac-portais-governo em modo guiado: no e-CAC e na PGFN quem clica é ela.

## Passo a passo (texto do POP da Day)

> **Objetivo:** emitir a guia de pagamento da parcela do parcelamento simplificado não previdenciário da dívida ativa da União (DAU), entrando pelo e-CAC.

### Informações do processo

- **Processo:** emissão da guia de parcelamento da dívida ativa da União
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Por demanda
- **Quando usar:** sempre que precisar emitir a guia de uma parcela do parcelamento de dívida ativa da União de um cliente
- **Sistemas e portais:** e-CAC (Receita Federal) com acesso [Gov.br](http://Gov.br) nível Ouro e serviços da dívida ativa da PGFN
- **Fonte:** PDF - POP EMISSÃO GUIA DE PARCELAMENTO - DÍVIDA ATIVA.pdf · Contabilidade Estruturada, Aula 13 (Fiscal parte 2); POP\_EMISSAO\_DE\_PARCELAMENTO\_DIVIDA\_ATIVA.pdf · POP do Fiscal que já estava no Notion (Time → POPs → Fiscal)

---

### Passo a passo

1. Acessar o link: [https://cav.receita.fazenda.gov.br/ecac/](https://cav.receita.fazenda.gov.br/ecac/)
2. Ter o acesso [Gov.br](http://Gov.br) na modalidade Ouro.
   - Na tela de entrada do e-CAC, clicar em **Entrar com** [**gov.br**](http://gov.br) (quadro "Acesso GOVBR").
3. Clicar em **Dívida Ativa** → **Parcelamento Simplificado não Previdenciário DAU**.
   - No menu do e-CAC, a aba é **Dívida Ativa da União**; o link fica no bloco **Pagamento e Parcelamento**.
4. Clicar em **Emitir guia de pagamento**.
   - A tela mostra os serviços da dívida ativa em quadros (Consultar dívida ativa, Emitir guia de pagamento, Negociar dívida e outros).
5. Acessar a emissão.
   - Na tela **DARF/DAS de prestação**, clicar em **Emitir**. A própria tela avisa que, ao clicar em emitir, abre a tela de outro sistema.
   - A tela também explica que dá para emitir a prestação de negociações de terceiros informando o CPF/CNPJ do devedor e o número da conta de negociação, que aparece no campo "observações" do DARF/DAS das parcelas.
6. Preencher os campos:
   - CNPJ/CPF
   - Número do protocolo
7. Emitir a parcela.
   - Na janela **Cálculo e demonstrativo de emissão de Documento de Arrecadação**, conferir a parcela para emissão, o valor da prestação, o valor dos juros na prestação e o valor a ser amortizado na dívida, e clicar em **Emitir**.
   - A janela avisa que o documento de arrecadação será emitido com vencimento para o último dia útil do mês.

> **Critério de conclusão:** a guia da parcela foi emitida.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · Aula 13 (Fiscal parte 2)
