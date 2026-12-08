---
codigo: FIS-60
titulo: "POP | Emissão de nota fiscal (NFA-e) na Receita Estadual do PR"
departamento: Fiscal
skill_executora: ac-notas-fiscais
nivel: E3
onda: 1
fonte_notion: dae5eecff0088208b8f0815ed0f4bb04
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "quando for preciso emitir uma nota fiscal de venda pelo portal da Receita Estadual do PR (NFA-e)"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: []
    condicoes: [comercio]
  entradas:
    - documento: "pedido da venda: destinatário (documento, nome, endereço), produto, quantidade, valor unitário, pagamento e frete"
      origem: cliente
      formato: "csv do modelo modelos/pedido-venda-nfa-e.exemplo.csv da ac-notas-fiscais, passado para o rascunho (modelos/FIS-60-rascunho-nfa-e.md)"
      obrigatorio: true
      muda_resultado: true
    - documento: "decisão da contadora: CFOP, NCM, indicador da IE do destinatário e consumidor final"
      origem: contadora
      formato: "anotada no rascunho"
      obrigatorio: true
      muda_resultado: true
    - documento: "cadastro do emitente: CNPJ, razão social e endereço"
      origem: escritorio
      formato: "cliente.json"
      obrigatorio: true
      muda_resultado: false
    - documento: "contadora logada no portal da Receita/PR (CPF e senha dela)"
      origem: contadora
      formato: "sessão no navegador da contadora"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "o destinatário é contribuinte do ICMS?"
    - "a venda é dentro ou fora do estado?"
    - "é consumidor final?"
    - "a operação é venda normal ou outra natureza?"
  pare_se:
    - "CFOP, NCM, indicador da IE ou consumidor final sem decisão da contadora no rascunho"
    - "operação diferente de venda normal (devolução, remessa, bonificação)"
    - "produto com ICMS-ST"
    - "venda para outro estado (conferir destino e ICMS com a contadora)"
    - "o cliente não tem atividade de venda no cadastro (a contadora confirma antes)"
    - "login, captcha, certificado, erro, aviso do portal ou tela diferente da receita"
    - "resumo da tela diferente do rascunho aprovado"
  fontes:
    - id: "fiscal:FIS-KB-057"
      sustenta: "esquemas XSD da NF-e modelo 55 (a NFA-e sai como NF-e): tags lidas por ler_nfe.py na conferência"
    - id: "fiscal:FIS-KB-058"
      sustenta: "MOC da NF-e: códigos dos campos da tela (indicador da IE, finalidade, presença do comprador, modalidade do frete, meio de pagamento 90)"
      vigencia: "MOC 7.0 vigente em 30/11/2026"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/ler_nfe.py"
    dados: []
    descricao: "o rascunho é preenchido pelo modelo, sem conta; ler_nfe.py confere o XML da NFA-e emitida (emitente, data, autorização e total)"
  meio:
    tipo: receita_portal
    caminho: "portais/receita-pr-nfa-e.md"
  preparo:
    - item: navegador
      para: "preencher e emitir a NFA-e no portal da Receita/PR pelo navegador da contadora"
    - item: login_portal
      para: "entrar no portal da Receita/PR com o CPF e a senha da contadora e deixar a sessão aberta"
    - item: cadastro_cliente
      para: "pegar CNPJ, razão social e endereço do emitente e conferir se ele tem atividade de venda"
    - item: pasta_escritorio
      para: "guardar rascunho, XML, DANFE e conferência em Clientes/<cliente>/<AAAA-MM>/FIS-60/"
    - item: pasta_downloads
      para: "pegar o XML e o DANFE da NFA-e, se o portal oferecer o download"
    - item: dado
      para: "pedido da venda: destinatário, produtos, quantidade, valor, pagamento e frete"
      modelo: "modelos/pedido-venda-nfa-e.exemplo.csv"
    - item: dado
      para: "decisão da contadora no rascunho: CFOP, NCM, indicador da IE e consumidor final"
      modelo: "modelos/FIS-60-rascunho-nfa-e.md"
  entrega: "rascunho da NFA-e com as abas Identificação da Nota, Produtos, Forma de Pagamento e Transporte, com CFOP e NCM decididos pela contadora; depois do ok, a nota emitida pela IA no navegador da contadora, com XML e DANFE e a conferência do XML"
  ato_externo: true
  gate_humano: "a contadora aprova o rascunho e escreve o ok nele antes de qualquer clique em Emitir; a IA confere o resumo da tela com o rascunho"
  evidencia:
    - "rascunho com o ok da contadora"
    - "XML e DANFE da NFA-e salvos na pasta do cliente, com o número e a data"
    - "conferencia-xml.json do ler_nfe.py"
  reverificar_em: null
  casos_de_borda:
    - "venda para fora do estado"
    - "destinatário estrangeiro"
    - "venda com frete"
    - "cliente de ICMS-ST"
    - "nota a cancelar logo depois de emitida"
    - "MEI que vende mercadoria de vez em quando"
  caso_teste: "evaluations/casos/FIS-60.md"
  passa_para: "FIS-30 (se houver ICMS-ST) e escrituração do mês do cliente"
  executora: ac-notas-fiscais
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, meio, preparo, entrega, evidencia, casos_de_borda, passa_para]
---

