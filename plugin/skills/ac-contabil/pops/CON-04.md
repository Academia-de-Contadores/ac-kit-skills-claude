---
codigo: CON-04
titulo: "Checklist | Início do fechamento contábil"
departamento: Contábil
skill_executora: lancamentos-contabeis
nivel: E2
onda: 2
fonte_notion: 1685eecf-f008-82d4-ad6a-8143996dd540
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "No início do fechamento contábil de cada mês"
  aplica_a:
    periodicidade: mensal
    meses: []
    dia_limite: null
    regimes: [simples, presumido, real, imune_isenta]
    condicoes: []
  entradas:
    - documento: "extratos de todas as contas do mês (OFX, PDF ou planilha), incluindo poupança e investimentos"
      origem: cliente
      formato: "OFX, PDF ou planilha"
      obrigatorio: true
      muda_resultado: true
    - documento: "XML ou relatório das notas de entrada e saída"
      origem: cliente
      formato: "xml ou pdf"
      obrigatorio: true
      muda_resultado: true
    - documento: "faturas de cartão e relatório de recebíveis"
      origem: cliente
      formato: "pdf ou planilha"
      obrigatorio: false
      muda_resultado: true
    - documento: "folha do mês e provisões"
      origem: escritorio
      formato: "relatórios da folha no Domínio"
      obrigatorio: false
      muda_resultado: true
    - documento: "guias pagas no mês"
      origem: cliente
      formato: pdf
      obrigatorio: true
      muda_resultado: true
    - documento: "balancete do mês anterior"
      origem: escritorio
      formato: "pdf do balancete"
      obrigatorio: true
      muda_resultado: true
    - documento: "saldo final do extrato e saldo contábil de cada conta"
      origem: escritorio
      formato: "modelos/saldos-fechamento.exemplo.csv"
      obrigatorio: true
      muda_resultado: true
    - documento: "contratos de empréstimo, compra de imobilizado ou mudança de capital, se houver"
      origem: cliente
      formato: pdf
      obrigatorio: false
      muda_resultado: true
  entrevista:
    - "qual competência?"
    - "houve compra ou venda de bem, empréstimo, aporte ou retirada de sócio?"
    - "a empresa é nova ou veio de outro contador?"
    - "alguma conta bancária abriu ou fechou no mês?"
  pare_se:
    - "faltar extrato de alguma conta"
    - "saldo final do extrato diferente do saldo contábil sem explicação"
    - "notas do mês não importadas"
    - "balancete anterior não fechado"
  fontes:
    - id: "contabil:ctb-004"
      sustenta: "NBC TG 1001, item 2.11: regime de competência, base do ajuste de competência x caixa da seção 5 do checklist"
      vigencia: "exercícios iniciados a partir de 01/01/2023"
    - id: "contabil:ctb-006"
      sustenta: "ITG 2000 (R1), itens 5 e 6: escrituração com base em documento e elementos mínimos de cada lançamento, conferidos na revisão do razão e dos lançamentos manuais"
      vigencia: "R1 de dezembro de 2014"
    - id: "contabil:ctb-026"
      sustenta: "IN RFB 1.700/2017, Anexo III: taxas anuais de depreciação, para revisar a depreciação do mês (seção 6 do checklist)"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/conferir_saldos.py"
    dados: []
    descricao: "compara, conta a conta, o saldo final do extrato com o saldo contábil do balancete e diz OK, EXPLICADA, DIVERGE ou FALTA_EXTRATO; a conferência dos movimentos do extrato (saldo inicial mais movimentos igual ao saldo final) sai do validar_movimentacoes.py da skill lancamentos-contabeis"
  meio:
    tipo: script
    caminho: "scripts/validar_movimentacoes.py"
  preparo:
    - item: pasta_escritorio
      para: "ler os extratos e o balancete e guardar o quadro de saldos, as pendências e o pacote em Clientes/<cliente>/<AAAA-MM>/CON-04/"
    - item: cadastro_cliente
      para: "saber regime, contas bancárias, se tem funcionários e se a contabilidade é feita no Domínio"
    - item: dominio_aberto
      para: "a contadora tirar o balancete e o razão do mês na empresa certa"
    - item: dado
      para: "saldo final do extrato e saldo contábil de cada conta, com a explicação de qualquer diferença"
      modelo: "modelos/saldos-fechamento.exemplo.csv"
    - item: dado
      para: "extratos, notas, faturas e guias do mês"
      como_obter: "pedidos ao cliente pela ac-coleta-documentos, com o ok da contadora; o cliente manda pelo canal do escritório"
  entrega: "pasta do fechamento: quadro de saldos por conta (saldo do extrato x saldo contábil, diferença e situação) gerado pelo scripts/conferir_saldos.py, conferência dos movimentos pela skill lancamentos-contabeis, lançamentos sugeridos para importar (CON-08), lista de pendências do cliente e o checklist do CON-04 marcado com o que foi feito e o que falta; o pedido das pendências ao cliente só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "planilha de conciliação, relatório de diferenças e o fechamento marcado como ok no Notion interno"
  reverificar_em: "2027-05-31"
  casos_de_borda:
    - "conta sem movimento"
    - "transferência entre contas do mesmo cliente"
    - "tarifa e rendimento sem documento"
    - "empresa nova sem capital lançado"
    - "troca de contador no meio do ano"
  caso_teste: "evaluations/casos/CON-04.md"
  passa_para: "CON-02 (encerramento) e CON-03 (ECD) no fim do exercício; ac-fiscal se aparecer nota faltando"
  executora: lancamentos-contabeis
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, evidencia, reverificar_em, casos_de_borda, caso_teste, passa_para, executora]
---

