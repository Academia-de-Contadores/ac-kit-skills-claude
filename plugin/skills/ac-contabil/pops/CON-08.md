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
    - documento: "guias do Simples, INSS, pró-labore e IRRF com valor, vencimento e data de pagamento"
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
    - documento: "valor do pró-labore bruto, do INSS e do IRRF retidos"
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
    - documento: "pagamentos de lucros do mês por sócio, com data, valor e se o lucro é de 2026 ou de até 2025 aprovado até 31/12/2025 (ata ou alteração contratual)"
      origem: cliente
      formato: "modelos/pagamentos-lucros.exemplo.csv"
      obrigatorio: false
      muda_resultado: true
  entrevista:
    - "qual o fato: guia, nota, despesa, capital, pró-labore ou distribuição de lucros?"
    - "a data é do fato gerador ou do pagamento?"
    - "o fornecedor já tem conta no plano?"
    - "o cliente tem retenção de IRRF no pró-labore e pagou lucros a algum sócio no mês?"
  pare_se:
    - "código de conta não existe no plano do cliente"
    - "guia sem o fato gerador correspondente"
    - "pró-labore líquido diferente do bruto menos INSS e IRRF"
    - "capital sem comprovação"
    - "mesmo lançamento já feito antes"
    - "sócio recebeu mais de R$ 50.000,00 de lucros no mês e não há a retenção de 10% (Lei 9.250, art. 6º-A) nem o DARF previsto"
    - "lucro de 2025 com distribuição aprovada em janeiro de 2026 ou sócio não residente (o script para; a contadora decide)"
    - "cliente do presumido, do real ou do Simples híbrido com IBS ou CBS de 2027 sem a conta no plano (modelos/ibs-cbs-2027.exemplo.md)"
  fontes:
    - id: "contabil:ctb-004"
      sustenta: "NBC TG 1001, item 2.11: regime de competência, base das duas datas do POP (fato gerador ou reconhecimento e pagamento)"
      vigencia: "exercícios iniciados a partir de 01/01/2023"
    - id: "contabil:ctb-006"
      sustenta: "ITG 2000 (R1), item 6: data, conta devedora, conta credora, histórico e valor em cada lançamento"
      vigencia: "R1 de dezembro de 2014"
    - id: "contabil:ctb-022"
      sustenta: "solução 4707 do Domínio (ficha própria): colunas da planilha de importação de lançamentos, código reduzido da conta e marca de início de lote"
    - id: "contabil:ctb-010"
      sustenta: "Lei 6.404, art. 182: capital a integralizar é conta redutora do capital social no PL; integralização em dois passos (subscrição e integralização)"
      vigencia: "texto consolidado"
    - id: "dp:dp-034"
      sustenta: "tabela mensal do IRRF de 2026 e redução da Lei 15.270: pró-labore até R$ 5.000,00 fica sem IRRF; o valor retido vem da folha (ac-dp)"
      vigencia: "a partir de 01/01/2026"
    - id: "comum:dp-013"
      sustenta: "Lei 15.270/2025, art. 6º-A da Lei 9.250: retenção de 10% sobre o total de lucros pagos no mês pela mesma PJ à mesma PF acima de R$ 50.000,00; lucros até 2025 aprovados até 31/12/2025 ficam fora"
      vigencia: "a partir de 01/01/2026"
    - id: "contabil:ctb-152"
      sustenta: "recolhimento do IRRF sobre lucros: DARF 1841-01, vencimento no último dia útil do 2º decêndio do mês seguinte, EFD-Reinf R-4010 e DCTFWeb"
      vigencia: "orientação da Receita de ago/2026"
    - id: "comum:FED-58"
      sustenta: "liminar do STF (ADIs 7912 e 7914) que estendeu até 31/01/2026 a aprovação de lucros de 2025 fora da retenção; referendo sem resultado localizado"
      vigencia: "a confirmar"
    - id: "fiscal:FIS-KB-043"
      sustenta: "LC 224/2025, art. 8º: IRRF de 17,5% sobre juros sobre capital próprio a partir de 01/01/2026 (cliente do lucro real que paga JCP)"
      vigencia: "a partir de 01/01/2026"
    - id: "contabil:ctb-008"
      sustenta: "Orientação Técnica CFC 1/2026: IBS e CBS cobrados por fora, fora da receita, como passivo; crédito como ativo, fora do custo do estoque; compensação de débito e crédito"
      vigencia: "OT 1/2026 (jul/2026)"
    - id: "comum:FED-45"
      sustenta: "EC 132/2023, ADCT arts. 126 e 127: CBS a partir de 2027 com fim do PIS e da Cofins; IBS de 0,1% em 2027 e 2028"
      vigencia: "a partir de 01/01/2027"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/montar_lancamentos.py"
    dados: ["dados/irrf-lucros-2026.json"]
    descricao: "confere cada lançamento contra o plano do cliente (conta existente e analítica), a competência, o valor e o histórico, aponta duplicidade, totaliza por conta e grava os dados da planilha 4707; o subcomando pro-labore faz o líquido a pagar: bruto menos INSS menos IRRF retido (exemplo da Day: 1.320,00 menos 145,20 igual a 1.174,80, sem IRRF em 2026); o subcomando retencao-lucros soma os lucros pagos por sócio no mês, aplica a retenção do art. 6º-A pelo limite e pela alíquota de dados/irrf-lucros-2026.json e devolve os lançamentos sugeridos"
  meio:
    tipo: arquivo_importacao
    caminho: "leiautes/CON-08-lancamentos-planilha.md"
  preparo:
    - item: pasta_escritorio
      para: "ler as guias, notas e despesas e guardar a conferência, o arquivo de lançamentos e o pacote em Clientes/<cliente>/<AAAA-MM>/CON-08/"
    - item: cadastro_cliente
      para: "saber regime, se tem pró-labore e retenção de IRRF e se a contabilidade é feita no Domínio"
    - item: dominio_aberto
      para: "a contadora importar a planilha na empresa certa e tirar o balancete com as contas movimentadas"
    - item: dado
      para: "lançamentos do mês, uma linha por fato, com data, débito, crédito, valor e histórico"
      modelo: "modelos/lancamentos-do-mes.exemplo.csv"
    - item: dado
      para: "plano de contas do cliente com os códigos reduzidos"
      modelo: "modelos/plano-contas.exemplo.csv"
    - item: dado
      para: "pagamentos de lucros do mês por sócio, quando houver"
      modelo: "modelos/pagamentos-lucros.exemplo.csv"
      obrigatorio: false
    - item: dado
      para: "guias, notas, despesas e extratos do mês"
      como_obter: "pedidos ao cliente pela ac-coleta-documentos, com o ok da contadora"
  entrega: "tabela de lançamentos conferida contra o plano de contas do cliente, uma linha por fato (data, débito, crédito, valor, histórico), separando reconhecimento e pagamento, gravada no leiaute da planilha 4707 com o relatório do gerar_importacao.py, mais a conta do pró-labore líquido pelo script; os lançamentos vindos de extrato saem da skill lancamentos-contabeis; a importação no Domínio é da contadora, depois do ok dela"
  ato_externo: false
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "tabela conferida e balancete com as contas movimentadas salvos na pasta do cliente"
  reverificar_em: "2027-01-31"
  casos_de_borda:
    - "nota paga em várias parcelas"
    - "fornecedor novo sem conta"
    - "pró-labore sem retenção de IRRF"
    - "guia paga com atraso e juros"
    - "capital integralizado depois da abertura"
    - "lucros pagos em parcelas no mesmo mês ao mesmo sócio (somam para o limite de R$ 50.000,00)"
    - "juros sobre capital próprio no lucro real: IRRF de 17,5% desde 2026"
    - "a partir de 2027: venda e compra com CBS e IBS destacados (cliente do presumido, do real ou do Simples híbrido); alíquota de referência da CBS de 2027 ainda a confirmar"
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
| No dia da abertura da empresa (subscrição) | (-) Capital Social a Integralizar (PL, conta redutora) | Capital Social Subscrito (PL) | ex.: R$ 5.000,00 |
| No dia do depósito (integralização) | Caixas/Bancos (ativo circulante) | (-) Capital Social a Integralizar (PL, conta redutora) | ex.: R$ 5.000,00 |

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
| Reconhecimento da despesa | 188 – Pró-labore a Pagar (passivo circulante) | 178 – IRRF a Recolher (passivo circulante) | Valor retido na folha (ac-dp); no exemplo de R$ 1.320,00 não há IRRF em 2026 (R$ 0,00) |
| No dia do pagamento da guia (ex.: 20/04/2023) | 178 – IRRF a Recolher (passivo circulante) | 5 – Caixa (ativo circulante) | Valor da guia |

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · Aula 11 (Contábil)

