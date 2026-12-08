---
codigo: FIS-35
titulo: "POP | Guia do INSS do tomador de serviço"
departamento: Fiscal
skill_executora: ac-fiscal
nivel: E1
onda: 3
fonte_notion: 2c65eecff00882d7bb43017ad02bd6b6
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "quando o cliente tomador recebe nota de serviço com retenção de INSS e precisa informar a EFD-Reinf e emitir o DARF pela DCTFWeb"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: []
    condicoes: [retem_tributos]
  entradas:
    - documento: "planilha das notas tomadas com retenção (prestador, série, número, data, valor bruto, base, retenção, obra, CPRB, Simples)"
      origem: cliente
      formato: "CSV no modelo modelos/FIS-35-notas-tomadas.exemplo.csv, a partir da nota (PDF ou XML)"
      obrigatorio: true
      muda_resultado: true
    - documento: "competência"
      origem: contadora
      formato: "AAAA-MM"
      obrigatorio: true
      muda_resultado: true
    - documento: "dados do administrador do tomador para o cadastro na EFD-Reinf (CPF, nome, telefone, e-mail)"
      origem: cliente
      formato: "CSV no modelo modelos/FIS-35-cadastro-reinf.exemplo.csv"
      obrigatorio: false
      muda_resultado: false
    - documento: "contadora logada no e-CAC com o perfil de procuradora do CNPJ do tomador"
      origem: contadora
      formato: "sessão dela; a IA não entra"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "o serviço foi em obra de construção civil?"
    - "o prestador é contribuinte da CPRB ou do Simples?"
    - "o tomador já tem cadastro na EFD-Reinf?"
    - "já existe DCTFWeb em andamento da competência com outros débitos?"
  pare_se:
    - "conferir_retencao_inss.py devolver pendência: retenção que não bate com base x 11%, nota fora da competência, nota repetida"
    - "é obra de construção civil ou prestador da CPRB (a contadora decide)"
    - "o cadastro na EFD-Reinf não existe e faltam os dados do administrador"
    - "a DCTFWeb tem outros débitos além do INSS do tomador"
    - "qualquer passo no e-CAC: a contadora faz; a IA não entra nem clica"
  fontes:
    - id: "dp:dp-008"
      sustenta: "Lei 8.212/1991, art. 31: retenção de 11% do valor bruto da nota na cessão de mão de obra"
      observacao: "a página do Planalto não abriu deste ambiente; percentual na tabela datada dados/retencao-inss-2026.json"
    - id: "dp:dp-042"
      sustenta: "IN RFB 2.110/2022: serviços sujeitos à retenção, base, deduções e dispensas"
      observacao: "não lida nesta frente; deduções e dispensas ficam com a contadora"
    - id: "dp:dp-103"
      sustenta: "EFD-Reinf: manual do usuário (cadastro do contribuinte, evento de serviços tomados, fechamento)"
    - id: "comum:dp-030"
      sustenta: "DCTFWeb: manual de orientação (vinculação dos débitos e emissão do DARF)"
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026, art. 13: vedada automação no e-CAC; a contadora faz"
    - id: "softwares:ECAC-06"
      sustenta: "Termo de Uso da RFB, item 7.2.2: bots e scrapers vedados nos serviços digitais da RFB"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/conferir_retencao_inss.py"
    dados: ["dados/retencao-inss-2026.json"]
    descricao: "conferir_retencao_inss.py confere a retenção de cada nota (base x percentual da tabela datada), agrupa por prestador e monta o quadro dos campos do evento de serviços tomados da EFD-Reinf e do fechamento"
  meio:
    tipo: checklist
    caminho: "checklists/FIS-35.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar o quadro, os recibos da Reinf e da DCTFWeb e o DARF em Clientes/<cliente>/<AAAA-MM>/FIS-35/"
    - item: pasta_downloads
      para: "pegar os recibos e o DARF que a contadora baixar do e-CAC"
    - item: certificado_login
      para: "a contadora entra no e-CAC com o certificado dela e troca o perfil para o CNPJ do tomador; a IA não entra"
    - item: cadastro_cliente
      para: "conferir o CNPJ do tomador e se ele retém tributos"
    - item: dado
      para: "notas de serviço tomado com retenção de INSS do mês"
      modelo: "modelos/FIS-35-notas-tomadas.exemplo.csv"
    - item: dado
      para: "administrador do tomador para o cadastro na EFD-Reinf, quando ainda não há cadastro"
      modelo: "modelos/FIS-35-cadastro-reinf.exemplo.csv"
      obrigatorio: false
  entrega: "quadro dos campos da EFD-Reinf (prestador, notas, base, retenção, fechamento) conferido pelo script e checklist preenchido para a contadora lançar, assinar, transmitir e emitir o DARF; nada é enviado pela IA"
  ato_externo: true
  gate_humano: "a contadora confere o quadro e dá o ok antes de enviar o evento, antes de transmitir a DCTFWeb e antes de emitir o DARF; quem clica é ela"
  evidencia:
    - "quadro-reinf.json no pacote"
    - "recibo da EFD-Reinf, recibo da DCTFWeb e DARF no valor da retenção, salvos pela contadora na pasta do cliente"
  reverificar_em: "2027-01-04"
  casos_de_borda:
    - "mais de uma nota do mesmo prestador na competência"
    - "retenção com valor diferente do esperado"
    - "prestador do Simples (conferir se há retenção)"
    - "competência já fechada na Reinf (reabertura)"
    - "tomador condomínio ou sem cadastro"
  caso_teste: "evaluations/casos/FIS-35.md"
  passa_para: "controle de pagamentos e fechamento do mês do cliente"
  executora: ac-fiscal
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, ato_externo, evidencia, casos_de_borda, passa_para]
---

