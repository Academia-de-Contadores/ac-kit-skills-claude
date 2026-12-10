---
codigo: DPE-03
titulo: "POP | Raio-X 6x1: entregar a consultoria e implantar a nova escala"
departamento: Departamento Pessoal
skill_executora: ac-dp
nivel: E1
onda: 2
fonte_notion: 18f5eecff00882cfab3501b89b50096f
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "depois do aceite e da primeira parcela (DPE-02), a cada consultoria vendida"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: []
    condicoes: [tem_funcionarios]
  entradas:
    - documento: "aceite escrito da proposta e comprovante da primeira parcela"
      origem: cliente
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: "dados de jornada da equipe (entrada, saída e intervalo por dia)"
      origem: cliente
      formato: planilha
      obrigatorio: true
      muda_resultado: true
    - documento: "convenção coletiva (extrato do Mediador)"
      origem: portal
      formato: pdf
      obrigatorio: true
      muda_resultado: true
    - documento: "equipe com função, tipo de contrato e casos especiais"
      origem: cliente
      formato: planilha
      obrigatorio: true
      muda_resultado: true
    - documento: "relatório do simulador do kit"
      origem: contadora
      formato: pdf
      obrigatorio: true
      muda_resultado: true
  entrevista:
    - "em que data os dados ficaram completos?"
    - "qual a CCT e a vigência dela?"
    - "há aprendiz, estagiário, tempo parcial, intermitente, noturno, gestante ou menor de 18 anos?"
    - "a implantação foi contratada?"
    - "quem decide e quem comunica a equipe?"
  pare_se:
    - "falta a convenção coletiva"
    - "dado estimado usado para apresentar solução pronta"
    - "sem aceite ou sem primeira parcela"
    - "jornada diária acima de 8h sem base coletiva (exceto até 8h24 em 5 dias, até 15/12/2027, pela cautelar do STF nas ADIs 8.041 e 8.042; conferir se ainda vale)"
    - "aditivo não assinado antes do início"
    - "regra da EC 141/2026 (42h semanais e 2 repousos a partir de 16/12/2026, apurados pela média do mês, e 40h a partir de 16/12/2027; sem acordo coletivo, até 8h24 em 5 dias até 15/12/2027 pela cautelar do STF) sem conferência na norma"
    - "qualquer sugestão de reduzir salário ou piso"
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
    - id: "dp:dp-081"
      sustenta: "Lei 605/1949: repouso semanal remunerado de 24 horas (art. 1º), a regra de 1 repouso que vale até 15/12/2026"
      vigencia: compilada
      observacao: "artigo não lido no texto oficial pela base"
    - id: "dp:dp-036"
      sustenta: "Mediador do MTE: CCT ou ACT registrada do cliente, com vigência e cláusulas de jornada, compensação e banco de horas"
    - id: "dp:dp-040"
      sustenta: "Portaria MTP 671/2021 compilada: registro e controle de ponto (REP)"
      vigencia: "compilada em 21/07/2026"
      observacao: "portarias do MTE sobre a 5x2 publicadas depois de 23/11/2026 não estão nela"
    - id: "dp:dp-044"
      sustenta: "eSocial, NT S-1.3 nº 08/2026: novos tipos de jornada (tpJornada 13 a 19) para a EC 141/2026, em produção a partir de 01/12/2026"
      vigencia: "NT 08/2026 de 24/11/2026"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/calculo_eventos.py"
    dados:
      - "dados/parametros-trabalhistas.json"
    descricao: "horas por dia e por semana, intervalo e repousos da escala de hoje e da escala nova contra as regras de 16/12/2026 e 16/12/2027: scripts/calculo_eventos.py jornada; custos dos caminhos só do simulador do kit"
  meio:
    tipo: checklist
    caminho: "checklists/DPE-03-entrega-raio-x.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar as entradas e o pacote em Clientes/<cliente>/<AAAA-MM>/DPE-03/"
    - item: cadastro_cliente
      para: "saber quem são os funcionários, o regime e se a folha roda no Domínio"
    - item: dado
      para: "jornada de cada funcionário por dia"
      modelo: "modelos/jornada-atual.exemplo.csv"
    - item: dado
      para: "equipe com função, tipo de contrato e casos especiais"
      modelo: "modelos/DPE-03-equipe.exemplo.csv"
    - item: dado
      para: "convenção coletiva do cliente"
      como_obter: "a contadora consulta a CCT ou o ACT do cliente no Mediador do MTE (dp:dp-036) e salva o extrato em PDF na pasta do pacote"
    - item: dado
      para: "aceite escrito e comprovante da primeira parcela"
      como_obter: "a contadora salva o aceite (e-mail ou WhatsApp) e o comprovante na subpasta 01 do cliente"
    - item: dado
      para: "relatório do simulador do kit"
      como_obter: "a analista roda o simulador do kit e exporta só a aba Relatório em PDF para a subpasta 03"
  entrega: "pasta do cliente com as 5 subpastas e os entregáveis prontos: relatório do simulador (só a aba Relatório) em PDF, recomendação de 1 página, nova escala da primeira etapa (grade de 3 semanas), resumo ao cliente, comunicado à equipe, checklist de implantação, modelo de aditivo e ata da reunião. O envio ao cliente só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "pasta do cliente com as 5 subpastas completas"
    - "data de dados completos anotada"
    - "relatório exportado só da aba Relatório"
    - "ata e aceite escrito da entrega arquivados"
    - "parcela final cobrada"
    - "se contratada, aba Implantação concluída e aditivos assinados antes do início"
  reverificar_em: "2027-03-16"
  casos_de_borda:
    - "estagiário usado para cobrir escala"
    - "dados estimados"
    - "convenção sem cláusula clara"
    - "rodízio de domingo"
    - "cliente que não responde (silêncio não é concordância)"
    - "implantação não contratada"
  caso_teste: "evaluations/casos/DPE-03.md"
  passa_para: "DPE-04 (acompanhamento e encerramento)"
  executora: ac-dp
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, fontes, calculo, meio, preparo, caso_teste]
---

