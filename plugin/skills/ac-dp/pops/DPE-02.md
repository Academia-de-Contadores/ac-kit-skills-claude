---
codigo: DPE-02
titulo: "POP | Raio-X 6x1: conversa de venda, proposta e preço"
departamento: Departamento Pessoal
skill_executora: ac-dp
nivel: E1
onda: 2
fonte_notion: d395eecff008826280778131ad8e5ed4
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "depois do DPE-01, quando o cliente ou o lead aceitou conversar"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "dados do lead: funcionários (contam afastados e em férias), CCTs, unidades, implantação e decisores"
      origem: cliente
      formato: planilha
      obrigatorio: true
      muda_resultado: true
    - documento: "relatório do simulador do kit com a estimativa do cliente (PDF)"
      origem: contadora
      formato: pdf
      obrigatorio: true
      muda_resultado: true
    - documento: "margem conferida no FIN-03"
      origem: contadora
      formato: texto
      obrigatorio: true
      muda_resultado: true
  entrevista:
    - "quantos funcionários (contam afastados e em férias)?"
    - "há mais de uma CCT ou unidade?"
    - "os dados estão organizados?"
    - "o cliente quer a implantação também?"
    - "quem decide junto (sócios)?"
  pare_se:
    - "preço fora da régua sem conferir a margem no FIN-03"
    - "número do simulador apresentado como certeza"
    - "começar o trabalho antes da primeira parcela"
    - "proposta com campo entre colchetes"
    - "promessa de economia ou de data sem fonte (EC 141/2026 (42h semanais e 2 repousos a partir de 16/12/2026, apurados pela média do mês, e 40h a partir de 16/12/2027; sem acordo coletivo, até 8h24 em 5 dias até 15/12/2027 pela cautelar do STF))"
    - "sugestão de reduzir salário ou pejotizar"
  fontes:
    - id: "dp:dp-014"
      sustenta: "EC 141/2026: 42 horas semanais e 2 repousos a partir de 16/12/2026 e 40 horas a partir de 16/12/2027, sem redução de salário; cláusulas coletivas incompatíveis perdem efeito em 2 meses (art. 3º)"
      vigencia: "promulgada em 16/10/2026"
    - id: "dp:dp-238"
      sustenta: "Decreto 13.173/2026: limite semanal e 2 repousos apurados pela média do mês-calendário, também na 12x36 e nos turnos de revezamento (arts. 2º e 3º); divisor do salário-hora 210 para 42h e 200 para 40h, valendo sempre o mais favorável ao empregado (art. 5º)"
      vigencia: "decreto de 19/11/2026"
    - id: "dp:dp-240"
      sustenta: "STF, ADIs 8.041 e 8.042 (cautelar do Min. Flávio Dino): sem acordo coletivo até 15/12/2026, as 42h podem ser feitas em 5 dias de até 8h24, sem hora extra pelos 24 minutos, até 15/12/2027; 90 dias a partir de 16/12/2026 para renegociar as normas coletivas"
      vigencia: "cautelar de 12/11/2026, ainda sem referendo do plenário"
      observacao: "conferir no portal do STF antes de cada entrega"
    - id: "dp:dp-036"
      sustenta: "Mediador do MTE: CCT ou ACT registrada do cliente, com vigência e cláusulas de jornada, compensação e banco de horas"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/calculo_eventos.py"
    dados:
      - "dados/regua-raio-x.json"
    descricao: "preço da revisão = R$ 500 até 5 funcionários + R$ 50 por funcionário a partir do 6º, +20% com mais de uma CCT, + R$ 300 com implantação; acompanhamento sugerido R$ 150 até 10 funcionários + R$ 10 por funcionário adicional (régua interna do método, sem fonte oficial): scripts/calculo_eventos.py preco-raio-x"
  meio:
    tipo: modelo
    caminho: "modelos/DPE-02-proposta-raio-x.modelo.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar as entradas e o pacote em Clientes/<cliente>/<AAAA-MM>/DPE-02/"
    - item: dado
      para: "dados do lead para o preço"
      modelo: "modelos/DPE-02-lead.exemplo.csv"
    - item: dado
      para: "relatório do simulador do kit com a estimativa do cliente"
      como_obter: "a contadora roda o simulador do kit (planilha no Google Sheets) com a jornada do cliente e salva o relatório em PDF na pasta do pacote"
    - item: dado
      para: "margem conferida no FIN-03"
      como_obter: "a contadora confere a margem do preço no FIN-03 (custo da hora do escritório) e anota na pasta do pacote"
  entrega: "proposta (curta ou completa) preenchida com os números do simulador, escopo, preço pela régua com a conta mostrada, limites e validade; roteiro da ligação, respostas às objeções, mensagens de follow-up e texto da cobrança e da NFS-e separada. O envio e a cobrança só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "proposta enviada com os números do simulador, escopo, limites e validade"
    - "follow-ups registrados no CRM"
    - "aceite escrito, cobrança e NFS-e separada emitidas e primeira parcela recebida"
  reverificar_em: "2027-03-16"
  casos_de_borda:
    - "grupo econômico (soma os funcionários e aplica a régua uma vez)"
    - "várias unidades"
    - "dados desorganizados (levantamento à parte)"
    - "cliente hesitante (50% mais 50%)"
    - "lead de campanha (ligar em até 24h)"
    - "pedido de desconto (ceder na condição)"
  caso_teste: "evaluations/casos/DPE-02.md"
  passa_para: "DPE-03 (entrega da consultoria e implantação da nova escala), FIN-03 (custo e precificação)"
  executora: ac-dp
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, fontes, calculo, meio, preparo, caso_teste]
---