# CON-04 · Checklist | Início do fechamento contábil

> **Como a IA ajuda neste POP:** confere os extratos com a skill lancamentos-contabeis (`validar_movimentacoes.py`: saldo inicial mais movimentos igual ao saldo final), compara o saldo do extrato com o saldo contábil conta a conta com `scripts/conferir_saldos.py` e marca o checklist do POP. Diferença sem explicação ou extrato faltando: para e chama a contadora; o ajuste é decisão dela. O pedido de pendências ao cliente sai pela ac-coleta-documentos, com o ok dela.

## Passo a passo (texto do POP da Day)

> **Objetivo:** organizar o início do fechamento contábil do mês, conferindo documentos, conciliações, apuração fiscal, folha de pagamento, análises contábeis e a preparação das demonstrações.

**Processo:** Início do fechamento contábil do mês
**Departamento:** Contábil
**Tipo:** Checklist · **Recorrência:** Mensal
**Quando usar:** no início do fechamento contábil de cada mês
**Sistemas e portais:** sistema contábil do escritório (o documento não cita qual), eSocial e Notion interno
**Fonte:** PDF - CHECKLIST DE INÍCIO DO FECHAMENTO CONTÁBIL.pdf · Contabilidade Estruturada, Aula 11 (Contábil)

---

### 1. Organização prévia

- [ ] Conferir se todos os documentos fiscais (NF-e, NFS-e, NFC-e, CT-e) estão importados e lançados no sistema.
- [ ] Validar os extratos bancários de todas as contas (corrente, poupança, investimentos) e garantir que estão conciliados.
- [ ] Solicitar e conferir informações complementares dos clientes (comprovantes de despesas não contabilizadas, movimentações manuais, folha de pagamento, empréstimos etc.).
- [ ] Verificar se houve operações específicas no mês (compra/venda de imobilizado, empréstimos, integralizações de capital, retiradas de sócios).
- [ ] Em caso de transferência de contabilidade, verificar as documentações anteriores (balancetes).
- [ ] Em caso de empresa nova, realizar os lançamentos de capital social.

---

### 2. Conciliações

- [ ] Conciliação bancária (extratos x lançamentos).
- [ ] Conciliação de cartões de crédito e recebíveis.
- [ ] Conciliação de notas fiscais de entrada e saída com o sistema.
- [ ] Conciliação de impostos retidos (ISS, INSS, IRRF, CSRF).
- [ ] Conciliação contábil de clientes e fornecedores.

---

### 3. Apuração fiscal

- [ ] Revisar a apuração de tributos (Simples, Presumido ou Real).
- [ ] Conferir os recolhimentos de tributos do mês anterior e programar os do mês atual.
- [ ] Conferir as obrigações acessórias entregues (SPED, DCTF, DEFIS, EFD etc.).
- [ ] Validar se não há CFOP incorreto ou CST divergente que possa impactar o resultado.

---

### 4. Folha de pagamento

- [ ] Conferir se todos os eventos da folha foram contabilizados.
- [ ] Validar as provisões de férias e 13º.
- [ ] Conferir o envio e a integração do eSocial.

---

### 5. Análises contábeis

- [ ] Revisar o razão contábil para identificar lançamentos incorretos.
- [ ] Conferir os saldos contábeis de caixa, bancos, estoques, imobilizado, fornecedores e clientes.
- [ ] Ajustar os lançamentos de competência x caixa (receitas e despesas do período correto).
- [ ] Revisar os lançamentos manuais feitos pelo time.

---

### 6. Preparação para as demonstrações

- [ ] Gerar o balancete de verificação e validar os saldos.
- [ ] Revisar provisões e depreciações.
- [ ] Preparar os relatórios de DRE e Balanço.
- [ ] Validar as informações para relatórios gerenciais e de performance (se aplicável).

---

### 7. Checklist final

- [ ] Conferir se não restaram pendências com clientes (documentos ou informações em aberto).
- [ ] Garantir que todas as obrigações acessórias foram transmitidas dentro do prazo.
- [ ] Revisar as pendências de fechamento em reuniões rápidas com a equipe.
- [ ] Documentar o fechamento do mês e sinalizar "ok" no sistema/Notion interno.

> **Critério de conclusão:** o fechamento do mês está documentado e sinalizado como "ok" no sistema/Notion interno, sem pendências em aberto com clientes.

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · Aula 11 (Contábil)