# FIS-60 · POP | Emissão de nota fiscal (NFA-e) na Receita Estadual do PR

> **Como a IA ajuda neste POP:** a IA preenche o rascunho da NFA-e (`modelos/FIS-60-rascunho-nfa-e.md`), deixa CFOP, NCM e indicador da IE para a contadora decidir e, depois do ok escrito no rascunho, preenche e emite no portal pelo navegador dela (receita `portais/receita-pr-nfa-e.md`); confere o XML com `ler_nfe.py`.

## Passo a passo (texto do POP da Day)

> **Objetivo:** emitir nota fiscal pelo portal da Receita Estadual do PR (Receita/PR), do login até o botão Emitir.

### Informações do processo

- **Processo:** Emissão de nota fiscal (NFA-e) no portal Receita/PR
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Por demanda
- **Quando usar:** quando for preciso emitir uma nota fiscal de venda pelo portal da Receita Estadual do PR
- **Sistemas e portais:** Receita/PR (Receita Estadual do PR), consulta de CNPJ da Receita Federal e Sintegra do PR
- **Fonte:** POP\_EMITIR\_NOTA\_RECEITA\_PR.pdf · POP do Fiscal que já estava no Notion (Time → POPs → Fiscal)

---

### Passo a passo

1. Acessar o link: [https://receita.pr.gov.br/login](https://receita.pr.gov.br/login)
2. Fazer o login: no primeiro campo, informar o seu CPF; no segundo, a senha. Clicar em **Login**.
3. No menu do canto esquerdo, clicar em **NFA-e MEI e NFA-e (Modelo 55)** → **Emissão**.
4. Na tela com os dados do emitente (Nome/Razão Social, CNPJ e endereço), clicar em **Avançar**.
5. Preencher os dados do cliente (destinatário). Para ter as informações, consultar o CNPJ no link: [https://solucoes.receita.fazenda.gov.br/Servicos/cnpjreva/cnpjreva\_solicitacao.asp](https://solucoes.receita.fazenda.gov.br/Servicos/cnpjreva/cnpjreva_solicitacao.asp)
   - Em **Tipo de Documento**, marcar **CPF**, **CNPJ** ou **Identificação Estrangeira** e preencher o documento, o **Nome/Razão Social** e o endereço (**País**, **CEP**, **Logradouro**, **UF**, **Município** e **Bairro**). Os campos com \* são obrigatórios.
6. Em **Indicador da IE do Destinatário**, selecionar **Contribuinte ICMS** caso a empresa tenha inscrição estadual (consulta no Sintegra: [http://www.sintegra.fazenda.pr.gov.br/sintegra/](http://www.sintegra.fazenda.pr.gov.br/sintegra/)). Caso a empresa não seja contribuinte, selecionar **Não contribuinte**.
   - Com **1 - Contribuinte ICMS**, a tela pede a **Inscrição Estadual** do destinatário.
   - Depois, clicar em **Avançar**.
7. Na aba **Identificação da Nota**, preencher conforme o print:
   - **Natureza da Operação:** Venda
   - **Tipo de Operação:** 1 - Saída
   - **Destino da Operação:** 1 - Operação Interna
   - **Finalidade da Emissão:** 1 - NF-e normal
   - **Indicador de Presença do Comprador:** 0 - Não se aplica
   - **Data de Entrada/Saída diferente da data de emissão?** Não
   - **Consumidor final?** Sim
   - **Existe intermediador da operação?** Não
   - **Documentos Fiscais Referenciados:** Não
   - **Possui autorização para obter XML?** Não
8. Na aba **Produtos**, preencher a descrição do produto, a quantidade e o valor unitário conforme a venda:
   - **CFOP:** 5102 para venda dentro do estado / 6102 para venda fora do estado (no print, “5102 - Venda de mercadoria adquirida ou recebida de terceiros”)
   - **NCM:** conforme o produto
   - A tela também pede **Código do Produto** e **Unidade Comercial** (no print, 1 e UN).
9. Na aba **Forma de Pagamento**, adicionar a forma de pagamento conforme a venda. Caso não queira informar, preencher com **Sem pagamento**.
   - No print: janela **Nova Forma de Pagamento** → **Meio de Pagamento** “90 - Sem pagamento” → **Salvar**.
10. Na aba **Transporte**, preencher a **Modalidade do Frete** como **9 - Sem Ocorrência de Transporte** e clicar em **Avançar**.
11. Na tela de resumo (produtos, transporte e total da nota), clicar em **Emitir**.

> **Critério de conclusão:** a nota está emitida depois do clique em **Emitir**, na tela de resumo.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · POP do Fiscal que já estava no Notion
