---
codigo: CON-05
titulo: "Checklist | Processos da contabilidade"
departamento: Contábil
skill_executora: ac-contabil
nivel: E0
onda: 2
fonte_notion: 8095eecf-f008-830a-accb-8109de079147
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "A cada competência, nos lançamentos de folha, fiscal e contabilidade de cada empresa"
  aplica_a:
    periodicidade: mensal
    meses: []
    dia_limite: null
    regimes: [simples, presumido, real, imune_isenta]
    condicoes: [contabil_no_dominio]
  entradas:
    - documento: "listagem da folha e do pró-labore da competência"
      origem: escritorio
      formato: "relatórios da folha no Domínio"
      obrigatorio: true
      muda_resultado: true
    - documento: "guias de INSS e FGTS e comprovantes"
      origem: contadora
      formato: "pdf salvo pela contadora"
      obrigatorio: true
      muda_resultado: true
    - documento: "XML ou relatório das notas de entrada e saída"
      origem: cliente
      formato: "xml ou pdf"
      obrigatorio: true
      muda_resultado: true
    - documento: "extratos bancários do mês"
      origem: cliente
      formato: "OFX, PDF ou planilha"
      obrigatorio: true
      muda_resultado: true
    - documento: "despesas do cliente (grupo, portal do cliente, malote ou planilha)"
      origem: cliente
      formato: "pdf, imagem ou planilha"
      obrigatorio: false
      muda_resultado: true
    - documento: "valor do honorário e capital social, se for lançar"
      origem: escritorio
      formato: "contrato de serviços e contrato social"
      obrigatorio: false
      muda_resultado: true
    - documento: "pagamentos de lucros do mês por sócio (data, valor e ano do lucro), quando houver"
      origem: cliente
      formato: "modelos/pagamentos-lucros.exemplo.csv"
      obrigatorio: false
      muda_resultado: true
    - documento: "balancete do mês anterior"
      origem: escritorio
      formato: "pdf do balancete"
      obrigatorio: true
      muda_resultado: true
  entrevista:
    - "qual a competência?"
    - "o cliente é pequeno (só folha, notas de saída e honorários) ou maior (envia malote e planilhas)?"
    - "houve nota de entrada, despesa, capital novo ou pagamento de lucros a sócio no mês?"
  pare_se:
    - "folha ou pró-labore sem listagem"
    - "notas sem importar"
    - "extrato faltando"
    - "demonstrativo de faturamento diferente do que foi importado para o contábil"
    - "balancete anterior não fechado"
    - "no módulo Fiscal, as duas abas do pagamento estão a validar com a Day"
    - "sócio recebeu mais de R$ 50.000,00 de lucros no mês sem a retenção de 10% (Lei 9.250, art. 6º-A) ou sem separar lucro de 2025 aprovado até 31/12/2025 de lucro de 2026"
    - "cliente do presumido com receita do ano acima de R$ 5 milhões e provisão de IRPJ e CSLL sem o acréscimo na presunção (LC 224/2025; LC 239/2026 a partir de 2027)"
  fontes:
    - id: "contabil:ctb-004"
      sustenta: "NBC TG 1001, item 2.11: regime de competência, base da tabela do POP (despesa reconhecida na data do documento e pagamento na data do pagamento)"
      vigencia: "exercícios iniciados a partir de 01/01/2023"
    - id: "contabil:ctb-006"
      sustenta: "ITG 2000 (R1), item 6: data, conta devedora, conta credora, histórico e valor em cada lançamento"
      vigencia: "R1 de dezembro de 2014"
    - id: "comum:dp-013"
      sustenta: "Lei 15.270/2025 (art. 6º-A da Lei 9.250): retenção de 10% sobre lucros pagos no mês pela mesma PJ à mesma PF acima de R$ 50.000,00; lucros até 2025 aprovados até 31/12/2025 ficam fora"
      vigencia: "a partir de 01/01/2026"
    - id: "contabil:ctb-152"
      sustenta: "DARF 1841-01, EFD-Reinf R-4010 e DCTFWeb para o IRRF sobre lucros"
      vigencia: "orientação da Receita de ago/2026"
    - id: "fiscal:FIS-KB-043"
      sustenta: "LC 224/2025, art. 4º, §§ 4º e 5º: acréscimo de 10% nos percentuais de presunção sobre a parcela da receita anual acima de R$ 5 milhões (IRPJ desde 01/01/2026; CSLL desde 01/04/2026 pela leitura do art. 14, a confirmar)"
      vigencia: "2026"
    - id: "comum:FED-60"
      sustenta: "LC 239/2026: o acréscimo passa a 20%, para o IRPJ a partir de 01/01/2027 e para a CSLL a partir de 01/03/2027"
      vigencia: "a partir de 2027"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/montar_lancamentos.py"
    dados: ["dados/irrf-lucros-2026.json"]
    descricao: "o checklist não faz conta; quando houver pagamento de lucros, o subcomando retencao-lucros soma por sócio e por mês e aplica a retenção do art. 6º-A (os lançamentos seguem o CON-08)"
  meio:
    tipo: checklist
    caminho: "checklists/CON-05.md"
  preparo:
    - item: pasta_escritorio
      para: "ler os documentos do mês e guardar o checklist, os quadros e o pacote em Clientes/<cliente>/<AAAA-MM>/CON-05/"
    - item: cadastro_cliente
      para: "saber regime, se tem funcionários e pró-labore e o porte do roteiro (empresa menor ou maior)"
    - item: dominio_aberto
      para: "a contadora dar as baixas, gerar as integrações e tirar o balancete nos módulos Folha, Escrita Fiscal e Contabilidade"
    - item: dado
      para: "documentos do mês: listagens, guias, notas, extratos e despesas"
      como_obter: "pedidos ao cliente pela ac-coleta-documentos, com o ok da contadora; guias e comprovantes do e-CAC a contadora salva"
  entrega: "checklist da competência executado nas três seções (folha, fiscal, contabilidade), com o que foi pedido ao cliente e o que chegou, quadros de baixas (CON-06 e CON-07) e lançamentos prontos (CON-08), e balancete do mês para conferência; pedidos ao cliente, baixas, integrações e lançamentos no Domínio só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "balancete mensal impresso ou em PDF e checklist da competência salvo na pasta do cliente"
  reverificar_em: "2027-05-31"
  casos_de_borda:
    - "Empresas menores e maiores têm roteiros diferentes (ver passo a passo, seção 4)"
    - "lucro de 2025 com distribuição aprovada em janeiro de 2026 (liminar do STF nas ADIs 7912 e 7914, comum:FED-58): a contadora decide"
    - "juros sobre capital próprio no lucro real: IRRF de 17,5% desde 2026 (fiscal:FIS-KB-043)"
  caso_teste: "evaluations/casos/CON-05.md"
  passa_para: "CON-06 (integração da folha), CON-07 (baixas e honorários) e CON-08 (regras de débito e crédito)"
  executora: ac-contabil
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, meio, preparo, entrega, evidencia, reverificar_em, caso_teste, passa_para]
---

