---
codigo: FIS-48
titulo: "POP | EFD-Reinf do prestador de serviço (INSS retido na construção civil)"
departamento: Fiscal
skill_executora: ac-fiscal
nivel: E1
onda: 2
fonte_notion: 6385eecff00883b08a39019d1c2f2770
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "na competência em que a empresa prestou serviço de construção civil com INSS retido"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: []
    condicoes: [sofre_retencao]
  entradas:
    - documento: "competência (mês e ano)"
      origem: contadora
      formato: AAAA-MM
      obrigatorio: true
      muda_resultado: true
    - documento: "notas de serviço de construção civil com INSS retido, escrituradas no Domínio"
      origem: sistema
      formato: "escrituração no Domínio"
      obrigatorio: true
      muda_resultado: true
    - documento: "número do CNO da obra"
      origem: cliente
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: "valor do INSS retido e base de cálculo de cada nota"
      origem: cliente
      formato: "planilha (CSV)"
      obrigatorio: true
      muda_resultado: true
    - documento: "contadora logada no Domínio"
      origem: contadora
      formato: "sessão aberta pela contadora"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "qual a competência e a obra (CNO)?"
    - "as notas de saída do mês estão todas escrituradas?"
    - "o tomador reteve o INSS em todas as notas?"
    - "há mais de uma obra no mês?"
  pare_se:
    - "faltar o número do CNO da obra"
    - "o valor retido na nota não bate com o importado do Domínio"
    - "o evento deu erro em Consultar Envio"
    - "a competência já foi fechada na Reinf (reabertura é com a contadora)"
    - "qualquer acesso ao e-CAC (a contadora logada faz; nunca automatizar)"
  fontes:
    - id: "fiscal:FIS-KB-055"
      sustenta: "página dos manuais da EFD-Contribuições e da EFD-Reinf"
      observacao: "a base só tem o link; manual não aberto"
    - id: "fiscal:FIS-KB-065"
      sustenta: "portal do SPED com os programas e os leiautes da EFD-Reinf"
    - id: "fiscal:FIS-KB-011"
      sustenta: "Agenda Tributária da RFB: vencimento de cada tributo federal no mês, conferido antes de marcar a data na guia"
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação"
    - id: "softwares:ECAC-06"
      sustenta: "Termo de Uso da RFB, item 7.2: condutas vedadas, entre elas robôs e contornar procuração; por isso a IA prepara e a contadora clica no sistema da Receita"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/conferir_valores.py"
    dados: []
    descricao: "confere o INSS retido de cada nota contra o importado no Domínio (conferir_valores.py)"
  meio:
    tipo: checklist
    caminho: "checklists/FIS-48.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar a tabela por obra e a tela de Consultar Envio em Clientes/<cliente>/<AAAA-MM>/FIS-48/"
    - item: cadastro_cliente
      para: "ler o CNPJ e confirmar que o cliente sofre retenção"
    - item: dominio_aberto
      para: "conferir as notas importadas e gerar os eventos da Reinf no Domínio"
    - item: dado
      para: "notas com INSS retido por obra (CNO, nota, valor na nota e no Domínio)"
      modelo: "modelos/FIS-48-reinf-obras.exemplo.csv"
  entrega: "tabela por obra (CNO, notas, base, INSS retido) conferida contra o apurado no Domínio e conferência do envio da Reinf pronta para a contadora enviar; o envio só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora confere a tabela por obra e envia a Reinf ela mesma; a IA não entra no e-CAC nem envia evento"
  evidencia:
    - "tela de Consultar Envio com os eventos R-2020 e R-2099 em Sucesso, salva na pasta do cliente com a competência"
  reverificar_em: null
  casos_de_borda:
    - "mais de uma obra no mês"
    - "nota cancelada ou substituída"
    - "retenção de INSS menor ou maior que a esperada"
    - "competência sem notas (apenas fechamento)"
    - "obra sem CNO"
  caso_teste: "evaluations/casos/FIS-48.md"
  passa_para: "FIS-35 (se o cliente também é tomador) e fechamento do mês do cliente na ac-fiscal"
  executora: ac-fiscal
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, gate_humano, evidencia, casos_de_borda, caso_teste, passa_para]
---

# FIS-48 · POP | EFD-Reinf do prestador de serviço (INSS retido na construção civil)

> **Como a IA ajuda neste POP:** a IA monta a tabela por obra (CNO, notas, base e INSS retido) e confere o valor da nota com o importado no Domínio (conferir_valores.py). O envio e a consulta dos eventos ficam com a contadora, sem automação; a IA lê a tela de Consultar Envio que ela salvar.

## Passo a passo (texto do POP da Day)

> **Objetivo:** enviar pelo Domínio a EFD-Reinf do prestador de serviço com INSS retido em obra de construção civil, informando o CNO da obra.

### Informações do processo

- **Processo:** EFD-Reinf do prestador de serviço: INSS retido em obra de construção civil, no Domínio
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Mensal
- **Quando usar:** na competência em que a empresa prestou serviço de construção civil com INSS retido
- **Sistemas e portais:** Domínio (módulo Fiscal), com envio da EFD-Reinf
- **Fonte:** POP\_EFD\_REINF\_PRESTADOR.pdf · POP do Fiscal que já estava no Notion (Time → POPs → Fiscal)

---

### Passo a passo

1. Acessar o sistema Domínio Fiscal → **Relatórios** → **Informativos** → **Federais** → **EFD-Reinf** → **Enviar Arquivos**.
2. Na janela **EFD-Reinf - Envio de Arquivos**, preencher a competência desejada em **Mês/Ano**.
3. Clicar em **INSS-RET Construção Civil**.
4. Na janela **INSS Retido em Obra de Construção Civil**, aba **Serviços Prestados**, clicar em **Importar** (ao lado do valor do imposto apurado nas notas de saída/serviço).
5. Preencher o **Número do CNO** da obra no detalhamento, clicar em **OK** e depois em **Enviar**.
6. Em 5 minutos, consultar o envio do arquivo em **Consultar Envio**.
   - Na janela **EFD-Reinf - Consulta Envio dos Arquivos**, a coluna **Situação** mostra o resultado de cada evento (no print, R-2020 e R-2099 com **Sucesso**).

> **Critério de conclusão:** o envio está concluído quando, em Consultar Envio, os eventos aparecem com a situação Sucesso, como no print.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · dados reais tarjados no PDF · POP do Fiscal que já estava no Notion
