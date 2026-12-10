---
codigo: FIS-03
titulo: "POP | MEI Lucrativo: rotina mensal do acompanhamento (dias 5, 15 e 25)"
departamento: Fiscal
skill_executora: ac-fiscal
nivel: E1
onda: 1
fonte_notion: 3f55eecff00883e3961681353644c453
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "todo mês, para cada cliente ativo do acompanhamento de MEI (dias 5, 15 e 25), com marcos anuais"
  aplica_a:
    periodicidade: mensal
    meses: []
    dia_limite: null
    regimes: [mei]
    condicoes: []
  entradas:
    - documento: "faturamento do mês informado pelo cliente"
      origem: cliente
      formato: "planilha (CSV) ou mensagem"
      obrigatorio: true
      muda_resultado: true
    - documento: "comprovante do DAS"
      origem: cliente
      formato: "PDF do comprovante"
      obrigatorio: false
      muda_resultado: false
    - documento: "notas emitidas"
      origem: portal
      formato: "XML ou relatório do emissor"
      obrigatorio: false
      muda_resultado: true
    - documento: "registro do cliente no Notion"
      origem: escritorio
      formato: "cadastro do cliente (JSON)"
      obrigatorio: true
      muda_resultado: false
    - documento: "planilha de controle de faturamento do escritório"
      origem: escritorio
      formato: "planilha (CSV)"
      obrigatorio: true
      muda_resultado: true
  entrevista:
    - "para quais clientes é a rotina deste mês?"
    - "já chegou o faturamento do mês anterior de cada um?"
    - "algum cliente está acima de 80% do limite?"
    - "algum cliente emitiu, cancelou ou substituiu nota sem avisar?"
  pare_se:
    - "cliente acima de 80% do limite ou com receita acima dele (avisar a contadora)"
    - "faturamento do cliente não bate com as notas e os recebimentos"
    - "DAS em atraso com dívida"
    - "cliente quer contratar empregado"
    - "a regra de limite, DAS ou nota mudou e não foi conferida"
    - "MEI desenquadrado do Simei que passa ao Simples em 01/01/2027: conferir no PGDAS-D o módulo Receitas Anteriores à Opção até 20/12/2026 (dez/2025 a nov/2026) e até 20/01/2027 (dez/2026); sem revisão valem os valores pré-preenchidos (FIS-77)"
  fontes:
    - id: "comum:RFB-24"
      sustenta: "LC 238/2026: novo teto do MEI e remissão de dívidas; em 2026 o limite continua R$ 81.000,00"
      vigencia: "publicada em 21/10/2026"
      observacao: "art. 3º condiciona a ampliação do teto à previsão orçamentária: reconferir antes de usar o teto de 2027"
    - id: "fiscal:FIS-KB-005"
      sustenta: "LC 238/2026: limites de receita do MEI de 2027 (R$ 110.000,00) e 2028 (R$ 140.000,00) e remissão de dívidas do MEI"
      vigencia: "publicada em 21/10/2026"
    - id: "fiscal:FIS-KB-001"
      sustenta: "LC 123/2006: regras do Simples Nacional e do MEI que este POP aplica"
      vigencia: "compilada, em vigor"
    - id: "fiscal:FIS-KB-004"
      sustenta: "Perguntão do Simples Nacional e do MEI: interpretação oficial das regras do regime"
      observacao: "o Perguntão do MEI está desatualizado frente à LC 238/2026"
    - id: "fiscal:FIS-KB-026"
      sustenta: "Anexo XI da Resolução CGSN 140/2018: ocupações permitidas ao MEI com o CNAE de cada uma"
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação"
    - id: "fiscal:FIS-KB-152"
      sustenta: "roteiro do módulo Receitas Anteriores à Opção do PGDAS-D: MEI desenquadrado que entra no Simples em 01/01/2027 confirma receita e folha até 20/12/2026 e 20/01/2027"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/limite_mei.py"
    dados:
      - "dados/mei-limite-2026.json"
    descricao: "faturamento acumulado no ano, percentual do limite usado, quanto falta e o resumo de 4 linhas do dia 25 (limite_mei.py)"
  meio:
    tipo: checklist
    caminho: "checklists/FIS-03.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar a planilha de controle, as mensagens dos dias 5, 15 e 25 e o resumo em Clientes/<cliente>/<AAAA-MM>/FIS-03/"
    - item: cadastro_cliente
      para: "saber o CNAE, o mês de início da atividade e se o MEI tem empregado"
    - item: dado
      para: "faturamento do mês e dos meses anteriores do ano, com notas emitidas e recebido"
      modelo: "modelos/FIS-03-faturamento-mei.exemplo.csv"
    - item: dado
      para: "comprovante do DAS do mês"
      como_obter: "o cliente manda o comprovante do banco; se não mandar, cobrar no lembrete do dia 15"
      obrigatorio: false
  entrega: "pacote do mês por cliente: planilha de controle com faturamento lançado e % do limite, mensagem do dia 5 pedindo o faturamento, lembrete do dia 15 com o tutorial do DAS, resumo de 4 linhas do dia 25 preenchido com o alerta do mês e lista de pendências por cliente; o envio só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "no registro de cada cliente: faturamento do mês lançado, % do limite atualizado, comprovante do DAS guardado ou cobrado, resumo de 4 linhas enviado até o dia 25 e as três tarefas do mês marcadas como feitas"
    - "DASN-Simei e revisão de outubro agendadas no Notion"
  reverificar_em: "2027-01-04"
  casos_de_borda:
    - "cliente que não responde ao pedido do dia 5"
    - "receita recebida no CPF"
    - "transferência entre contas próprias contada como receita"
    - "cliente que emitiu nota errada"
    - "virada de ano com mudança de regra"
  caso_teste: "evaluations/casos/FIS-03.md"
  passa_para: "FIS-02 se entrar cliente novo; revisão MEI x ME em outubro e DASN-Simei em abril e maio, ainda nesta rotina; migração para ME vai para o FIS-30 em diante, conforme o caso"
  executora: ac-fiscal
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, reverificar_em, casos_de_borda, caso_teste, passa_para]
---