# DPE-02 · POP | Raio-X 6x1: conversa de venda, proposta e preço

> **Atualização de legislação (10/12/2026).** A EC 141/2026 (`dp:dp-014`) fixa 42h semanais com 2 repousos a partir de 16/12/2026 e 40h a partir de 16/12/2027, sem redução de salário nem de piso. O Decreto 13.173/2026 (`dp:dp-238`) manda apurar o limite semanal e os 2 repousos pela média do mês-calendário (inclusive na 12x36 e nos turnos de revezamento) e fixa o divisor da hora em 210 (42h) e 200 (40h), valendo sempre o divisor mais favorável ao empregado, inclusive o menor da CCT. A Portaria MTE 2.041/2026 (`dp:dp-239`) detalha os repousos: 2 por semana, de 24h seguidas, um de preferência no domingo; por norma coletiva, média de 2 por semana no mês, com pelo menos 1 repouso a cada 6 dias de trabalho. Cautelar do STF nas ADIs 8.041 e 8.042 (`dp:dp-240`, 12/11/2026, ainda sem referendo do plenário): sem acordo coletivo até 15/12/2026, as 42h podem ser feitas em 5 dias de até 8h24, sem hora extra pelos 24 minutos, até 15/12/2027; há 90 dias a partir de 16/12/2026 para renegociar as cláusulas coletivas. A escala 6x1 de 44h deixa de caber em 16/12/2026. Conferir no STF se a cautelar segue valendo antes de cada entrega.

> **Como a IA ajuda neste POP:** calcula o preço pela régua com o script `preco-raio-x`, preenche a proposta, o roteiro da ligação, o follow-up e o texto da cobrança pelo modelo `modelos/DPE-02-proposta-raio-x.modelo.md`, com os números só do simulador; quem envia, cobra e emite a NFS-e é a contadora.

## Passo a passo (texto do POP da Day)

> **Objetivo:** transformar o aviso em consultoria vendida: conversa curta com um número em reais do caso, preço pela régua do método e proposta formalizada, sem começar o trabalho antes da primeira parcela.

### Informações do processo

- **Processo:** venda da consultoria de revisão de escala/jornada (Raio-X 6x1)
- **Departamento:** Departamento Pessoal
- **Tipo · Recorrência:** POP · por demanda (no kit, dias 5 a 7 do plano de 7 dias)
- **Quando usar:** depois do DPE-01, quando o cliente ou o lead aceitou conversar
- **Responsável:** CEO (ou comercial treinada)
- **Sistemas:** Notion (CRM), simulador do kit, proposta curta ou completa (PPTX editável do kit), emissor de NFS-e
- **Versão:** 1.0 · nov/2026
- **Fonte:** Kit Raio-X 6x1 Lucrativo: Aula 03 (Quanto cobrar); materiais 04 (Guia da proposta e da entrega), 05 (Roteiro de vendas) e 09 (Como precificar)

### Orientações de uso

Rode a estimativa do cliente no simulador antes de ligar: a dor da conversa é um número em reais. A Day lembra que não se trata de cobrar a mais por cobrar: é um momento delicado para o caixa do cliente, e a contadora pode ser quem mostra o caminho e cobra por isso. A régua de preço é referência do método; confirme a sua margem no FIN-03. A entrega começa no DPE-03.

> **Atenção:** Confira a norma vigente antes de usar. As regras da EC 141/2026 usadas na conversa (etapas, datas, repousos) vêm do material do kit e não foram conferidas aqui. Antes de falar em prazo com o cliente, confira o texto oficial e a convenção coletiva dele. Mostre todo número como estimativa.

### 1 · Preparar a conversa

**Responsável:** CEO

1. Rode a estimativa do cliente no simulador (pelo menos a jornada atual e o custo de manter a equipe com hora extra).
2. Escolha o canal:

