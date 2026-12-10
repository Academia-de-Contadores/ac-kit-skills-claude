---
codigo: DPE-04
titulo: "POP | Raio-X 6x1: acompanhar, encerrar e oferecer o próximo serviço"
departamento: Departamento Pessoal
skill_executora: ac-dp
nivel: E1
onda: 2
fonte_notion: 6245eecff00882d6ac5a81685bb0a791
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "depois do aceite da entrega (DPE-03) até a data de fim de acompanhamento escrita na proposta; e todo mês para quem contratar o acompanhamento recorrente"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: []
    condicoes: [tem_funcionarios]
  entradas:
    - documento: "números do mês: horas extras e saldo do banco de horas por funcionário (fechamento do ponto)"
      origem: cliente
      formato: planilha
      obrigatorio: true
      muda_resultado: true
    - documento: "custo de pessoal e faturamento do mês, ou o percentual, do simulador do kit"
      origem: contadora
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: "limites de hora extra e de banco de horas da convenção coletiva"
      origem: portal
      formato: pdf
      obrigatorio: true
      muda_resultado: true
    - documento: "data de fim do acompanhamento escrita na proposta"
      origem: contadora
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: "férias e desligamentos do mês"
      origem: sistema
      formato: texto
      obrigatorio: false
      muda_resultado: true
  entrevista:
    - "qual a data de fim do acompanhamento escrita na proposta?"
    - "o cliente contratou o acompanhamento recorrente?"
    - "quais os limites de hora extra e banco de horas da CCT?"
    - "houve contratação, desligamento ou mudança de horário?"
  pare_se:
    - "pedido fora do escopo (responder com orçamento)"
    - "limites da CCT não informados"
    - "números do relatório sem conferência"
    - "depoimento ou indicação sem autorização escrita"
    - "data da segunda etapa da EC 141/2026 (42h semanais e 2 repousos a partir de 16/12/2026, apurados pela média do mês, e 40h a partir de 16/12/2027; sem acordo coletivo, até 8h24 em 5 dias até 15/12/2027 pela cautelar do STF) sem conferência"
  fontes:
    - id: "dp:dp-014"
      sustenta: "EC 141/2026: 42 horas semanais e 2 repousos a partir de 16/12/2026 e 40 horas a partir de 16/12/2027, sem redução de salário; cláusulas coletivas incompatíveis perdem efeito em 2 meses (art. 3º)"
      vigencia: "promulgada em 16/10/2026"
    - id: "dp:dp-238"
      sustenta: "Decreto 13.173/2026: limite semanal e 2 repousos apurados pela média do mês-calendário, também na 12x36 e nos turnos de revezamento (arts. 2º e 3º); divisor do salário-hora 210 para 42h e 200 para 40h, valendo sempre o mais favorável ao empregado (art. 5º)"
      vigencia: "decreto de 19/11/2026"
    - id: "dp:dp-239"
      sustenta: "Portaria MTE 2.041/2026: 2 repousos de 24 horas por semana, um de preferência no domingo; por norma coletiva, média de 2 por semana no mês com pelo menos 1 repouso a cada 6 dias seguidos de trabalho (art. 4º); 12x36 pela média do mês (art. 8º)"
      vigencia: "DOU de 23/11/2026, com retificações até 25/11/2026"
      observacao: "lida em resumo; a regra de arredondamento dos repousos do mês (art. 4º, § 4º) não foi lida na íntegra"
    - id: "dp:dp-240"
      sustenta: "STF, ADIs 8.041 e 8.042 (cautelar do Min. Flávio Dino): sem acordo coletivo até 15/12/2026, as 42h podem ser feitas em 5 dias de até 8h24, sem hora extra pelos 24 minutos, até 15/12/2027; 90 dias a partir de 16/12/2026 para renegociar as normas coletivas"
      vigencia: "cautelar de 12/11/2026, ainda sem referendo do plenário"
      observacao: "conferir no portal do STF antes de cada entrega"
    - id: "dp:dp-001"
      sustenta: "CLT: jornada de 8 horas por dia (art. 58) e até 2 horas extras por dia, com adicional de no mínimo 50% (art. 59)"
      vigencia: compilada
      observacao: "a base conferiu no texto os arts. 58 e 59; o texto da CLT ainda não reflete a EC 141/2026"
    - id: "dp:dp-036"
      sustenta: "Mediador do MTE: CCT ou ACT registrada do cliente, com vigência e cláusulas de jornada, compensação e banco de horas"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/calculo_eventos.py"
    dados:
      - "dados/parametros-trabalhistas.json"
    descricao: "não calcula: os números do mês vêm do fechamento do ponto e do simulador do kit; a data da segunda etapa e a escala conferidas em scripts/calculo_eventos.py jornada"
  meio:
    tipo: checklist
    caminho: "checklists/DPE-04-acompanhamento-raio-x.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar as entradas e o pacote em Clientes/<cliente>/<AAAA-MM>/DPE-04/"
    - item: dado
      para: "números do mês por funcionário"
      modelo: "modelos/DPE-04-acompanhamento.exemplo.csv"
    - item: dado
      para: "limites de hora extra e banco de horas da CCT"
      como_obter: "a contadora consulta a CCT ou o ACT do cliente no Mediador do MTE (dp:dp-036) e salva o extrato em PDF na pasta do pacote"
    - item: dado
      para: "custo de pessoal sobre o faturamento do mês"
      como_obter: "a analista roda o simulador do kit com o custo de pessoal e o faturamento do mês e salva o relatório em PDF na pasta do pacote"
    - item: dado
      para: "data de fim do acompanhamento"
      como_obter: "está na proposta aceita, na subpasta 01 do cliente"
  entrega: "relatório mensal pronto (custo de pessoal sobre o faturamento em %, quem está perto do limite, ajustes por férias e desligamentos), registro de encerramento e checklist de encerramento EXECUTADO, mensagem de orçamento para pedidos fora do escopo e tarefa da revisão da segunda etapa. O envio ao cliente só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "registro de encerramento enviado ao cliente"
    - "checklist de encerramento completo"
    - "tarefa da revisão da segunda etapa criada no Notion"
    - "próximo serviço e data de retomada registrados no CRM"
    - "para quem contratou o recorrente, tarefa mensal criada e primeiro relatório entregue"
  reverificar_em: "2027-03-16"
  casos_de_borda:
    - "pedido fora do escopo"
    - "funcionário desligado ou contratado depois da entrega"
    - "mudança do horário de funcionamento"
    - "cliente que não quer o recorrente"
    - "indicação com benefício em serviço"
    - "depoimento sem autorização"
  caso_teste: "evaluations/casos/DPE-04.md"
  passa_para: "FIN-05 (BPO financeiro e análise de custos), PED-02 (planejamento tributário), PED-01 (esteira de produtos)"
  executora: ac-dp
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, fontes, calculo, meio, preparo, caso_teste]
---

