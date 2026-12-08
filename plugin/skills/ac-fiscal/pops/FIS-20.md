---
codigo: FIS-20
titulo: "POP | IRPF com processo blindado: política assinada, triagem, checklist, análise com IA, revisão anti-malha, transmissão e pós-envio"
departamento: Fiscal
skill_executora: ac-irpf
nivel: E1
onda: 2
fonte_notion: f8b5eecff00882cf8d53818f6aa77258
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "toda temporada de IRPF (preparação em janeiro, execução na temporada, pós-envio depois do prazo)"
  aplica_a:
    periodicidade: anual
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "política de atendimento assinada pelo cliente"
      origem: cliente
      formato: "aceite assinado (PDF ou mensagem)"
      obrigatorio: true
      muda_resultado: false
    - documento: "documentos do cliente (identificação, rendimentos, dedutíveis, patrimônio e dívidas)"
      origem: cliente
      formato: "PDF dos informes e comprovantes"
      obrigatorio: true
      muda_resultado: true
    - documento: "declaração do ano anterior"
      origem: contadora
      formato: "arquivo da declaração (DEC) ou recibo"
      obrigatorio: false
      muda_resultado: true
    - documento: "pré-preenchida da Receita"
      origem: contadora
      formato: "arquivo baixado pela contadora no e-CAC"
      obrigatorio: false
      muda_resultado: true
    - documento: "tabela de honorários de urgência"
      origem: escritorio
      formato: "tabela (PDF ou planilha)"
      obrigatorio: false
      muda_resultado: false
    - documento: "Planilha de Controle de Entregas"
      origem: escritorio
      formato: "planilha (CSV)"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "quais clientes entram na temporada e em qual pacote?"
    - "o cliente aceitou a política de atendimento?"
    - "os documentos estão completos?"
    - "o caso é simples, intermediário ou complexo?"
    - "já há declaração do ano anterior e pré-preenchida disponível?"
  pare_se:
    - "faltar documentação completa (o prazo só começa com ela)"
    - "cliente não aceitou a política e a contadora quer cobrar urgência"
    - "limites, prazo ou programa do exercício não foram conferidos no site da Receita"
    - "dado fica PENDENTE no relatório da IA"
    - "cliente não autorizou que os documentos passem pela IA (definir regra de LGPD antes)"
    - "acompanhamento da malha no e-CAC (feito pela contadora logada, nunca automatizar)"
  fontes:
    - id: "fiscal:FIS-KB-022"
      sustenta: "Lei 9.250/1995 (IRPF): rendimentos, deduções e declaração da pessoa física; Lei 9.249/1995 (IRPJ e CSLL)"
      vigencia: "compiladas, em vigor"
    - id: "fiscal:FIS-KB-014"
      sustenta: "Lei 15.270/2025: tributação de dividendos e IR mínimo da pessoa física (IRPFM)"
      vigencia: "desde 01/01/2026"
    - id: "fiscal:FIS-KB-036"
      sustenta: "Perguntas e Respostas da Receita, inclusive o da DIRPF do exercício, que a contadora confere a cada temporada"
    - id: "dp:dp-034"
      sustenta: "tabela mensal do IRRF de 2026 e a redução da Lei 15.270, usadas para conferir o imposto da pessoa física"
      vigencia: "2026"
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação"
    - id: "softwares:ECAC-06"
      sustenta: "Termo de Uso da RFB, item 7.2: condutas vedadas, entre elas robôs e contornar procuração; por isso a IA prepara e a contadora clica no sistema da Receita"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/conferir_informes.py"
    dados: []
    descricao: "conferência anti-malha informes x declaração (conferir_informes.py da ac-irpf) e resumo, ok e registro do recibo (pacote_irpf.py da ac-irpf); o imposto é apurado no programa da Receita e a escala de urgência é tabela comercial do FIN-03"
  meio:
    tipo: checklist
    caminho: "checklists/FIS-20.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar documentos, relatório da análise, checklist anti-malha e recibo em Clientes/<cliente>/<AAAA>/FIS-20/"
    - item: dado
      para: "controle da temporada por cliente: política aceita, autorização para IA, documentação completa, status e pendências"
      modelo: "modelos/FIS-20-controle-entregas.exemplo.csv"
    - item: dado
      para: "documentos do cliente (informes, recibos, bens e dívidas)"
      como_obter: "o cliente manda pelo canal seguro, a partir da lista do FIS-52"
    - item: dado
      para: "declaração do ano anterior e pré-preenchida"
      como_obter: "a contadora baixa no e-CAC logada; a IA não entra no e-CAC"
      obrigatorio: false
  entrega: "dossiê do IRPF de cada cliente pronto para a contadora conferir: pasta com checklist de documentos executado (recebido, falta, divergente), relatório da análise por ficha com pendências, checklist anti-malha marcado (variação patrimonial, movimentação bancária, aluguel, modelo completo ou simplificado) e mensagem ao cliente com resultado e honorário; a transmissão e o acompanhamento no e-CAC só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora confere o quadro preparado, entra no sistema da Receita com o login dela e transmite ou emite ela mesma; a IA não entra no sistema"
  evidencia:
    - "política enviada e aceita pelos clientes da temporada"
    - "cada cliente com pasta, checklist e status"
    - "relatório da IA revisado"
    - "checklist anti-malha marcado"
    - "recibo salvo na pasta"
    - "status \"transmitida\" e pós-envio registrados na Planilha de Controle de Entregas"
  reverificar_em: "2027-02-01"
  casos_de_borda:
    - "cliente que sumiu depois da triagem"
    - "cliente que manda documentos no último dia (tabela de urgência)"
    - "declaração com ganho de capital, renda variável ou exterior (caso complexo)"
    - "dependentes e despesas médicas com recibos incompletos"
    - "declaração retificadora ou em atraso"
    - "cliente que não pagou e quer agenda"
  caso_teste: "evaluations/casos/FIS-20.md"
  passa_para: "COM-31 (venda dos pacotes e pedido de indicação)"
  executora: ac-irpf
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, gate_humano, reverificar_em, casos_de_borda, caso_teste]
---