# FIS-35 · POP | Guia do INSS do tomador de serviço

> **Como a IA ajuda neste POP:** a IA confere as notas tomadas com `conferir_retencao_inss.py` (11% sobre a base, obra, CPRB e Simples) e monta o quadro do evento da Reinf. Reinf, DCTFWeb e DARF são da Receita Federal: a contadora faz tudo no e-CAC pelo checklist `checklists/FIS-35.md`, sem automação (IN RFB 2.320/2026, art. 13).

## Passo a passo (texto do POP da Day)

> **Objetivo:** emitir a guia do INSS do tomador de serviço, informando a nota na EFD-Reinf e gerando o DARF pela DCTFWeb.

### Informações do processo

- **Processo:** Guia do INSS retido pelo tomador de serviço (EFD-Reinf e DCTFWeb)
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Por demanda
- **Quando usar:** quando o cliente tomador (no exemplo do documento, um condomínio) recebe nota de serviço com retenção de INSS e precisa emitir a guia
- **Sistemas e portais:** e-CAC, [gov.br](http://gov.br), certificado digital, EFD-Reinf e DCTFWeb
- **Fonte:** PDF - MANUAL GUIA INSS TOMADOR.pdf · Contabilidade Estruturada, Aula 12 (Fiscal parte 1)

---

### Passo a passo

1. Acessar o link [https://cav.receita.fazenda.gov.br/ecac/](https://cav.receita.fazenda.gov.br/ecac/).
2. Clicar em **Entrar com** [**gov.br**](http://gov.br).
3. Escolher **Seu certificado digital** e selecionar o certificado da administradora.
4. Clicar em **Trocar perfil de acesso** → **Procurador de pessoa jurídica - CNPJ** → colocar o CNPJ do condomínio → **Alterar**.
5. Ir em **Declarações e Demonstrativos** → **SPED** → **Acessar EFD-Reinf**.
6. Ir em **Informações Cadastrais** → **Cadastro do Contribuinte** → **Incluir** e preencher todos os campos com os mesmos dados do print:
   - **Início da Validade:** de acordo com o cadastro do contribuinte; o **Fim da Validade** não precisa ser preenchido.
   - **Classificação Tributária do Contribuinte:** 99 - Pessoas Jurídicas em Geral.
   - **Situação da Pessoa Jurídica:** 0 - Situação Normal.
   - **Obrigatória a Escrituração Contábil:** Não.
   - **Desoneração da Folha pela CPRB:** Não.
   - **Acordo Internacional para Isenção de Multa:** Não.
7. Colocar os dados do administrador da empresa (CPF, nome, telefone e e-mail).
8. Clicar em **Concluir e enviar** → **Assinar**.
9. Ir novamente em **Declarações e Demonstrativos** → **SPED** → **Acessar EFD-Reinf** → **Eventos Periódicos** → **Retenção Contribuição Previdenciária - Serviços Tomados**.
10. Preencher os campos com os mesmos dados do print, exceto o **Número de Inscrição** e o **CNPJ do Prestador de Serviços**:
    - **Tipo de Inscrição:** 1 - CNPJ.
    - **Indicativo de Prestação de Serviços em Obra de Construção Civil:** 0 - Não é obra de construção civil ou não está sujeita a matrícula.
    - **Prestador é contribuinte da CPRB:** 0 - Não é contribuinte de Contribuição Previdenciária sobre a Receita Bruta (CPRB).
11. Clicar em **Incluir Nota Fiscal**.
12. Preencher os campos com as informações da nota: **Série**, **Número do Documento**, **Data da Emissão**, **Valor Bruto** e **Observações**.
13. Clicar em **Incluir Tipo de Serviço**.
14. Preencher os campos com as informações da nota (**Tipo de Serviço**, **Valor da Base de Cálculo** e **Valor da Retenção**) → **Salvar**.
15. Clicar em **Assinar e enviar**.
16. Ir em **Eventos Periódicos** → **Fechamento/Reabertura dos Eventos Periódicos**.
17. Colocar o ano da competência → **Pesquisar** → **Fechar**.
18. Preencher **Responsável pelas Informações** com os dados do administrador e assinalar as **Informações do Fechamento** conforme a sua nota → **Concluir e Enviar**.
    - No print: **Contratou serviços sujeitos à retenção de contribuição previdenciária** = Sim; todas as demais perguntas = Não.
19. Ir em **Declarações e Demonstrativos** → **DCTF** → **Assinar e Transmitir DCTFWeb**.
20. Marcar a verificação **Sou humano** → **Prosseguir**.
21. Selecionar a declaração **Em andamento** → **Transmitir**.
22. Detalhar a DCTF e efetuar as vinculações.
23. Confirmar os valores (gerar somente a guia do INSS tomador) → **Transmitir**.
24. Selecionar somente a guia no valor da nota → **Emitir DARF**.

---

> **Critério de conclusão:** o DARF da guia do INSS do tomador, no valor da nota, foi emitido.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · dados reais tarjados no PDF · Aula 12 (Fiscal parte 1)