# DPE-04 · POP | Raio-X 6x1: acompanhar, encerrar e oferecer o próximo serviço

> **Atualização de legislação (10/12/2026).** A EC 141/2026 (`dp:dp-014`) fixa 42h semanais com 2 repousos a partir de 16/12/2026 e 40h a partir de 16/12/2027, sem redução de salário nem de piso. O Decreto 13.173/2026 (`dp:dp-238`) manda apurar o limite semanal e os 2 repousos pela média do mês-calendário (inclusive na 12x36 e nos turnos de revezamento) e fixa o divisor da hora em 210 (42h) e 200 (40h), valendo sempre o divisor mais favorável ao empregado, inclusive o menor da CCT. A Portaria MTE 2.041/2026 (`dp:dp-239`) detalha os repousos: 2 por semana, de 24h seguidas, um de preferência no domingo; por norma coletiva, média de 2 por semana no mês, com pelo menos 1 repouso a cada 6 dias de trabalho. Cautelar do STF nas ADIs 8.041 e 8.042 (`dp:dp-240`, 12/11/2026, ainda sem referendo do plenário): sem acordo coletivo até 15/12/2026, as 42h podem ser feitas em 5 dias de até 8h24, sem hora extra pelos 24 minutos, até 15/12/2027; há 90 dias a partir de 16/12/2026 para renegociar as cláusulas coletivas. A escala 6x1 de 44h deixa de caber em 16/12/2026. Conferir no STF se a cautelar segue valendo antes de cada entrega.

