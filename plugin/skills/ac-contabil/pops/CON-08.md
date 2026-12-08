---
codigo: CON-08
titulo: "POP | Lançamentos contábeis: débito e crédito"
departamento: Contábil
skill_executora: ac-dominio-operador
nivel: E2
onda: 2
fonte_notion: 1c15eecf-f008-8265-9cc4-011f7b3dda90
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "Ao lançar cada fato: no dia do fato gerador ou do reconhecimento da despesa e no dia do pagamento"
  aplica_a:
    periodicidade: mensal
    meses: []
    dia_limite: null
    regimes: [simples, presumido, real, imune_isenta]
    condicoes: [contabil_no_dominio]
  entradas:
    - documento: "guias do Simples, INSS, pró-labore e IRPF com valor, vencimento e data de pagamento"
      origem: cliente
      formato: pdf
      obrigatorio: true
      muda_resultado: true
    - documento: "notas de fornecedores de comércio e serviço, com datas e parcelas"
      origem: cliente
      formato: "xml ou pdf"
      obrigatorio: false
      muda_resultado: true
    - documento: "despesas da contabilidade"
      origem: cliente
      formato: "pdf ou imagem"
      obrigatorio: false
      muda_resultado: true
    - documento: "capital social e data da integralização"
      origem: escritorio
      formato: "contrato social e comprovante do depósito"
      obrigatorio: false
      muda_resultado: true
    - documento: "valor do pró-labore bruto, do INSS e do IRPF retidos"
      origem: escritorio
      formato: "relatório da folha no Domínio"
      obrigatorio: false
      muda_resultado: true
    - documento: "plano de contas do cliente com os códigos das contas"
      origem: escritorio
      formato: "modelos/plano-contas.exemplo.csv"
      obrigatorio: true
      muda_resultado: true
    - documento: "lançamentos do mês, uma linha por fato"
      origem: escritorio
      formato: "modelos/lancamentos-do-mes.exemplo.csv"
      obrigatorio: true
      muda_resultado: true
    - documento: "extratos, quando os lançamentos forem a partir do banco"
      origem: cliente
      formato: "OFX, PDF ou planilha"
      obrigatorio: false
      muda_resultado: true
  entrevista:
    - "qual o fato: guia, nota, despesa, capital ou pró-labore?"
    - "a data é do fato gerador ou do pagamento?"
    - "o fornecedor já tem conta no plano?"
    - "o cliente tem retenção de IRPF no pró-labore?"
  pare_se:
    - "código de conta não existe no plano do cliente"
    - "guia sem o fato gerador correspondente"
    - "pró-labore líquido diferente do bruto menos INSS e IRPF"
    - "capital sem comprovação"
    - "mesmo lançamento já feito antes"
  fontes:
    - id: "contabil:ctb-004"
      sustenta: "NBC TG 1001, item 2.11: regime de competência, base das duas datas do POP (fato gerador ou reconhecimento e pagamento)"
      vigencia: "exercícios iniciados a partir de 01/01/2023"
    - id: "contabil:ctb-006"
      sustenta: "ITG 2000 (R1), item 6: data, conta devedora, conta credora, histórico e valor em cada lançamento"
      vigencia: "R1 de dezembro de 2014"
    - id: "contabil:ctb-022"
      sustenta: "solução 4707 do Domínio (ficha própria): colunas da planilha de importação de lançamentos, código reduzido da conta e marca de início de lote"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/montar_lancamentos.py"
    dados: []
    descricao: "confere cada lançamento contra o plano do cliente (conta existente e analítica), a competência, o valor e o histórico, aponta duplicidade, totaliza por conta e grava os dados da planilha 4707; o subcomando pro-labore faz o líquido a pagar: bruto menos INSS menos IRPF retido (exemplo da Day: 1.320,00 menos 145,20 igual a 1.174,80)"
  meio:
    tipo: arquivo_importacao
    caminho: "leiautes/CON-08-lancamentos-planilha.md"
  preparo:
    - item: pasta_escritorio
      para: "ler as guias, notas e despesas e guardar a conferência, o arquivo de lançamentos e o pacote em Clientes/<cliente>/<AAAA-MM>/CON-08/"
    - item: cadastro_cliente
      para: "saber regime, se tem pró-labore e retenção de IRPF e se a contabilidade é feita no Domínio"
    - item: dominio_aberto
      para: "a contadora importar a planilha na empresa certa e tirar o balancete com as contas movimentadas"
    - item: dado
      para: "lançamentos do mês, uma linha por fato, com data, débito, crédito, valor e histórico"
      modelo: "modelos/lancamentos-do-mes.exemplo.csv"
    - item: dado
      para: "plano de contas do cliente com os códigos reduzidos"
      modelo: "modelos/plano-contas.exemplo.csv"
    - item: dado
      para: "guias, notas, despesas e extratos do mês"
      como_obter: "pedidos ao cliente pela ac-coleta-documentos, com o ok da contadora"
  entrega: "tabela de lançamentos conferida contra o plano de contas do cliente, uma linha por fato (data, débito, crédito, valor, histórico), separando reconhecimento e pagamento, gravada no leiaute da planilha 4707 com o relatório do gerar_importacao.py, mais a conta do pró-labore líquido pelo script; os lançamentos vindos de extrato saem da skill lancamentos-contabeis; a importação no Domínio é da contadora, depois do ok dela"
  ato_externo: false
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "tabela conferida e balancete com as contas movimentadas salvos na pasta do cliente"
  reverificar_em: "2027-05-31"
  casos_de_borda:
    - "nota paga em várias parcelas"
    - "fornecedor novo sem conta"
    - "pró-labore sem retenção de IRPF"
    - "guia paga com atraso e juros"
    - "capital integralizado depois da abertura"
  caso_teste: "evaluations/casos/CON-08.md"
  passa_para: "CON-07 (baixas e honorários) e CON-05 (balancete mensal)"
  executora: ac-dominio-operador
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, ato_externo, evidencia, reverificar_em, casos_de_borda, caso_teste, passa_para, executora]
---