## Complemento da legislação (dez/2026, a conferir com a Day)

> Não faz parte do texto da Day. Entrou na auditoria de legislação de 07/12/2026 e vale até ela conferir. Contas pelo plano do cliente (exemplo em `modelos/plano-contas.exemplo.csv`).

**Seção 4 (capital):** "Capital a integralizar" é conta redutora do PL, com saldo devedor (Lei 6.404, art. 182, `contabil:ctb-010`). Se o capital foi subscrito e integralizado no mesmo dia, dá para lançar direto D Caixa/Bancos e C Capital Social, sem passar pela conta redutora.

**Seção 7 (IRRF do pró-labore):** desde 01/01/2026, pró-labore até R$ 5.000,00 por mês fica sem IRRF pela redução da Lei 15.270, e a redução cai até zerar em R$ 7.350,00 (`dp:dp-034`). O valor retido sempre vem da folha (ac-dp), nunca do POP.

### 8. Distribuição de lucros com retenção de 10% (desde 01/01/2026)

Quando o cliente paga lucros a um sócio pessoa física residente, some tudo o que ele pagou a esse sócio no mês. Passou de R$ 50.000,00, retém 10% sobre o total, sem dedução (Lei 9.250, art. 6º-A, `comum:dp-013`). Lucro apurado até 2025 com distribuição aprovada até 31/12/2025 fica fora. A conta sai do script: `python3 scripts/montar_lancamentos.py retencao-lucros pagamentos.csv` (modelo `modelos/pagamentos-lucros.exemplo.csv`).