# CON-05 · Checklist | Processos da contabilidade

> **Como a IA ajuda neste POP:** segue o `checklists/CON-05.md` nas três seções: pede os documentos do mês pela ac-coleta-documentos (com o ok da contadora), organiza os XML com a ac-dominio-operador, prepara os quadros de baixas do CON-06 e do CON-07 e os lançamentos do CON-08. Baixas, integrações e lançamentos no Domínio são da contadora; comprovantes do e-CAC ela consulta, sem robô.

## Passo a passo (texto do POP da Day)

> **Objetivo:** conferir, a cada competência, o que precisa ser lançado da folha de pagamento, do fiscal e da contabilidade de cada empresa no Domínio, até o balancete mensal para conferência.

**Processo:** Processos da contabilidade: folha, fiscal e contabilidade de cada empresa
**Departamento:** Contábil
**Tipo:** Checklist · **Recorrência:** Mensal
**Quando usar:** a cada competência, nos lançamentos de folha, fiscal e contabilidade de cada empresa
**Sistemas e portais:** Domínio (módulos Folha, Fiscal e Contabilidade), Busca NF-e, portal do cliente e e-CAC
**Fonte:** PDF - CHECKLIST PROCESSOS CONTABILIDADE.pdf · Contabilidade Estruturada, Aula 11 (Contábil)

---

### 1. Folha de pagamento

- [ ] Pegar a listagem da folha de pagamento.
- [ ] Pegar a listagem de pró-labore.
- [ ] Fazer os pagamentos dos impostos na folha:
  - [ ] INSS
  - [ ] FGTS
  - [ ] Folha de pagamento
  - [ ] Pró-labore mensal
  - [ ] Rescisões e férias
- [ ] Fazer a integração contábil com a contabilidade.

---

### 2. Fiscal

- [ ] Lançar as notas de entrada:
  - [ ] Pegar as notas de entrada no Busca NF-e
  - [ ] Importar e contabilizar
- [ ] Lançar as notas de saída:
  - [ ] Importar as notas de serviços e de saída
  - [ ] Fazer os pagamentos do Simples Nacional
  - [ ] Fazer a integração contábil com a contabilidade

---

### 3. Contabilidade

