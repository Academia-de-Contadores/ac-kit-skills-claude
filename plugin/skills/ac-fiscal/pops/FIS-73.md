---
codigo: FIS-73
titulo: "POP | Emissão do parcelamento Refis"
departamento: Fiscal
skill_executora: ac-fiscal
nivel: E1
onda: 3
fonte_notion: c105eecff0088214ac288110a85ab28a
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "sempre que precisar emitir o DARF da parcela mensal de um cliente com parcelamento da Lei 12.996/2014"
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
    - documento: "mês da parcela"
      origem: contadora
      formato: "AAAA-MM"
      obrigatorio: true
      muda_resultado: true
    - documento: "CNPJ da empresa"
      origem: escritorio
      formato: "cadastro do cliente (cliente.json)"
      obrigatorio: true
      muda_resultado: false
    - documento: "valor do principal da parcela informado no demonstrativo"
      origem: portal
      formato: "valor lido pela contadora na tela do e-CAC"
      obrigatorio: true
      muda_resultado: true
    - documento: "comprovantes das parcelas anteriores"
      origem: cliente
      formato: "PDF ou registro de pagamento na tabela de controle"
      obrigatorio: false
      muda_resultado: true
    - documento: "contadora logada no e-CAC pelo acesso do procurador ou da empresa (nunca pedir senha)"
      origem: contadora
      formato: "sessão dela; a IA não entra"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "qual o mês da parcela?"
    - "as parcelas anteriores foram pagas?"
    - "o cliente quer antecipar parcelas com redução?"
    - "a parcela é de débito previdenciário administrado pela PGFN?"
  pare_se:
    - "há parcelas em atraso (o aviso do portal fala em rescisão pela falta de pagamento de 3 parcelas, consecutivas ou não); controle_parcelas.py aponta parcela vencida sem pagamento"
    - "o valor do principal da parcela não está claro"
    - "o parcelamento não é o da Lei 12.996/2014"
    - "o cliente pede antecipação de parcelas (a contadora decide fora do checklist)"
    - "qualquer acesso ao e-CAC (a contadora logada faz; nunca automatizar)"
  fontes:
    - id: "softwares:ECAC-04"
      sustenta: "lista de serviços do e-CAC: pagamentos e parcelamentos, onde fica o parcelamento especial da Lei 12.996/2014"
      observacao: "LACUNA DE FONTE OFICIAL: a Lei 12.996/2014 e as regras de rescisão não estão na base; o aviso de rescisão e o valor vêm da tela"
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026, art. 13: vedada automação nos serviços digitais da RFB; a contadora faz"
    - id: "softwares:ECAC-06"
      sustenta: "Termo de Uso da RFB, item 7.2.2: bots e scrapers vedados"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/controle_parcelas.py"
    dados: []
    descricao: "controle_parcelas.py confere na tabela a situação da conta, as parcelas vencidas sem pagamento e a parcela do mês, e registra valor e vencimento lidos do DARF emitido; não calcula juros nem o valor corrigido"
  meio:
    tipo: checklist
    caminho: "checklists/FIS-73.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar o DARF e a tabela de controle em Clientes/<cliente>/<AAAA-MM>/FIS-73/"
    - item: pasta_downloads
      para: "pegar o PDF do DARF que a contadora salvar"
    - item: certificado_login
      para: "a contadora entra no e-CAC com o certificado ou o gov.br dela, como procuradora ou pela empresa; a IA não entra"
    - item: cadastro_cliente
      para: "pegar o CNPJ e confirmar que o cliente tem parcelamento"
    - item: dado
      para: "tabela de controle das parcelas da Lei 12.996/2014"
      modelo: "modelos/FIS-69-parcelas.exemplo.csv"
  entrega: "DARF da parcela mensal emitido em PDF com tabela de controle (parcela, mês, principal, valor corrigido, situação) e mensagem pronta ao cliente; o envio e o pagamento só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora confere a tabela e o valor da tela e decide emitir; envio ao cliente e pagamento pedem novo ok"
  evidencia:
    - "PDF do DARF da parcela salvo na pasta de parcelamentos e tabela de controle atualizada no pacote"
  reverificar_em: null
  casos_de_borda:
    - "parcela atrasada com juros"
    - "antecipação de 12 prestações com redução"
    - "parcelamento com mais de uma modalidade (um DARF por modalidade)"
    - "empresa sem procurador cadastrado"
    - "mudança de procurador"
  caso_teste: "evaluations/casos/FIS-73.md"
  passa_para: "controle de pagamentos do cliente na ac-fiscal e FIS-68 (certidão, se o parcelamento regulariza a empresa)"
  executora: ac-fiscal
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, ato_externo, evidencia, casos_de_borda, passa_para]
---