| Quando lançar | Débito (D) | Crédito (C) | Valor |
|---|---|---|---|
| No dia do pagamento ou crédito ao sócio | 150 – Lucros a Distribuir (passivo circulante) | 179 – IRRF sobre Lucros a Recolher (passivo circulante) | 10% do total do mês, pelo script |
| No mesmo dia | 150 – Lucros a Distribuir (passivo circulante) | 5 – Caixa ou Bancos (ativo circulante) | Líquido pago ao sócio |
| No pagamento do DARF (código 1841-01, até o último dia útil do 2º decêndio do mês seguinte) | 179 – IRRF sobre Lucros a Recolher | 5 – Caixa ou Bancos | Valor do DARF |

O pagamento também vai para o EFD-Reinf (evento R-4010) e para a DCTFWeb (`contabil:ctb-152`): quem transmite e paga é a contadora. Lucro de 2025 aprovado em janeiro de 2026 depende do referendo do STF (ADIs 7912 e 7914, `comum:FED-58`): o script para e a contadora decide. Sócio não residente segue outra regra: pare.

### 9. Juros sobre capital próprio (lucro real)

Desde 01/01/2026 o IRRF sobre JCP é de 17,5% (LC 224/2025, art. 8º, `fiscal:FIS-KB-043`). Use a alíquota nova no lançamento da retenção e na comparação com a distribuição de lucros.

### 10. IBS e CBS (a partir de 2027)

Em 2027 a CBS passa a ser cobrada e o PIS e a Cofins acabam; o IBS entra com 0,1% em 2027 e 2028 (EC 132/2023, ADCT arts. 126 e 127, `comum:FED-45`). IBS e CBS são cobrados por fora: não entram na receita, viram passivo na venda e crédito (ativo) na compra, fora do custo do estoque (Orientação Técnica CFC 1/2026, `contabil:ctb-008`). Os lançamentos estão em `modelos/ibs-cbs-2027.exemplo.md`. Vale para cliente do presumido, do real e do Simples que optou por recolher IBS e CBS fora do DAS; no Simples comum, IBS e CBS seguem dentro do DAS. A alíquota de referência da CBS de 2027 ainda não saiu: LACUNA DE FONTE OFICIAL até a resolução do Senado.