# DPE-03 · POP | Raio-X 6x1: entregar a consultoria e implantar a nova escala

> **Atualização de legislação (10/12/2026).** A EC 141/2026 (`dp:dp-014`) fixa 42h semanais com 2 repousos a partir de 16/12/2026 e 40h a partir de 16/12/2027, sem redução de salário nem de piso. O Decreto 13.173/2026 (`dp:dp-238`) manda apurar o limite semanal e os 2 repousos pela média do mês-calendário (inclusive na 12x36 e nos turnos de revezamento) e fixa o divisor da hora em 210 (42h) e 200 (40h), valendo sempre o divisor mais favorável ao empregado, inclusive o menor da CCT. A Portaria MTE 2.041/2026 (`dp:dp-239`) detalha os repousos: 2 por semana, de 24h seguidas, um de preferência no domingo; por norma coletiva, média de 2 por semana no mês, com pelo menos 1 repouso a cada 6 dias de trabalho. Cautelar do STF nas ADIs 8.041 e 8.042 (`dp:dp-240`, 12/11/2026, ainda sem referendo do plenário): sem acordo coletivo até 15/12/2026, as 42h podem ser feitas em 5 dias de até 8h24, sem hora extra pelos 24 minutos, até 15/12/2027; há 90 dias a partir de 16/12/2026 para renegociar as cláusulas coletivas. A escala 6x1 de 44h deixa de caber em 16/12/2026. Conferir no STF se a cautelar segue valendo antes de cada entrega.

> **Como a IA ajuda neste POP:** confere a escala de hoje e a escala nova de cada grupo com o script de jornada, separa os casos especiais e prepara recomendação, escala, comunicado e checklist de implantação pelo checklist `checklists/DPE-03-entrega-raio-x.md`; a revisão técnica, a reunião e o envio são da contadora.