# FIS-03 · POP | MEI Lucrativo: rotina mensal do acompanhamento (dias 5, 15 e 25)

> **Como a IA ajuda neste POP:** a IA prepara as mensagens dos dias 5 e 15, lança o faturamento informado, roda o limite_mei.py para o acumulado do ano e o percentual do limite (alerta do escritório em 80%) e escreve o resumo de 4 linhas do dia 25. O DAS é gerado pela contadora no PGMEI (FIS-31): a IA não entra em sistema da Receita. Nada vai ao cliente sem o ok da contadora.

## Passo a passo (texto do POP da Day)

> **Objetivo:** entregar todo mês o que o MEI comprou (faturamento controlado, DAS lembrado, resumo de 4 linhas e alertas) numa rotina fixa que cabe na agenda do escritório e mostra valor ao cliente.

### Informações do processo

- **Processo:** entrega mensal e anual do acompanhamento de MEI
- **Departamento:** Fiscal
- **Tipo · Recorrência:** POP · mensal (dias 5, 15 e 25), com marcos anuais
- **Quando usar:** todo mês, para cada cliente ativo do acompanhamento de MEI
- **Responsável:** analista; CEO revisa os alertas e a revisão MEI × ME
- **Sistemas:** Notion (registro do cliente e tarefas recorrentes), WhatsApp, PGMEI ou app MEI oficial, Emissor Nacional de NFS-e, app Nota Fiscal Fácil, planilha de controle de faturamento
- **Versão:** 1.0 · nov/2026
- **Fonte:** Kit Código MEI Lucrativo, PDFs revisados de 07/11/2026: Passo a passo da guia DAS; Manual de nota fiscal do MEI; Roteiro comercial completo (entregáveis)

### Orientações de uso

Crie no Notion três tarefas recorrentes por cliente (dias 5, 15 e 25) e as tarefas anuais do passo 5 (o cadastro está no FIS-02). Registre cada receita uma vez e concilie as notas com os recebimentos. A migração de MEI para ME e a regularização de débitos são extras, cobrados à parte. Todo material para o cliente leva a logo do escritório, prints reais sem dados de cliente e valores atualizados.

> **Confira a norma vigente antes de usar.** Limite de faturamento, regras de nota fiscal a partir de 2027, valores e prazos do DAS e da declaração anual vêm do material do kit (LC 238/2026 e regras do MEI) e não foram conferidos aqui. A própria revisão do kit deixou em aberto a composição do DAS em 2027, os juros de atraso, o prazo de opção pelo Simei em 2027, as condições da remissão e as regras estaduais e municipais. Confira na fonte oficial antes de mandar alerta ou orientação ao cliente.

### 1 · Dia 5: pedir e registrar o faturamento

**Responsável:** analista

1. Peça o faturamento do mês anterior. Mensagem modelo (complemento): "Oi, [nome]! Me manda o seu faturamento de [mês]? Pode ser o total vendido e onde você recebeu (conta do negócio, CPF, maquininha)."
2. Registre cada receita uma vez e concilie as notas emitidas com os recebimentos.
3. Transferência entre contas próprias não é receita: não some.
4. Receita da atividade recebida no CPF pode entrar na conta do limite: some.
5. Atualize o % do limite usado no registro do cliente. Acima de 80%, avise a CEO e prepare o alerta do dia 25.
6. Sem resposta, cobre de novo antes do dia 15 (complemento).

### 2 · Dia 15: lembrar do DAS

**Responsável:** analista

Mande o lembrete com o tutorial personalizado do PGMEI (Passo a passo da guia DAS do kit):

1. Informe o CNPJ.
2. Clique em Emitir Guia de Pagamento (DAS).
3. Escolha o ano.
4. Marque o mês. Confira a coluna de situação; se estiver em atraso, informe a data de pagamento.
5. Clique em Apurar/Gerar DAS e baixe o PDF.
6. Pague por código de barras, QR Pix ou lotérica e guarde o comprovante na pasta do mês.

**Lembretes ao cliente (do kit):**