| Canal | Para quê |
| --- | --- |
| Ligação de 5 a 8 min | Abrir a conversa e marcar a reunião |
| WhatsApp | Avisar, confirmar e fazer follow-up. Não feche por texto |
| Reunião de 10 a 20 min | Mostrar o número e a proposta |

3. Regras do kit: cliente com sócio → reunião com todos os sócios; mais de 15 funcionários → reunião presencial; lead de campanha → ligar em até 24h.

### 2 · Ligar e conduzir a reunião

**Responsável:** CEO

Siga os 4 movimentos: **alerta → dor (um número em reais do caso) → solução (o método) → decisão (pedido fechado)**.

| Tempo | Etapa da ligação |
| --- | --- |
| 0 a 1 min | Abertura |
| 1 a 2 min | Alerta: a mudança da jornada |
| 2 a 5 min | Diagnóstico (perguntas abaixo) |
| 5 a 6 min | Dor: a estimativa já rodada no simulador |
| 6 a 8 min | Próximo passo, com duas opções de horário |

**Perguntas de diagnóstico (alimentam o simulador):**

- [ ] Quantos funcionários?
- [ ] Alguém trabalha de segunda a sábado?
- [ ] Horário de abertura e fechamento em cada dia
- [ ] Mínimo de pessoas por horário e função
- [ ] Paga hora extra hoje?
- [ ] Qual o sindicato e a convenção coletiva?
- [ ] Tem acordo de compensação ou banco de horas assinado?
- [ ] Tem horista, noturno ou tempo parcial?
- [ ] Planeja contratar ou abrir unidade?
- [ ] Quem decide junto?

**Pergunta-chave:** "O que te preocupa mais: o custo, a equipe ou o atendimento?"

**Frase-síntese (adaptada do kit):** "Eu reviso a jornada da sua equipe, confiro as regras e a cobertura de cada horário, estimo quanto cada caminho custa e te apresento tudo num relatório, para você decidir antes de a regra começar a valer."

Mostre o número sempre como estimativa, arredondado para baixo, ao lado do preço e sem conta de retorno.

### 3 · Calcular o preço

**Responsável:** CEO

**Régua do kit (referência do método; ajuste à sua realidade):**

| Oferta | O que inclui | Preço de referência |
| --- | --- | --- |
| Revisão de escala (principal) | Diagnóstico da equipe, simulação de custos de cada caminho, nova escala, relatório, recomendação por escrito, reunião de entrega, comunicado à equipe, modelo de aditivo de compensação quando for o caso e suporte até a data escrita na proposta (a Day cita 30 dias) | R$ 500 até 5 funcionários + R$ 50 por funcionário a partir do 6º |
| Revisão + implantação | Tudo da principal + aditivos preenchidos por funcionário (revisados pelo advogado do cliente), atualização de folha e eSocial, ajuste do ponto, conferência da 1ª folha na escala nova e revisão na virada para a segunda etapa | Régua + R$ 300 |
| Acompanhamento recorrente (DPE-04) | Relatório mensal de hora extra e banco de horas, alerta de funcionário perto do limite, ajuste da escala em férias e desligamentos, custo de pessoal sobre o faturamento e 1 reunião por trimestre | A partir de R$ 150/mês (sugestão: R$ 150 até 10 funcionários + R$ 10 por funcionário adicional) |

**Fórmula da oferta principal:** R$ 500 + (funcionários − 5) × R$ 50. Exemplos do kit: 6 funcionários = R$ 550; 12 = R$ 850; 20 = R$ 1.250; 30 = R$ 1.750; 50 = R$ 2.750.

**Ajustes:**

- Mais de uma convenção coletiva: cerca de +20%.
- Várias unidades: régua por unidade.
- Dados desorganizados: etapa de levantamento cobrada à parte.
- Grupo econômico: some os funcionários e aplique a régua uma vez.
- Contam: afastados e funcionários em férias. Não contam: sócio com pró-labore e cargo de confiança bem enquadrado.

**Custo interno de referência do kit (até 5 funcionários):** analista de DP 3h (R$ 35/h) + contadora 2h (R$ 100/h) = cerca de R$ 305, mais 10 min de analista por funcionário acima de 5. Refaça a conta com o custo da hora do seu escritório no FIN-03: custo da hora = (custos fixos + pró-labore desejado) ÷ horas produtivas.

**Pagamento:** à vista no aceite (padrão até R$ 750); 50% + 50% acima de R$ 750 ou com cliente hesitante; cartão em até 3x com a taxa embutida.

**Desconto:** não dê. Ceda na condição (parcelamento), em bônus de serviço com prazo, na regra de grupo ou em um mês de acompanhamento grátis por indicação.