## Passo a passo (texto do POP da Day)

> **Objetivo:** entregar a revisão de escala com dados completos, análise no simulador, reunião de decisão e aceite por escrito e, quando contratada, implantar a nova escala com a formalização feita antes de ela começar.

### Informações do processo

- **Processo:** entrega da consultoria Raio-X 6x1 (etapas 1 a 5 do checklist de entrega do kit)
- **Departamento:** Departamento Pessoal
- **Tipo · Recorrência:** POP · por demanda (a cada consultoria vendida)
- **Quando usar:** depois do aceite e da primeira parcela (DPE-02)
- **Responsável:** analista de DP (coleta, simulador, implantação); contadora ou CEO (revisão técnica e reunião de entrega)
- **Sistemas:** Notion (Clientes Mensais, tarefas da equipe), simulador do kit, sistema de folha, controle de ponto, eSocial, pasta do cliente
- **Versão:** 1.0 · nov/2026
- **Fonte:** Kit Raio-X 6x1 Lucrativo: Aula 03 (Quanto cobrar); materiais 02 (Manual de uso do simulador), 06 (Roteiro de apresentação), 08 (Resumo técnico) e 15 (Checklist de entrega)

## Orientações de uso

O prazo da entrega conta da data em que os dados ficaram completos: anote essa data. Sem convenção coletiva no arquivo, não há conclusão. Na aula 03, a Day resume o trabalho em cerca de uma hora de conversa para o diagnóstico e outra para a entrega; o kit estima 3h de analista e 2h de contadora para até 5 funcionários. O acompanhamento e o encerramento seguem no DPE-04.

> **Atenção:** Confira a norma vigente antes de usar. As regras da EC 141/2026 e os modelos de escala vêm do material do kit e não foram conferidos aqui; o divisor da hora está no Decreto 13.173/2026 (210 para 42h e 200 para 40h, ou o menor da CCT); o kit marca como "a confirmar" o uso de acordo individual para ampliar a jornada diária. Aditivos, acordos de compensação e jornada diária acima de 8h dependem da convenção coletiva e devem ser revisados pelo advogado do cliente. "LIMITES CONFERIDOS" no simulador não é conformidade jurídica integral.
>
> **Nunca oriente:** reduzir salário, "pejotizar", alterar contrato sem acordo formal, prometer data sem fonte ou marcar "Sim" na planilha para destravar resultado sem evidência.

### 1 · Abrir o projeto

**Responsável:** analista de DP

- [ ] Aceite escrito do cliente ("De acordo com a proposta nº [000/2026]")
- [ ] Cobrança emitida e primeira parcela recebida
- [ ] Pasta do cliente criada com: 01 Proposta e aceite · 02 Dados recebidos · 03 Simulador · 04 Entregáveis · 05 Acompanhamento
- [ ] Cópia do simulador vazio na pasta 03
- [ ] Agenda reservada para a análise e a reunião de entrega
- [ ] Tarefas do projeto criadas no Notion, com responsável e prazo (complemento)

### 2 · Coletar os dados e fazer o diagnóstico da equipe

**Responsável:** analista de DP; a contadora conduz a conversa de diagnóstico

1. Envie a mensagem de coleta no mesmo dia do aceite, pedindo:

- [ ] Entrada, saída e intervalo de cada funcionário por dia (espelho de ponto ou quadro de horários)
- [ ] Horário de abertura e fechamento por dia
- [ ] Mínimo de pessoas por faixa de horário e função
- [ ] Acordo de compensação ou banco de horas assinado
- [ ] Restrições de folga
- [ ] Planos de contratar, abrir unidade ou mudar horário

