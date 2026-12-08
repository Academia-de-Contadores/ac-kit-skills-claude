---
codigo: FIS-54
titulo: "POP | DARF das quotas do IRPF"
departamento: Fiscal
skill_executora: ac-integra-contador
nivel: A
onda: 2
fonte_notion: 8265eecff00883b9a8fe8123a63a8ef0
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "quando for preciso o DARF de uma quota do Imposto de Renda Pessoa Física"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "CPF do cliente"
      origem: cliente
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: "ano da declaração (por exemplo, IRPF 2023)"
      origem: cliente
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: "número da quota e data em que o cliente pretende pagar"
      origem: cliente
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: "acesso do cliente: o cliente logado, e-CPF ou procuração (nunca pedir senha do gov.br)"
      origem: cliente
      formato: "resposta do cliente"
      obrigatorio: true
      muda_resultado: false
    - documento: "contadora logada no e-CAC"
      origem: contadora
      formato: "sessão aberta pela contadora"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "de qual ano e qual quota?"
    - "em que data o cliente pagará?"
    - "a quota está em dia, vencida ou a vencer?"
    - "o cliente quer alterar o número de quotas?"
  pare_se:
    - "a quota está vencida (conferir juros e multa antes)"
    - "o cliente quer alterar quotas e não sabe o efeito"
    - "a declaração não aparece processada"
    - "seria preciso a senha do gov.br do cliente"
    - "qualquer acesso ao e-CAC (a contadora logada faz; nunca automatizar)"
  fontes:
    - id: "fiscal:FIS-KB-022"
      sustenta: "Lei 9.250/1995 (IRPF): rendimentos, deduções e declaração da pessoa física; Lei 9.249/1995 (IRPJ e CSLL)"
      vigencia: "compiladas, em vigor"
    - id: "fiscal:FIS-KB-011"
      sustenta: "Agenda Tributária da RFB: vencimento de cada tributo federal no mês, conferido antes de marcar a data na guia"
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação"
    - id: "softwares:ECAC-06"
      sustenta: "Termo de Uso da RFB, item 7.2: condutas vedadas, entre elas robôs e contornar procuração; por isso a IA prepara e a contadora clica no sistema da Receita"
    - id: "fiscal:FIS-KB-019"
      sustenta: "documentação do Integra Contador por serviço (PGMEI, PGDASD, PARCSN, PARCMEI, SICALC, DCTFWEB, MIT), para a troca do checklist pela API quando a AC contratar"
    - id: "softwares:IC-01"
      sustenta: "catálogo de serviços do Integra Contador (idSistema e idServico) para conferir qual serviço da API substitui este checklist"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica (o valor da quota com juros vem do e-CAC)"
  meio:
    tipo: checklist
    caminho: "checklists/FIS-54.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar o DARF da quota e a mensagem ao cliente em Clientes/<cliente>/<AAAA-MM>/FIS-54/"
    - item: dado
      para: "pedido da quota: cliente, CPF, ano da declaração, quota, data de pagamento e acesso"
      modelo: "modelos/FIS-54-quota.exemplo.csv"
  entrega: "DARF da quota gerado no e-CAC com a data de pagamento escolhida, em PDF renomeado com cliente, ano e quota, e mensagem pronta com valor e vencimento; o envio ao cliente só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora confere o quadro preparado, entra no sistema da Receita com o login dela e transmite ou emite ela mesma; a IA não entra no sistema"
  evidencia:
    - "PDF do DARF da quota salvo na pasta do cliente com data de pagamento e comprovante do pagamento quando o cliente enviar"
  reverificar_em: "2027-02-01"
  casos_de_borda:
    - "quota vencida"
    - "data de pagamento depois da data máxima de impressão"
    - "quitação de todas as quotas de uma vez"
    - "cliente com mais de uma declaração em aberto"
    - "débito em malha"
  caso_teste: "evaluations/casos/FIS-54.md"
  passa_para: "controle de pagamentos do cliente e FIS-20 (pós-envio)"
  executora: ac-integra-contador
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, gate_humano, evidencia, reverificar_em, casos_de_borda, caso_teste, passa_para]
---

# FIS-54 · POP | DARF das quotas do IRPF

> **Como a IA ajuda neste POP:** a IA confere o pedido (CPF, ano, quota e data), avisa se a quota está vencida, deixa o checklist para a contadora gerar o DARF no e-CAC logada e, depois, renomeia o PDF e escreve a mensagem com valor e vencimento. Nunca pede a senha do gov.br e não entra no e-CAC.

## Passo a passo (texto do POP da Day)

> **Objetivo:** tirar no e-CAC o DARF da quota do Imposto de Renda Pessoa Física, escolhendo a data de pagamento.

### Informações do processo

- **Processo:** Emissão do DARF de quota do Imposto de Renda Pessoa Física pelo e-CAC
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Anual
- **Quando usar:** quando for preciso o DARF de uma quota do Imposto de Renda Pessoa Física
- **Sistemas e portais:** e-CAC (Receita Federal) e [gov.br](http://gov.br) (CPF e senha ou certificado digital)
- **Fonte:** PDF - POP MANUAL COMO TIRAR DARF E QUOTA IRPF.pdf · Contabilidade Estruturada, Aula 15 (Fiscal parte 4)

---

### Passo a passo

1. Acessar o link [https://cav.receita.fazenda.gov.br/ecac/](https://cav.receita.fazenda.gov.br/ecac/).
2. Ir em **Entrar com** [**gov.br**](http://gov.br), no quadro **Acesso** [**gov.br**](http://gov.br).
3. Colocar seu CPF e a senha cadastrada, ou entrar com certificado digital (se houver).
   - Na tela **Identifique-se no** [**gov.br**](http://gov.br) **com**, o CPF vai em **Número do CPF** → **Continuar**; o certificado fica em **Outras opções de identificação** → **Seu certificado digital**.
4. Clicar, no canto esquerdo, em **Meu Imposto de Renda**, em **Serviços em destaque**.
5. Selecionar o ano desejado (no exemplo, **IRPF 2023**, com situação “Processada”).
6. Clicar em **Consultar Débitos, Emitir DARF e Alterar Quotas**, em **Serviços Disponíveis**.
7. Tirar a cópia desejada da sua quota no ícone de impressora da coluna **DARF Quota**.
   - A tabela mostra as colunas **Situação** (no exemplo, Liquidado e A vencer), **Pagamentos** e **DARF Quota**; o print destaca a quota “A vencer”.
8. Escolher a data para pagamento em **Data de Pagamento do DARF** → **Gerar**.
   - A janela **Geração de DARF** mostra também a **Data Máxima para impressão do DARF**.

---

> **Critério de conclusão:** o DARF da quota foi gerado com a data de pagamento escolhida.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · Aula 15 (Fiscal parte 4)