# FIS-20 · POP | IRPF com processo blindado: política assinada, triagem, checklist, análise com IA, revisão anti-malha, transmissão e pós-envio

> **Como a IA ajuda neste POP:** a IA confere a política assinada e a autorização para a IA, monta o checklist de documentos (recebido, falta, divergente), analisa as fichas e marca PENDENTE o que não fecha, roda a conferência anti-malha (conferir_informes.py da ac-irpf) com a declaração que a contadora preencheu, monta o resumo para o ok dela e, depois da transmissão, confere o recibo (pacote_irpf.py) e prepara a mensagem do resultado. A declaração é preenchida, conferida e transmitida pela contadora no programa e no e-CAC da Receita, sem automação (IN RFB 2.320/2026, art. 13; Termo de Uso, item 7.2).

## Passo a passo (texto do POP da Day)

> **Objetivo:** operar a temporada de IRPF com menos caos e menos erro: política aceita por todo cliente, triagem antes do preço, checklist de documentos, análise assistida por IA com revisão profissional, revisão anti-malha, transmissão com recibo e pós-envio. "A declaração deixou de ser só digitação. Virou processo técnico com responsabilidade." (Guia do kit)

### Informações do processo

- **Processo:** temporada de IRPF pessoa física, do aviso à carteira ao pós-envio
- **Departamento:** Fiscal
- **Tipo · Recorrência:** POP · anual (preparação em janeiro, execução na temporada, pós-envio depois do prazo)
- **Quando usar:** toda temporada de IRPF. A venda dos pacotes está no COM-31
- **Responsável:** CEO (política, preço e conferência final dos casos complexos) · Analista (triagem, documentos, análise, transmissão e pós-envio)
- **Sistemas:** Planilha de Controle de Entregas do kit (ou Notion), programa da Receita (PGD) ou Meu Imposto de Renda, e-CAC, assistente de IA configurado com o roteiro do kit, WhatsApp e e-mail
- **Versão:** 1.0 · nov/2026
- **Fonte:** Kit IRPF Sem Surto com IA Vitalício (KIRPFSS): Roteiro IRPF Blindado Anti-Erros, Guia "Imposto de Renda sem Surto", Pacote Anti-Atraso (Tabela de Honorários de Urgência, Modelo de Política de Atendimento, Trilha de 5 Mensagens, Script de Ligação e Checklist de Adoção), Planilha de Controle de Entregas e Diagnóstico Estratégico do Escritório

### Orientações de uso

Este POP é a operação; a venda, com pacotes e triagem, está no COM-31. Regras fixas do Guia do kit: "sem pagamento, sem agenda", "prazo só começa com documentação completa" e "Sem triagem, sem preço". Regra de organização: "1 cliente = 1 pasta / 1 checklist / 1 status". A preparação de janeiro segue o Checklist de Adoção do Pacote Anti-Atraso: 5 passos, cerca de 1 hora. Os materiais são da temporada 2026: revise datas, limites e valores antes de usar no ano seguinte.