- [ ] Lançar as despesas (contabilizar):
  - [ ] Olhar nos grupos, imprimir e salvar
  - [ ] Olhar no portal do cliente e imprimir para lançar
  - [ ] Pedir os extratos bancários
  - [ ] Empresas maiores mandam malotes (contabilizar)
  - [ ] Lançar as despesas com a contabilidade
  - [ ] Lançar o valor dos honorários
  - [ ] Lançar o capital social
- [ ] Imprimir o balancete mensal da empresa para conferência.

---

### 4. Observação: empresas menores e maiores

#### Empresas menores

- Lançar Folha → Pró-labore
- Lançar Fiscal → Notas de saída / Simples Nacional
- Lançar Contabilidade → Honorários
- Ver cada caso, se tem algo a mais para lançar

#### Empresas maiores / corretas

- Lançar Folha → Pró-labore
- Lançar Fiscal → Notas de saída / Simples Nacional
- Lançar Contabilidade → Honorários e todas as despesas que a empresa envia
- Olhar malotes, grupo e planilhas
- Ver se tem algo a mais para lançar

---

### 5. No módulo Folha (Domínio)

#### Processo para pagamento

1. Acessar **Processos** → **Pagamentos**.
2. Colocar a competência a que se refere (ex.: 01/2023).
3. Clicar nas duas abas:
   - **Folha** → **Empregador Mensal** → clicar → **Pagar** → **Novo** → **Gerar**. Colocar a data de pagamento correta, a do e-CAC.
   - **Encargos** → **INSS Mensal** → clicar → **Pagar** → **Novo** → **Gerar**. Colocar a data de pagamento correta, a do e-CAC.

#### Processo para integração

1. Acessar **Processos** → **Integração Contábil**.
2. Colocar a competência a que se refere (ex.: 01/2023).
3. Se quiser conferir: **Relatório** → **Outros** → **Integração Contábil**.

---

### 6. No módulo Fiscal (Domínio)

#### Processo para pagamento

1. Acessar **Movimentos** → **Pagamentos de Impostos** → **Calculados pelo Sistema**.
2. Clicar → **Pagar** → **Novo** → **Gerar**.
3. Clicar nas duas abas. [A VALIDAR: o documento não diz quais são as duas abas no módulo Fiscal]

#### Processo para integração

1. Acessar **Movimentos** → **Integração Contábil**.
2. Colocar a competência a que se refere (ex.: 01/2023).
3. Marcar a opção **Não gerar lançamentos contábeis para períodos já gerados**.

#### Processo para conferir as notas fiscais

1. Acessar **Relatórios** → **Acompanhamentos** → **Demonstrativo de Faturamento**.
2. Conferir se os valores batem com o que foi importado para o Contábil.

---

### 7. No módulo Contabilidade (Domínio)

#### Para fazer lançamentos contábeis

1. Acessar **Relatórios** → **Lançamentos**.
2. Colocar a data do documento / data do pagamento.
3. Averiguar qual lançamento quer fazer: um débito para um crédito (veja a tabela abaixo).
4. Colocar o histórico a que se refere.

| Lançamento | Data | Débito (D) | Crédito (C) |
|---|---|---|---|
| Reconhecimento da despesa | Data do documento | Despesas | Passivo Circulante |
| Pagamento das contas | Data do pagamento | Passivo Circulante | Banco |

#### Para tirar um balancete / razão

1. Acessar **Relatórios** → **Balancete** ou **Razão**.

> **Critério de conclusão:** o balancete mensal da empresa foi impresso para conferência.

**Versão em PDF:** (anexo no Notion)

> **Controle:** Revisar: no módulo Fiscal, o documento não diz quais são as "duas abas" · Aula 11 (Contábil)

## Complemento da legislação (dez/2026, a conferir com a Day)

> Não faz parte do texto da Day. Entrou na auditoria de legislação de 07/12/2026.

- **Distribuição de lucros (desde 01/01/2026):** antes de fechar o mês, some o que cada sócio recebeu de lucros. Separe o lucro de 2025 aprovado até 31/12/2025 (fica fora) do lucro de 2026. Passou de R$ 50.000,00 no mês para o mesmo sócio, há retenção de 10% sobre o total, com DARF 1841-01, EFD-Reinf e DCTFWeb (`comum:dp-013`, `contabil:ctb-152`). A conta é do script (`montar_lancamentos.py retencao-lucros`) e o lançamento segue o CON-08, seção 8.
- **Lucro presumido com receita do ano acima de R$ 5 milhões:** confira se a provisão de IRPJ e CSLL usou o acréscimo na presunção sobre a parte da receita que passou de R$ 5 milhões: 10% em 2026 (LC 224/2025, `fiscal:FIS-KB-043`) e 20% a partir de 2027 (LC 239/2026: IRPJ desde 01/01/2027 e CSLL desde 01/03/2027, `comum:FED-60`). A conta da provisão é do fiscal.