# FIS-73 · POP | Emissão do parcelamento Refis

> **Como a IA ajuda neste POP:** a IA confere a tabela de parcelas com `controle_parcelas.py`, explica o checklist `checklists/FIS-73.md`, confere o valor que a contadora ler na tela e registra o DARF emitido. O e-CAC é da contadora, sem automação.

## Passo a passo (texto do POP da Day)

> **Objetivo:** emitir no e-CAC o DARF da parcela mensal do parcelamento da Lei 12.996/2014 (Refis) de débitos previdenciários administrados pela PGFN.

### Informações do processo

- **Processo:** emissão do DARF mensal do parcelamento Refis (Lei 12.996/2014)
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Por demanda
- **Quando usar:** sempre que precisar emitir o DARF da parcela mensal de um cliente com parcelamento da Lei 12.996/2014
- **Sistemas e portais:** e-CAC (Receita Federal), com o acesso do procurador ou da própria empresa
- **Fonte:** PDF - POP EMISSÃO DE REFIS.pdf · Contabilidade Estruturada, Aula 14 (Fiscal parte 3); POP\_EMISSO\_DE\_REFIS.pdf · POP do Fiscal que já estava no Notion (Time → POPs → Fiscal)

---

### Passo a passo

1. Acessar o link: [https://cav.receita.fazenda.gov.br/ecac/](https://cav.receita.fazenda.gov.br/ecac/)
2. Entrar no acesso do procurador correto ou diretamente no acesso da empresa da emissão.
   - A tela de entrada do e-CAC tem o quadro **Código de acesso** (CPF/CNPJ, código de acesso e senha) e o quadro **Acesso GOVBR** (Entrar com [gov.br](http://gov.br)).
3. No menu inicial, clicar em **Pagamentos e Parcelamentos**.
4. Selecionar **Pagamento/Parcelamento Lei 12.996/14-débitos até 31/12/2013** (no bloco **Parcelamentos Especiais**).
5. Selecionar **Emissão de Darf** (as outras opções são Acompanhamento de Pedidos, Impressão de Recibos, Consulta Mensagens da Caixa Postal e Extrato e Demonstrativos da Dívida Consolidada).
6. Selecionar a opção **Previdenciários** (em Débitos administrados pela PGFN → Parcelamento).
   - A tela avisa: "Acarretará a rescisão do parcelamento a falta de pagamento de 3 (três) parcelas, consecutivas ou não, ou de pelo menos 1 (uma) parcela estando pagas todas as demais" e "A impressão do Darf deve ser selecionada para cada modalidade mostrada abaixo".
7. Clicar em **Darf para Parcela Mensal** (a outra opção é o Darf para antecipação equivalente a, no mínimo, 12 prestações, com redução de pagamento à vista).
8. Selecionar o mês na tela **Emissão de Darf - Lei 12.996, de 2014** e clicar em **Continuar**.
9. Clicar em **Continuar** para emitir o DARF.
   - A tela mostra a parcela do mês, o valor corrigido para o mês de vencimento e o campo "Informe o valor correspondente ao principal da parcela", com os botões Continuar, Calcular e Voltar. As dicas para impressão pedem todas as margens da página em zero e papel A4.

> **Critério de conclusão:** o DARF da parcela mensal foi emitido.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · Aula 14 (Fiscal parte 3)