- O DAS é devido mesmo sem faturamento e vence no dia 20 do mês seguinte (confira no ano).
- Gere só no PGMEI ou no app MEI oficial. Alerte sobre golpe de DAS por WhatsApp ou Pix.
- Peça o comprovante e marque o pagamento no registro do cliente.

### 3 · Dia 25: enviar o resumo de 4 linhas

**Responsável:** analista; a CEO revisa os alertas

**Modelo (complemento; o kit cita o resumo mas não traz o modelo):**

```txt
Resumo de [mês] · [nome do negócio]
1. Faturou no mês: R$ [valor]
2. Acumulado no ano: R$ [valor]
3. Falta para o limite: R$ [valor] ([%] do limite usado)
4. Alerta do mês: [uma frase]
```

**Ideias de alerta do mês, a partir do calendário de temas do kit:**

| Época | Alerta |
| --- | --- |
| Novembro e dezembro | Preparação para as regras do ano seguinte |
| Janeiro | Novo limite e opção pelo Simei |
| Fevereiro e março | Dados para a declaração |
| Abril e maio | Declaração anual (DASN-Simei) |
| Junho e julho | Regularização de dívidas |
| Agosto e setembro | Controle do limite |
| Outubro | Continuar MEI ou virar ME |

### 4 · Orientar a nota fiscal quando o cliente precisar

**Responsável:** analista

1. Mande o manual de nota fiscal personalizado do kit: NFS-e no Emissor Nacional (primeiro acesso, configurações, até 10 favoritos, emissão simplificada ou completa) ou app Nota Fiscal Fácil (cadastro com PIN e NCM).
2. Cancelar ou substituir nota: só depois de o cliente falar com a contadora.
3. Não ensine "nota em toda venda" como regra universal. A emissão depende da operação (venda para empresa ou para pessoa física) e da regra vigente no ano: confira a operação.
4. Use a tabela de erros comuns do manual para responder dúvidas.

### 5 · Cuidar dos marcos anuais e da revisão MEI × ME

**Responsável:** analista; CEO na revisão MEI × ME

| Quando | O que fazer |
| --- | --- |
| Abril e maio | DASN-Simei (o kit indica vencimento em 31/05; confira no ano) |
| Outubro | Avaliar continuar MEI ou virar ME. A migração é outro serviço (extra) |
| Quando a regra muda | Avisar o cliente (entregável do pacote) |
| Faturamento acima do limite | Orientar a migração, que é outro serviço |
| Cliente quer contratar empregado | Rever o pacote (Crescimento) e a folha, que é extra |

## Erros comuns

- Registrar a mesma receita duas vezes.
- Contar transferência entre contas próprias como receita.
- Esquecer a receita da atividade recebida no CPF.
- Deixar o cliente gerar DAS por link de terceiros.
- Atrasar o resumo do dia 25.
- Cliente cancelar ou substituir nota sem falar com a contadora.
- Esquecer a declaração anual ou a revisão de outubro.

> **Critério de conclusão:** no registro de cada cliente, faturamento do mês lançado, % do limite atualizado, comprovante do DAS guardado ou cobrado, resumo de 4 linhas enviado até o dia 25 e as três tarefas do mês marcadas como feitas; DASN-Simei e revisão de outubro agendadas no Notion.

## Como fazer com IA

**Onde a IA ajuda:** montar o resumo de 4 linhas e o alerta do mês a partir dos números já conferidos.

```txt
Você é assistente de uma contadora que acompanha MEIs.
Dados do mês, já conferidos por mim (sem nome, CPF ou CNPJ):
- Mês: [mês]
- Faturamento do mês: R$ [valor]
- Acumulado no ano: R$ [valor]
- Limite que vale para este cliente: R$ [valor que eu conferi]
- Situação do DAS: [pago ou pendente]
- Tema do mês no calendário: [ex.: declaração anual]

Escreva o resumo em exatamente 4 linhas: faturou no mês, acumulado no ano, quanto falta para o limite (em reais e em %), alerta do mês em uma frase.
Depois, uma mensagem de WhatsApp de até 3 linhas para enviar junto. Tom simples e tranquilo, sem assustar.
Não invente regra nem prazo: use só os dados que eu informei.
```

**Cuidados:** nunca cole CPF, CNPJ ou extrato na IA. O limite e os prazos vêm da fonte oficial, não da IA. A analista confere as contas antes de enviar.

## Referências do método

- Kit Código MEI Lucrativo · Passo a passo da guia DAS (PDF revisado de 07/11/2026)
- Kit Código MEI Lucrativo · Manual de nota fiscal do MEI (PDF revisado de 07/11/2026)
- Kit Código MEI Lucrativo · Roteiro comercial completo (PDF revisado de 07/11/2026)
- Kit Código MEI Lucrativo · Calendário de Reels (calendário anual de temas)

> **Controle:** A validar · limite de faturamento do MEI e a sua aplicação (LC 238/2026), regras de nota fiscal a partir de 2027, vencimento do DAS e prazo da DASN-Simei do ano. Lacuna: o kit cita, mas não traz, a planilha de controle de faturamento e o modelo de resumo mensal.