> **Como a IA ajuda neste POP:** monta o relatório do mês só com números do ponto, da folha e do simulador, aponta quem está perto do limite da CCT e prepara o encerramento, a mensagem de orçamento e a tarefa da segunda etapa pelo checklist `checklists/DPE-04-acompanhamento-raio-x.md`; quem envia é a contadora.

## Passo a passo (texto do POP da Day)

> **Objetivo:** fechar a consultoria sem virar suporte ilimitado, transformar o projeto pontual em acompanhamento mensal da escala e levar o cliente ao próximo degrau da escada de serviços.

### Informações do processo

- **Processo:** acompanhamento pós-entrega, encerramento e oferta do serviço recorrente
- **Departamento:** Departamento Pessoal
- **Tipo · Recorrência:** POP · mensal (acompanhamento recorrente) e por demanda (encerramento de cada consultoria)
- **Quando usar:** depois do aceite da entrega (DPE-03) até a data de fim de acompanhamento escrita na proposta, e todo mês para quem contratar o acompanhamento recorrente
- **Responsável:** analista de DP; CEO na oferta do próximo serviço e na reunião trimestral
- **Sistemas:** Notion (Clientes Mensais, CRM, tarefas da equipe), simulador do kit, folha e controle de ponto
- **Versão:** 1.0 · nov/2026
- **Fonte:** Kit Raio-X 6x1 Lucrativo: Aula 03 (Quanto cobrar); materiais 09 (Como precificar) e 15 (Checklist de entrega)

## Orientações de uso

A Day, na aula 03: "Tudo que exige acompanhamento, a gente consegue agregar muito valor para o nosso cliente." O acompanhamento incluso vai até a data escrita na proposta (ex.: 15 ou 30 dias). Depois disso, o que o cliente pedir vira orçamento ou acompanhamento recorrente. A escada que a Day propõe depois da escala: revisão de escala (porta de entrada) → acompanhamento da escala (recorrência) → BPO financeiro e análise de custos (FIN-05) → planejamento tributário (PED-02). Para encaixar no portfólio, veja o PED-01.

> **Atenção:** Confira a norma vigente antes de usar. A data da segunda etapa da jornada (que define quando fazer a revisão para 40h) vem do material do kit (EC 141/2026) e não foi conferida aqui. Limites de hora extra e de banco de horas usados nos alertas dependem da convenção coletiva de cada cliente. Confira antes de agendar a revisão e de mandar alertas.

### 1 · Acompanhar até a data da proposta

**Responsável:** analista de DP

| Momento (kit) | O que conferir (complemento) |
| --- | --- |
| Início da escala nova | Se começou como combinado e se a equipe recebeu o comunicado |
| Fim da primeira semana | Cobertura de cada horário e ajustes pequenos |
| Fechamento do ponto | Horas, hora extra e banco de horas do mês |
| Fim do prazo da proposta | Encerramento (passo 3) |

Faça só pequenos ajustes que não mudam custo nem cobertura. O resto vira orçamento.

### 2 · Responder pedidos fora do escopo

**Responsável:** analista de DP, com a CEO

"Não existe suporte ilimitado." Pedidos que o kit manda responder com orçamento:

| Pedido do cliente | Resposta |
| --- | --- |
| Contratou ou desligou e quer refazer a escala | Orçamento |
| Mudou o horário de funcionamento | Orçamento |
| Escala de 40h, se não foi contratada | Orçamento ou revisão da segunda etapa como serviço próprio |
| Fazer aditivos e colher assinaturas | Orçamento (ou a oferta com implantação, DPE-02) |
| Reunião com a equipe | Orçamento |
| Regra nova | Orçamento |
| Dúvida depois do prazo | Orçamento ou acompanhamento recorrente |

**Mensagem modelo (complemento):** "Esse ponto não está no escopo da revisão que fizemos. Te mando um orçamento ainda hoje, ou podemos incluir no acompanhamento mensal da escala."

### 3 · Encerrar o projeto

**Responsável:** analista de DP

- [ ] Nota fiscal separada emitida
- [ ] Pagamento recebido (parcela final)
- [ ] Pasta do cliente completa
- [ ] Datas de início e fim do acompanhamento anotadas
- [ ] Registro de encerramento enviado ao cliente (modelo no material 15)
- [ ] Revisão da segunda etapa (40h) sugerida e tarefa futura criada no Notion para a data da segunda etapa (confira a data)
- [ ] Pedido de indicação feito (Mensagem 4 do kit, com benefício em serviço, ex.: um mês de acompanhamento grátis por indicação)
- [ ] Depoimento só com autorização escrita
- [ ] Próximo serviço apresentado (acompanhamento de custos ou BPO financeiro)