### 4 · Tratar objeções e fechar

**Responsável:** CEO

1. Padrão para qualquer objeção: acolha → pergunte → responda com fato ou número → peça de novo.
2. O material 05 do kit traz resposta pronta para 18 objeções: honorário; "está caro"; desconto; sem dinheiro; esperar a regulamentação; falta de tempo; "pode mudar"; "meu RH faz"; "dou mais uma folga"; "pago hora extra"; "vou contratar"; "vou passar para PJ"; sócio; "vou pensar"; "manda por e-mail"; "outro contador cobra menos"; "empresa pequena"; "e se eu não fizer nada".
3. Fechamento: pedido direto; escolha entre dois sins (ex.: forma de pagamento); prazo real (só se for verdade); resumo do valor; validade da proposta.
4. Follow-up depois da reunião:

| Dia | Ação |
| --- | --- |
| 0 | PDF da proposta + mensagem |
| 2 | Áudio de 30 a 40 s |
| 5 | Lembrete da validade |
| 7 | Ligação pedindo decisão |
| 30 | Retomada |

### 5 · Enviar a proposta e formalizar o sim

**Responsável:** CEO

1. Preencha a proposta curta ou completa do kit (PPTX com a fala de cada slide) com os números do simulador do cliente, sem nenhum campo entre colchetes.
2. Escreva escopo, prazo, limites e validade (ex.: 7 dias).
3. Na apresentação: o problema (o custo de manter como está) vem antes do preço; fale o valor uma vez e fique em silêncio; compare; peça a decisão com pergunta fechada sobre o próximo passo.
4. Depois do sim, no mesmo dia:

- [ ] Confirme em uma frase
- [ ] Mande a lista de dados (DPE-03, passo 2)
- [ ] Pré-agende a reunião de entrega
- [ ] Emita a cobrança e a NFS-e separada do honorário mensal. Descrição sugerida no kit: "Consultoria de revisão de escala de trabalho e simulação de custos de pessoal, conforme proposta nº [número]". Confirme o código de serviço no seu município
- [ ] Atualize o status no CRM

5. **Regra de ouro:** não comece antes de receber a primeira parcela.

**Métricas de referência do kit (acompanhe no CRM):** ligação → reunião 60%; reunião marcada → realizada 80%; proposta → fechamento 40%.

## Erros comuns

- Tentar fechar pelo WhatsApp.
- Mostrar o número como certeza ou com conta de retorno.
- Dar desconto em vez de ceder na condição.
- Começar o trabalho antes da primeira parcela.
- Emitir a nota da consultoria junto com o honorário mensal.
- Mandar proposta com campos entre colchetes.

> **Critério de conclusão:** proposta enviada com os números do simulador, escopo, limites e validade; follow-ups registrados no CRM; no sim, aceite escrito, cobrança e NFS-e separada emitidas, primeira parcela recebida e reunião de entrega pré-agendada.

## Como fazer com IA

**Onde a IA ajuda:** preparar a fala da dor, o roteiro da ligação e as respostas às objeções a partir dos números do simulador.

```txt
Você é contadora consultora de Departamento Pessoal e vai ligar para um cliente.
Dados do caso (sem nomes): ramo [ramo], [número] funcionários, escala atual [descreva].
Estimativas do simulador: manter com hora extra R$ [valor]/ano; reorganizar a escala R$ [valor]; contratar R$ [valor].
Preço da revisão: R$ [valor].

Escreva:
1. Uma frase de dor com um único número, arredondado para baixo e apresentado como estimativa.
2. Um roteiro de ligação de 8 minutos: abertura (0-1), alerta (1-2), diagnóstico (2-5), dor (5-6), próximo passo com duas opções de horário (6-8).
3. Respostas no padrão acolha, pergunte, responda com fato ou número, peça de novo, para estas objeções: [liste].
Não prometa economia, não cite data de vigência e nunca sugira reduzir salário ou passar empregado para PJ.
```

**Cuidados:** a IA não decide preço nem regra; os números vêm do simulador e a contadora confere. Não cole nomes, CPF ou salários individuais. Revise o roteiro antes de usar.

## Referências do método

- Kit Raio-X 6x1 Lucrativo · Aula 03 – Quanto cobrar
- Kit Raio-X 6x1 Lucrativo · Material 04 – Guia da proposta e da entrega
- Kit Raio-X 6x1 Lucrativo · Material 05 – Roteiro de vendas (18 objeções)
- Kit Raio-X 6x1 Lucrativo · Material 09 – Como precificar

> **Controle:** A validar · regras e datas da EC 141/2026 usadas na conversa e na proposta; código de serviço da NFS-e no município do escritório.