> **Confira antes de cada temporada.** Limites de obrigatoriedade, prazo de entrega e programa da Receita mudam todo ano; os valores do kit são do exercício 2026. Confira as regras do exercício no site da Receita Federal antes de usar. A Política de Atendimento e a tabela de urgência são regras comerciais com o cliente: valide o texto com advogado antes de enviar. O material não trata de LGPD nem do consentimento do cliente para que os documentos dele passem por uma ferramenta de IA: defina essa regra antes de usar o assistente. Não use argumento de mudança na faixa de isenção do IR sem conferir a norma.

### 1 · Preparar a temporada (janeiro)

**Responsável:** CEO

1. Defina o honorário base X. A Tabela de Honorários de Urgência do kit recomenda "mínimo de R$ 197,00"; confira o seu valor pelo FIN-03.
2. Defina a escala de urgência (referência da tabela entregue no kit):

| Envio dos documentos | Honorário |
| --- | --- |
| 5 dias ou mais antes do prazo | X |
| 4 dias antes | X + 30% |
| 3 dias antes | X + 50% |
| 2 dias antes | X + 75% |
| Último dia | X + 100% |

3. Personalize o Modelo de Política de Atendimento (1 página), feito "pra TODO cliente assinar no início da temporada", com as regras do Guia: sem pagamento, sem agenda; o prazo só começa com a documentação completa; a tabela de urgência.
4. Dispare a política para a carteira em janeiro, por e-mail e WhatsApp, e peça o "OK" de cada cliente.
5. Programe a Trilha de 5 Mensagens no calendário: M1 em D-15, M2 em D-7, M3 em D-4, M4 em D-2 e M5 em D-1.
6. Mapeie a temporada com o Diagnóstico Estratégico e a Planilha de Controle de Entregas: quem será atendido, em que pacote e com que status.

### 2 · Triar e pedir os documentos

**Responsável:** Analista

1. Confirme a obrigatoriedade pelas regras do exercício publicadas pela Receita (os limites que o kit traz são do exercício 2026).
2. Faça a triagem do caso (simples, intermediário ou complexo) e confirme o pacote vendido no COM-31.
3. Envie a Lista Completa de Documentos (Checklist Blindado) e o Guia Profissional para Clientes. Categorias do Roteiro: identificação, rendimentos, dedutíveis, patrimônio e dívidas.
4. Abra 1 pasta, 1 checklist e 1 status por cliente.
5. Mensagem de abertura (Guia do kit):

```txt
Olá, [nome]. Iniciamos a temporada do Imposto de Renda [ano]. Para garantir sua entrega com prazo e organização, preciso que seus documentos sejam enviados até [data]. Assim que receber, faço a triagem do seu caso e sigo com os próximos passos.
```

### 3 · Cobrar os documentos sem vai e volta

**Responsável:** Analista

1. Siga a Trilha de 5 Mensagens; cada mensagem tem versão longa, enxuta e formal. M1 enxuta:

```txt
Oi [NOME_DO_CLIENTE]! Temporada do IR começou. Pra fechar a sua com calma, preciso dos documentos até [DATA_D-7]. Depois disso entra a tabela de urgência (lembra da política?).
```

2. Aplique a tabela de urgência só a quem aceitou a política. Mensagem do nível de 30%:

```txt
Como estamos dentro da semana do deadline, sua declaração entra na tabela de urgência conforme combinado na Política de Atendimento: honorário com 30 por cento de acréscimo. Total: [valor X+30%]. Confirma pra eu começar?
```

3. Cliente sumiu: use o Script de Ligação "Cliente Sumiu" do kit.
4. Atualize o status na Planilha de Controle de Entregas a cada contato.

### 4 · Analisar com IA e preencher

**Responsável:** Analista

1. Com a documentação completa, organize a pasta do cliente.
2. Rode o assistente de IA configurado com o roteiro do kit: triagem, lacunas e pendências e relatório por ficha.
3. Leia primeiro as pendências do relatório: dado que falta fica PENDENTE e volta para o cliente; não se completa no chute.
4. Preencha no programa da Receita (PGD ou Meu Imposto de Renda), ficha a ficha, na ordem do Roteiro IRPF Blindado: importar a declaração do ano anterior; importar a pré-preenchida (gov.br prata ou ouro); lançar rendimentos tributáveis, isentos e de tributação exclusiva; lançar despesas dedutíveis; declarar bens "pelo valor de aquisição"; declarar dívidas.
5. Lembre o limite que a própria página do kit declara: a IA não transmite por você e não substitui sua responsabilidade técnica.