2. Salários e cargos já vêm da folha: não peça de novo.
3. Faça a conversa de diagnóstico da equipe com o empresário (aula 03): qual é a função de cada colaborador, quais áreas são primordiais, quais não sofrem impacto e onde provavelmente será preciso contratar. O próprio empresário começa a enxergar os gargalos.
4. Leia a convenção coletiva em 15 minutos: confira vigência e abrangência; busque (Ctrl+F) "jornada", "compensação", "banco de horas", "repouso", "domingo", "feriado", "extra", "noturno" e "6x1"; anote percentuais e limites na aba Configurar; procure termo aditivo recente; marque as cláusulas que podem perder efeito com a nova regra.
5. Separe os casos especiais antes de lançar na planilha: estagiário (não entra e não cobre escala), aprendiz (sem hora extra nem banco de horas), tempo parcial, horista, intermitente, doméstica (orientar à parte), comissionista, noturno, gestante, menor de 18 anos, cargo de confiança, alta remuneração e contrato com a administração pública.
6. Anote a data de dados completos. É dela que conta o prazo.
7. Cobre o que faltar uma vez por dia. Se ainda faltar, adiante com o horário do contrato marcado como "estimado" e nunca apresente solução pronta com dado estimado.

### 3 · Analisar no simulador e preparar os entregáveis

**Responsável:** analista de DP; revisão técnica da contadora

**Ordem das abas:**

| Aba | O que fazer |
| --- | --- |
| Cópia | Trabalhe numa cópia do arquivo vazio |
| Configurar | Escritório, empresa, regime, convenção, horário de funcionamento, presença mínima |
| Jornada atual | Lance os horários e confira o indicador de dados completos |
| Nova escala | Horas, 2 repousos, limite diário |
| Intervalos | Início de cada pausa (sem ele, o horário não conta como cobertura) |
| Cobertura | Cada bloco por função e mínimo |
| Cenários | Evidência e revisão de cada alternativa. Banco de horas só com plano de saldo, compensação, cobertura e custo |
| Revisão técnica | Marque concluída só se foi feita |
| Relatório | Confira e exporte só esta aba |

**Ordem para desenhar a nova escala:** (1) mínimo de pessoas por bloco de horário e função; (2) folga de domingo em rodízio; (3) folga móvel nos dias mais fracos; (4) horários e intervalos; (5) cobertura conferida bloco a bloco. "Presença no dia não é cobertura."

**Por que hora extra não resolve (para explicar ao cliente):** tem limite diário, a habitualidade gera reflexos e indenização quando é suprimida e ela não substitui o segundo repouso.

**Entregáveis, sempre com a marca do escritório:**

- [ ] Relatório do simulador em PDF (quem muda, horas que faltam, caminhos com custo)
- [ ] Recomendação em 1 página, ou diagnóstico de pendências se faltar dado
- [ ] Nova escala da primeira etapa (grade de 3 semanas quando há rodízio de domingo) e nota sobre a segunda etapa
- [ ] Resumo para o cliente (modelo 13 do kit)
- [ ] Comunicado à equipe
- [ ] Checklist de implantação (aba Implantação)
- [ ] Checklist de formalização, quando mudar horário, compensação ou houver dia acima de 8h
- [ ] Modelo de aditivo de compensação, quando for o caso

### 4 · Fazer a reunião de entrega e colher o aceite

**Responsável:** contadora ou CEO

1. Confirme a reunião na véspera, com quem decide.
2. Conduza em até 1h, no roteiro do material 06: diagnóstico → cenários, do mais caro ao recomendado → nova escala → decisões.
3. Preencha a ata durante a reunião. Registre as orientações de risco que o cliente recusar.
4. Saia com: caminho escolhido (ou data para decidir), data de início, quem comunica a equipe e quem formaliza.
5. No mesmo dia, envie ata, relatório, escala, comunicado e checklist de implantação e peça confirmação escrita ("De acordo com a entrega de [data]"). Sem resposta, cobre uma vez e registre. Silêncio não é concordância.
6. Cobre a parcela final.

### 5 · Implantar a nova escala (só se contratada)

**Responsável:** analista de DP

1. Preencha a aba Implantação com responsável e prazo de cada item.
2. Faça a formalização nesta ordem:

| Ordem | Item | Observação |
| --- | --- | --- |
| 1 | Aditivo contratual de jornada | Precisa existir antes de a escala começar. Revisado pelo advogado do cliente |
| 2 | Base coletiva para dia acima de 8h | Só com convenção ou acordo coletivo (até 15/12/2027, dia de até 8h24 em 5 dias cabe sem acordo, pela cautelar do STF) |
| 3 | Controle de ponto parametrizado | Atualizado antes da data de início |
| 4 | eSocial | Alteração contratual (S-2206) de cada empregado afetado; admissões novas já com a jornada nova |
| 5 | Folha | Divisores e rubricas (hora extra, DSR sobre hora extra, noturno, faltas) |
| 6 | Quadro de horários e comunicado por escrito à equipe | Pelo menos 1 semana antes do início |

3. Confira se a atualização de folha e eSocial já faz parte do contrato de honorários, para não cobrar duas vezes.
4. Se a implantação não foi contratada, a empresa executa (com o advogado dela) e isso fica escrito na ata.

## Erros comuns

- Começar sem a primeira parcela ou sem aceite escrito.
- Concluir sem a convenção coletiva no arquivo.
- Usar estagiário para cobrir escala.
- Apresentar solução pronta com dado estimado.
- Aceitar silêncio como concordância.
- Começar a escala nova antes de o aditivo existir.
- Mandar ao cliente o PDF do curso ou exportar outras abas além do Relatório.

> **Critério de conclusão:** pasta do cliente com as 5 subpastas completas; data de dados completos anotada; relatório exportado só da aba Relatório; ata e aceite escrito da entrega arquivados; parcela final cobrada; se a implantação foi contratada, aba Implantação concluída, aditivos assinados antes do início e ponto, eSocial e folha atualizados.

## Como fazer com IA

**Onde a IA ajuda:** a Day sugere gravar a conversa de diagnóstico e transcrever com IA para mapear funções e gargalos. A IA também ajuda a redigir o comunicado à equipe. O kit traz 11 comandos prontos no material 10, sempre com revisão.

```txt
Você é analista de Departamento Pessoal.
Vou colar a transcrição da conversa de diagnóstico com o empresário (com os nomes dos colaboradores trocados por códigos C1, C2, C3...).

Tarefa:
1. Monte uma tabela: código do colaborador, função, dias e horários citados, área, se a área é primordial (sim/não) e observações.
2. Liste o mínimo de pessoas por faixa de horário e função que o empresário mencionou.
3. Aponte os gargalos e as dúvidas que eu preciso confirmar com o cliente.
4. Escreva um rascunho de comunicado à equipe, em tom acolhedor, sobre a nova escala que começa em [data], sem citar salários.
Não conclua nada sobre regra trabalhista: onde depender de regra, escreva [conferir na convenção e na norma vigente].
[cole a transcrição]
```

**Cuidados:** peça autorização ao cliente antes de gravar (complemento). Troque nomes por códigos e nunca cole CPF ou salários. A IA não substitui a leitura da convenção nem a revisão técnica: a contadora confere tudo antes de entregar.

## Referências do método

- Kit Raio-X 6x1 Lucrativo · Aula 03 – Quanto cobrar
- Kit Raio-X 6x1 Lucrativo · Material 02 – Manual de uso do simulador
- Kit Raio-X 6x1 Lucrativo · Material 06 – Roteiro de apresentação
- Kit Raio-X 6x1 Lucrativo · Material 08 – Resumo técnico da EC 141/2026
- Kit Raio-X 6x1 Lucrativo · Material 13 – Modelo de resumo para o cliente
- Kit Raio-X 6x1 Lucrativo · Material 15 – Checklist de entrega

> **Controle:** A validar · regras da EC 141/2026 (etapas, repousos, exceções), divisor da jornada intermediária no sistema de folha e formalização (aditivo, acordo ou convenção, jornada acima de 8h) com o advogado do cliente.