# CON-08 · POP | Lançamentos contábeis: débito e crédito

> **Como a IA ajuda neste POP:** monta a tabela de lançamentos pelas tabelas do POP, confere com `scripts/montar_lancamentos.py` (conta no plano do cliente, competência, valor, histórico e duplicidade) e faz a conta do pró-labore líquido com o subcomando `pro-labore`. O `gerar_importacao.py` da ac-dominio-operador grava o arquivo no leiaute `leiautes/CON-08-lancamentos-planilha.md` (solução 4707). A conta de cada fato vem do plano do cliente; importar no Domínio é da contadora.

## Passo a passo (texto do POP da Day)

> **Objetivo:** registrar em débito e crédito o Simples Nacional, as notas de comércio e serviço, as despesas, o capital social integralizado e o INSS, o pró-labore e o IRPF do contribuinte, no reconhecimento e no pagamento.

**Processo:** Lançamentos contábeis de tributos, notas, despesas, capital social e pró-labore
**Departamento:** Contábil
**Tipo:** POP (passo a passo) · **Recorrência:** Mensal
**Quando usar:** ao lançar cada fato: no dia do fato gerador ou do reconhecimento da despesa e no dia do pagamento
**Sistemas e portais:** o documento não cita sistema
**Fonte:** PDF - LANÇAMENTOS CONTÁBEIS.pdf · Contabilidade Estruturada, Aula 11 (Contábil)

---

### 1. Simples Nacional

| Quando lançar | Débito (D) | Crédito (C) |
|---|---|---|
| No dia do fato gerador da guia (ex.: 30/06/2023) | 480 – Simples Nacional (despesa) | 479 – Simples a Recolher (passivo circulante) |
| No dia do pagamento da guia (ex.: 20/04/2023) | 479 – Simples a Recolher (passivo circulante) | 5 – Caixa (ativo circulante) |

---

### 2. Notas de comércio e serviço

| Quando lançar | Débito (D) | Crédito (C) | Como preencher |
|---|---|---|---|
| Reconhecimento da despesa | Custo/Despesas ou Estoque de Mercadoria (ativo circulante, despesa ou custo) | Fornecedor (passivo circulante); criar a conta do fornecedor | Inserir a data da nota fiscal e o valor total da nota fiscal |
| Pagamento da nota fiscal | Fornecedor (passivo circulante) | Caixa | Inserir as datas das parcelas e o valor de cada parcela |

---

### 3. Contabilidade (só o reconhecimento da despesa)

| Quando lançar | Débito (D) | Crédito (C) |
|---|---|---|
| Reconhecimento da despesa | Custo/Despesas ou Estoque de Mercadoria (despesa ou custo) | 5 – Caixa (ativo circulante) |

---

### 4. Capital social integralizado

| Quando lançar | Débito (D) | Crédito (C) | Valor |
|---|---|---|---|
| No dia da abertura da empresa | Caixas/Bancos (ativo circulante) | Capital Social a Integralizar (BP/PL) | ex.: R$ 5.000,00 |

---

### 5. INSS do contribuinte

| Quando lançar | Débito (D) | Crédito (C) | Valor |
|---|---|---|---|
| Reconhecimento da despesa | 188 – Pró-labore a Pagar (passivo circulante) | 191 – INSS a Recolher (passivo circulante) | Valor da guia (ex.: R$ 145,20) |
| No dia do pagamento da guia (ex.: 20/04/2023) | 191 – INSS a Recolher (passivo circulante) | 5 – Caixa (ativo circulante) | Valor da guia (ex.: R$ 145,20) |

---

### 6. Pró-labore do contribuinte

| Quando lançar | Débito (D) | Crédito (C) | Valor |
|---|---|---|---|
| No dia do fato gerador da guia (ex.: 30/06/2023) | 332 – Despesa com Pró-labore (despesa) | 188 – Pró-labore a Pagar (passivo circulante) | Valor total do salário do contribuinte (ex.: R$ 1.320,00) |
| No dia do pagamento da guia (ex.: 05/07/2023 ou a data do parâmetro) | 188 – Pró-labore a Pagar (passivo circulante), pelo valor líquido | 5 – Caixa (ativo circulante) | Líquido: total do pró-labore R$ 1.320,00 − INSS R$ 145,20 = saldo do salário do contribuinte R$ 1.174,80 |

---

### 7. IRPF do contribuinte

| Quando lançar | Débito (D) | Crédito (C) | Valor |
|---|---|---|---|
| Reconhecimento da despesa | 188 – Pró-labore a Pagar (passivo circulante) | 178 – IRPF a Recolher (passivo circulante) | Valor da guia (ex.: R$ 57,45) |
| No dia do pagamento da guia (ex.: 20/04/2023) | 178 – IRPF a Recolher (passivo circulante) | 5 – Caixa (ativo circulante) | Valor da guia (ex.: R$ 57,45) |

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · Aula 11 (Contábil)