### 5 · Revisar contra a malha e transmitir

**Responsável:** Analista (revisão e transmissão) · CEO (conferência dos casos do pacote Completo)

- [ ] Variação patrimonial conferida
- [ ] Operações financeiras e movimentação bancária coerentes com rendimentos e bens
- [ ] Aluguel reconciliado
- [ ] Modelo completo ou simplificado escolhido
- [ ] Pendências do programa verificadas
- [ ] Declaração transmitida e recibo salvo na pasta do cliente
- [ ] Resultado (a pagar ou a restituir) verificado e informado ao cliente
- [ ] Status atualizado no controle de entregas

Os 3 pontos que mais geram malha fina, segundo o Roteiro, são evolução patrimonial, operações financeiras e movimentação bancária. Do Guia: "O risco moderno não é 'um fiscal desconfiar'. É o sistema encontrar incoerência."

### 6 · Pós-envio

**Responsável:** Analista

1. Acompanhe a malha no e-CAC.
2. Guarde os documentos por 5 anos, como orienta o Guia do kit.
3. Envie ao cliente o recibo e o resultado e siga para o pedido de indicação do COM-31.
4. Ao fim da temporada, registre quem atrasou, quem pagou urgência e o que travou, para ajustar a política do ano seguinte (complemento).

## Erros comuns

- Começar a declaração sem a documentação completa.
- Dar preço sem triagem.
- Cobrar urgência de quem não aceitou a política.
- Copiar o relatório da IA sem revisar.
- Usar limites e datas da temporada anterior.
- Mandar documentos do cliente para a IA sem avisar o cliente.

> **Critério de conclusão:** política enviada e aceita pelos clientes da temporada; cada cliente com pasta, checklist e status; relatório da IA revisado; checklist anti-malha marcado; recibo salvo na pasta; status "transmitida" e pós-envio registrados na Planilha de Controle de Entregas.

## Como fazer com IA

**Onde a IA ajuda:** organizar a pasta do cliente, apontar os documentos que faltam e montar um relatório por ficha para você revisar. Use o assistente de IA configurado com o roteiro do kit. O material descreve essa ferramenta de duas formas diferentes: confira na área de membros qual ferramenta você usa e se ela exige assinatura paga. Sem o assistente do kit, use este prompt:

```txt
Você é assistente de uma contadora na temporada do IRPF. Você não transmite, não decide e não completa dado que falta: marque PENDENTE.
Cliente: CASO-[nº]. Pacote: [Simples/Intermediário/Completo]. Ano-calendário: [ano].
Documentos recebidos (só o nome e o tipo, sem CPF nem valores identificáveis): [cole a lista]
Tarefas:
1. Compare com as categorias: identificação, rendimentos (tributáveis, isentos e de tributação exclusiva), despesas dedutíveis, bens e direitos, dívidas. Liste o que falta em cada uma.
2. Monte um relatório por ficha da declaração: o que preencher e de qual documento vem. Marque PENDENTE onde faltar dado.
3. Aponte pontos de atenção para a malha: evolução patrimonial, operações financeiras, movimentação bancária e aluguel.
4. Escreva uma mensagem curta de WhatsApp pedindo só os documentos que faltam.
Não cite limites, alíquotas ou prazos da Receita.
```

**Cuidados:** a IA não substitui a responsabilidade técnica: a contadora revisa cada ficha antes de transmitir. Use documentos do cliente na IA só com o cliente avisado e no mínimo necessário. Não cole senha do gov.br, certificado digital nem acesso ao e-CAC. Confira valores e regras do exercício na Receita.

## Referências do método

- Material: Kit IRPF Sem Surto com IA Vitalício (KIRPFSS): Roteiro IRPF Blindado Anti-Erros; Guia "Imposto de Renda sem Surto"; Pacote Anti-Atraso (Tabela de Honorários de Urgência, Modelo de Política de Atendimento, Trilha de 5 Mensagens, Script de Ligação "Cliente Sumiu" e Checklist de Adoção); Planilha de Controle de Entregas; Diagnóstico Estratégico do Escritório
- Material: Kit Comercial IRPF Lucrativo 2026 (KCIRL): regras de pagamento e prazo
- M12 · Esteira de produtos

> **Controle:** A validar · Política de Atendimento e tabela de urgência revisadas por advogado; regra de consentimento do cliente para uso de IA com os documentos (LGPD); limites de obrigatoriedade, prazo e regras do exercício conferidos na Receita · KIRPFSS (temporada 2026)