### 4 · Rodar o acompanhamento mensal da escala

**Responsável:** analista de DP; reunião trimestral com a contadora

**Preço (referência do método):** a partir de R$ 150 por mês (sugestão do kit: R$ 150 até 10 funcionários + R$ 10 por funcionário adicional). Confira a margem no FIN-03.

**O que entra todo mês (kit):**

- [ ] Relatório mensal de hora extra e banco de horas
- [ ] Alerta de funcionário perto do limite
- [ ] Ajuste da escala em férias e desligamentos
- [ ] Custo de pessoal sobre o faturamento
- [ ] 1 reunião por trimestre para revisar os custos

**Rotina (complemento):** faça o relatório logo depois do fechamento do ponto e da folha e crie no Notion uma tarefa recorrente mensal por cliente, com responsável.

**Fala da Day (adaptada da aula 03):** "Olha aqui: este colaborador está fazendo muita hora extra. Sabe quanto ele está te custando agora, na escala nova?"

### 5 · Levar o cliente ao próximo degrau

**Responsável:** CEO

| Degrau | Serviço | POP |
| --- | --- | --- |
| Porta de entrada | Revisão de escala | DPE-01 a DPE-03 |
| Recorrência | Acompanhamento da escala | Este POP, passo 4 |
| Financeiro | BPO financeiro e análise de custos | FIN-05 |
| Estratégia | Planejamento tributário | PED-02 |

**Rotina no Notion sugerida pelo kit:** cliente entra pelo grupo A, B ou C → status de prospecção (mensagem 1, follow-ups) → reunião → proposta → aceite → etapas da entrega com checkbox → acompanhamento com data de fim → encerramento → gatilho de upsell (acompanhamento mensal, BPO financeiro, planejamento tributário) → tarefa futura da revisão da segunda etapa.

Registre no CRM o próximo serviço oferecido e a data de retomada.

## Erros comuns

- Virar suporte ilimitado depois do prazo da proposta.
- Fazer de graça o que está fora do escopo.
- Esquecer de criar a tarefa da revisão da segunda etapa.
- Pedir ou publicar depoimento sem autorização escrita.
- Encerrar sem oferecer o acompanhamento recorrente.

> **Critério de conclusão:** registro de encerramento enviado; checklist de encerramento completo; tarefa da revisão da segunda etapa criada no Notion; próximo serviço e data de retomada registrados no CRM; para quem contratou o recorrente, tarefa mensal criada e primeiro relatório entregue.

## Como fazer com IA

**Onde a IA ajuda:** transformar os números do mês em relatório curto para o cliente, com os alertas.

```txt
Você é analista de Departamento Pessoal e faz o acompanhamento mensal da escala de um cliente.
Dados do mês (funcionários por código, sem nomes): [tabela com código, horas extras no mês, saldo do banco de horas, férias ou desligamentos]
Limite de banco de horas e de hora extra que vale para este cliente, conforme a convenção: [preencha]
Custo total de pessoal no mês: R$ [valor] · Faturamento do mês: R$ [valor]

Escreva um relatório de até 10 linhas para o empresário:
1. Custo de pessoal sobre o faturamento (em %).
2. Quem está perto do limite e o que sugiro.
3. Ajustes de escala necessários por férias ou desligamentos.
4. Um ponto para a próxima reunião trimestral.
Tom claro e direto, sem jargão. Não invente limite: use só o que eu informei.
```

**Cuidados:** use códigos, nunca nomes, CPF ou salários individuais. Os limites vêm da convenção coletiva, não da IA. A analista confere os números antes de enviar.

## Referências do método

- Kit Raio-X 6x1 Lucrativo · Aula 03 – Quanto cobrar
- Kit Raio-X 6x1 Lucrativo · Material 09 – Como precificar
- Kit Raio-X 6x1 Lucrativo · Material 15 – Checklist de entrega

> **Controle:** A validar · data da segunda etapa (40h) da EC 141/2026 para agendar a revisão; limites de hora extra e de banco de horas usados nos alertas, conferidos na convenção coletiva de cada cliente.
