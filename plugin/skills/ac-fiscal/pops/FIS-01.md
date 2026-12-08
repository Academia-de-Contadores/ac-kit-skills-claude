---
codigo: FIS-01
titulo: "POP | MEI Lucrativo: prospectar e vender o acompanhamento mensal de MEI"
departamento: Fiscal
skill_executora: ac-comercial
nivel: E1
onda: 2
fonte_notion: f085eecff0088293a60981de715cd8a8
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "para montar ou aumentar a carteira de MEI (prospecção diária de 30 minutos)"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "lista de leads MEI no CRM do Notion"
      origem: escritorio
      formato: "planilha do CRM (CSV)"
      obrigatorio: true
      muda_resultado: true
    - documento: "perfil do Instagram do lead"
      origem: portal
      formato: "link do perfil"
      obrigatorio: false
      muda_resultado: false
    - documento: "kit Código MEI Lucrativo (PDFs revisados de 07/11/2026)"
      origem: escritorio
      formato: PDF
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "qual a cidade e o público do escritório?"
    - "já existe perfil no Instagram com o checklist pronto?"
    - "quantos leads por dia o comercial consegue abordar?"
    - "há conversa de venda marcada para preparar?"
  pare_se:
    - "o lead pede para omitir receita ou emitir nota errada"
    - "a atividade não é permitida ao MEI e o lead não quer regularizar"
    - "vão falar de limite, nota ou dívida sem conferir a norma vigente"
    - "alguém pede disparo em massa ou automação de direct"
    - "pedirem preço sem a conversa de 15 minutos"
  fontes:
    - id: "fiscal:FIS-KB-005"
      sustenta: "LC 238/2026: limites de receita do MEI de 2027 (R$ 110.000,00) e 2028 (R$ 140.000,00) e remissão de dívidas do MEI"
      vigencia: "publicada em 21/10/2026"
    - id: "fiscal:FIS-KB-026"
      sustenta: "Anexo XI da Resolução CGSN 140/2018: ocupações permitidas ao MEI com o CNAE de cada uma"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica (a margem dos pacotes é conferida no FIN-03)"
  meio:
    tipo: checklist
    caminho: "checklists/FIS-01.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar a planilha de leads, as aberturas do dia e as propostas em Comercial/MEI/<AAAA-MM>/FIS-01/"
    - item: dado
      para: "lista de leads MEI do CRM com nome, perfil, detalhe real, status e próxima ação"
      modelo: "modelos/FIS-01-leads.exemplo.csv"
    - item: dado
      para: "kit Código MEI Lucrativo (PDFs revisados)"
      como_obter: "pasta do kit no Drive do escritório, versão de 07/11/2026 ou mais nova"
  entrega: "kit de prospecção pronto para a contadora conferir: planilha de leads MEI (nome, link do perfil, detalhe real, status, próxima ação com data), 10 aberturas personalizadas do dia, convite com dois horários, resumo dos achados das 7 perguntas com o pacote indicado e a proposta por escrito; o envio só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "perfil com o checklist completo"
    - "CRM de leads MEI com status e próxima ação com data"
    - "10 abordagens registradas por dia útil"
    - "cada conversa com as 7 respostas anotadas e proposta enviada por escrito"
    - "follow-ups dos dias 2, 5 e 10 registrados"
    - "métricas da semana anotadas"
  reverificar_em: null
  casos_de_borda:
    - "lead pode ter passado do limite de faturamento (orientar migração, outro serviço)"
    - "lead de profissão regulamentada por conselho"
    - "lead pede para parar (vira Não contatar)"
    - "lead que só quer preço"
    - "lead que já tem contador"
  caso_teste: "evaluations/casos/FIS-01.md"
  passa_para: "FIS-02 (onboarding do cliente MEI, depois do sim)"
  executora: ac-comercial
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, casos_de_borda, caso_teste]
---

# FIS-01 · POP | MEI Lucrativo: prospectar e vender o acompanhamento mensal de MEI

> **Como a IA ajuda neste POP:** a IA lê a lista de leads do CRM, escreve as 10 aberturas do dia com um detalhe real de cada perfil, monta o convite com dois horários e o resumo das 7 perguntas com o pacote indicado; confere a atividade do lead no Anexo XI (MEI permitido) e não cita limite nem dívida sem a LC 238/2026. Nada é enviado sem o ok da contadora, e a IA não faz disparo em massa nem automação de direct.

## Passo a passo (texto do POP da Day)

> **Objetivo:** encher a agenda de conversas com MEIs e transformar cada conversa de 15 minutos num cliente do acompanhamento mensal, com o pacote certo, proposta por escrito e sem prometer o que a contadora não controla.

### Informações do processo

- **Processo:** atração, prospecção ativa e venda do acompanhamento mensal de MEI
- **Departamento:** Fiscal
- **Tipo · Recorrência:** POP · diária (30 min de prospecção) e por demanda (conversas de venda)
- **Quando usar:** para montar ou aumentar a carteira de MEI. O kit foi feito para a contadora que quer sair da CLT, que abriu o escritório há pouco ou que já atende MEI e cobra pouco
- **Responsável:** comercial ou a própria CEO
- **Sistemas:** Instagram, WhatsApp, Notion (CRM de leads MEI), Canva, IA paga para os prompts do kit
- **Versão:** 1.0 · nov/2026
- **Fonte:** Kit Código MEI Lucrativo, PDFs revisados de 07/11/2026: Prospecção ativa no Instagram; Roteiro comercial completo; Calendário de Reels; Calendário de Stories; Carrosséis e estáticos com IA

### Orientações de uso

Use sempre a versão revisada (07/11/2026) dos PDFs: os originais de 03/11 têm afirmações fiscais que foram corrigidas, como ensinar "nota em toda venda" como regra. Este POP vai do perfil arrumado até o sim; o onboarding segue no FIS-02 e a rotina mensal no FIS-03. Os pacotes são referência do método: confira a margem no FIN-03. Meta de referência do kit (estimativa, não promessa): 200 abordagens → 60 respostas → 18 conversas → 5 clientes por mês.

> **Confira a norma vigente antes de usar.** O kit se apoia nas mudanças da LC 238/2026 (novo limite de faturamento do MEI, possibilidade de mais empregados, remissão de débitos federais) e nas regras de nota fiscal a partir de 2027. Essas regras vêm do material do produto e não foram conferidas aqui; o próprio kit manda conferir as fontes oficiais e deixa pendências abertas. Antes de postar, abordar ou falar de limite, nota ou dívida com o lead, confira a norma vigente. Não ensine "nota em toda venda" como regra universal e não trate a remissão como perdão automático.

### 1 · Preparar o perfil e o conteúdo

**Responsável:** CEO ou marketing

**Perfil, antes de prospectar:**

- [ ] Nome, categoria e CRC visíveis
- [ ] Bio diz quem você acompanha e em qual cidade
- [ ] 9 posts recentes sobre MEI, pelo menos 1 sobre as mudanças do próximo ano
- [ ] Destaques "Comece aqui", "Como funciona" e "Dúvidas de MEI"
- [ ] Link direto para o WhatsApp

**Ritmo de conteúdo do kit:**

| Formato | Ritmo | Como fazer |
| --- | --- | --- |
| Reels | 12 por mês, 3 por semana (seg, qua, sex) | Gancho (3 s) → regra (10 s) → o que fazer (15 s) → convite (5 s). Ciclo: D1 escolher 3 roteiros (30 min), D2 gravar os 3 (45 min), D3 editar, legendar e fazer capas (45 min), D4 programar (15 min). Responda nos primeiros 30 min depois de publicar |
| Stories | Calendário de 28 dias | 3 a 4 por dia útil e 1 a 2 no fim de semana; uma ideia e um pedido por dia. Semanas: atrair, educar, provar, convidar. Domingo, 30 min para planejar; todo dia, 10 min para gravar e 15 min para responder |
| Carrosséis e estáticos | Plano do mês com 8 carrosséis e 4 estáticos | Contexto → ideia → texto → revisão → design → publicação. Canva em 1080×1350 ou 1080×1440, com modelo fixo |

**Palavras-chave de chamada nos reels:** NOTA, LIMITE, DÍVIDA, RESUMO, EQUIPE, ACOMPANHAR.

**Revisão de cada post:** regra conferida na fonte, clareza, ética, sigilo, autorização e CRC no perfil. Preço não vai em post.

### 2 · Prospectar 30 minutos por dia

**Responsável:** comercial

Meta: 10 abordagens por dia. A primeira mensagem quer resposta, não venda.

| Tempo | O que fazer |
| --- | --- |
| 10 min | Achar leads e anotar no CRM |
| 5 min | Interagir com comentário verdadeiro (nada de "Top!") |
| 10 min | Enviar as 10 abordagens |
| 5 min | Responder e atualizar a próxima ação |

**Onde achar leads:** quem já interage com você (comece por aí); busca por lugar; busca por atividade ("salão [cidade]"); seguidores de parceiros (fornecedores, associações, coworkings).

**Filtro:** sim para negócio pequeno e ativo; talvez para quem pode ter passado do limite (pergunte com cuidado); não para profissão regulamentada por conselho, empresa grande ou perfil inativo.

**Sequência:** dia 1, abertura; dia 4, valor (ex.: oferecer mostrar em 10 minutos o que muda no limite); dia 8, encerramento respeitoso. Três contatos no máximo. Pediu para parar, parou: o lead vira "Não contatar". Sem disparo em massa nem automação de direct.

**Abertura modelo (complemento; o PDF de prospecção traz 5 aberturas prontas):**

> Oi, [nome]! Vi [detalhe real do seu perfil]. Sou contadora aqui em [cidade] e acompanho MEIs. Uma curiosidade: hoje você anota as suas vendas todo mês ou deixa para ver tudo no fim do ano?

**"Quanto custa?"** Não chute. Pergunte a atividade e se vende para pessoa física ou empresa, ofereça 15 minutos de conversa e a proposta por escrito.

**Convite, depois de 2 ou 3 trocas:** "Eu olharia [ponto 1] e [ponto 2]. Posso te explicar em 15 minutos. Prefere [dia/hora] ou [dia/hora]?" Pegue o WhatsApp, confirme por escrito e mande lembrete 1h antes.

**Status do CRM:** Lead novo → Abordado (agenda o dia 4) → Respondeu (anota a dor) → Conversa marcada → Cliente; ou Perdido / Não contatar.

### 3 · Preparar e conduzir a conversa de 15 minutos

**Responsável:** comercial ou CEO

**Preparação:**

- [ ] Olhar o Instagram do lead e anotar um detalhe real
- [ ] Reler as respostas no CRM
- [ ] Deixar a proposta e a tabela de pacotes abertas
- [ ] Conferir se a atividade está na lista de ocupações permitidas do MEI
- [ ] Reservar 15 minutos

**Etapas da conversa:**

| Etapa | Tempo | O que fazer |
| --- | --- | --- |
| Conexão | 2 min | Combinar a pauta: "vou te fazer perguntas, mostrar o que eu olharia e, se fizer sentido, explicar como ajudo" |
| Diagnóstico | 5 min | Fazer as 7 perguntas abaixo e aprofundar a dor |
| Achados | 3 min | Resumir com as palavras do cliente e apontar 2 ou 3 pontos, sem assustar |
| Solução | 3 min | Apresentar só o pacote indicado |
| Objeções | Conforme surgirem | Entender antes de responder |
| Fechamento | 2 min | Pergunta de escolha |

**As 7 perguntas do diagnóstico:**

| Pergunta | O que revela |
| --- | --- |
| 1. Qual a atividade e desde quando é MEI? | Enquadramento (ocupação permitida?) |
| 2. Quanto faturou no ano? | Limite (não sabe ou passou de 80%?) |
| 3. Recebe no CPF? | Risco no limite |
| 4. Vende para empresa ou pessoa física? | Nota fiscal e crédito do cliente empresa |
| 5. Tem ou pretende ter funcionário? | Custo e rotina |
| 6. DAS e declaração anual estão em dia? | Pendências |
| 7. O que mais te preocupa? | A dor principal, que guia a venda |

**Para aprofundar a dor:** "O que acontece se continuar assim até o ano que vem?" e "O que mudaria se estivesse resolvido?"

### 4 · Apresentar o pacote, tratar objeções e fechar

**Responsável:** comercial ou CEO

**Pitch do kit:** "Você cuida do negócio, eu cuido do resto: aviso do DAS, controle do limite, resumo de 4 linhas, declaração anual e aviso quando a regra muda."

Diga o valor e fique em silêncio. Apresente só o pacote indicado.

**Pacotes (referência do método, editáveis):**

| Pacote | Mensalidade | Indique quando o cliente |
| --- | --- | --- |
| Essencial | R$ 99/mês | Fatura pouco |
| Organizado | R$ 149/mês | Cresce, recebe em mais de um lugar ou está perto do limite |
| Crescimento | R$ 247/mês | Tem ou quer ter empregado, ou pensa em virar ME |

**Objeções (respostas prontas no Roteiro comercial):**

| Objeção | Caminho do kit |
| --- | --- |
| "MEI não precisa de contador" | Resposta no Roteiro comercial |
| "O aplicativo faz de graça" | Resposta no Roteiro comercial |
| "Está caro" | Ofereça o Essencial |
| "Vou pensar" / "Falar com marido ou sócio" | Marque data no CRM |
| "Agora não é o momento" | As regras mudam no início do ano (confira a data vigente) |
| "Já tenho contador" | Resposta no Roteiro comercial |
| "E se eu quiser cancelar?" | Aviso de [30] dias |
| "Garante que não vou pagar multa?" | Não garante: você faz a sua parte e avisa antes |

**Fechamento:** "Faz sentido começarmos? Prefere pagar dia [5] ou dia [15]?"

- Se disser sim: envie proposta e contrato (FIS-02). O diagnóstico sai em até 1 semana depois do primeiro pagamento.
- Se precisar pensar: marque uma data no CRM.
- Se disser não: peça permissão para voltar a chamar em [mês].

### 5 · Enviar a proposta, fazer o follow-up e saber quando não vender

**Responsável:** comercial

1. Envie a proposta por escrito logo depois da conversa, com os 2 pontos que serão resolvidos primeiro, os serviços, o valor, a periodicidade e o reajuste.
2. Follow-up: dia 2, "Conseguiu olhar?"; dia 5, uma novidade real sobre as regras do próximo ano; dia 10, encerre a proposta com cordialidade.
3. Não venda quando:

- [ ] A atividade não é permitida e o lead não quer regularizar
- [ ] O lead pede para omitir receita ou emitir nota errada
- [ ] O lead só quer preço e não envia dados
- [ ] O faturamento passou do limite: oriente a migração, que é outro serviço

## Erros comuns

- Chutar preço no direct ou falar preço em post.
- Passar de 3 contatos ou fazer disparo em massa.
- Prometer que o cliente não vai pagar multa.
- Ensinar "nota em toda venda" como regra universal.
- Usar os PDFs originais de 03/11 em vez dos revisados de 07/11.
- Fechar sem proposta por escrito.

> **Critério de conclusão:** perfil com o checklist completo; CRM de leads MEI com status e próxima ação com data; 10 abordagens registradas por dia útil; cada conversa com as 7 respostas anotadas e proposta enviada por escrito; follow-ups dos dias 2, 5 e 10 registrados; métricas da semana anotadas (respostas, conversas, propostas e fechamentos).

## Como fazer com IA

**Onde a IA ajuda:** personalizar as aberturas a partir do perfil público do lead e resumir os achados da conversa para a proposta. O kit traz 5 prompts prontos para os carrosséis, com as regras éticas embutidas.

```txt
Você é assistente comercial de uma contadora que acompanha MEIs em [cidade].
Perfil público do lead: [atividade, o que posta, um detalhe real]
O que ele respondeu até agora: [cole]

Tarefa:
1. Escreva 2 opções de primeira mensagem de até 3 linhas, citando o detalhe real, terminando numa pergunta fácil de responder. Sem preço e sem vender.
2. Se ele já respondeu, escreva o convite para uma conversa de 15 minutos com duas opções de horário: [dia/hora] ou [dia/hora].
3. Depois da conversa, com as respostas das 7 perguntas que vou colar, resuma os 2 ou 3 achados principais em linguagem simples e indique o pacote (Essencial, Organizado ou Crescimento) com o motivo.
Regras: não prometa resultado, não afirme regra fiscal (escreva [conferir regra vigente]) e não fale mal de outros contadores.
```

**Cuidados:** nunca cole CPF, CNPJ ou extrato na IA. A IA não confirma regra de MEI: confira na fonte oficial. A contadora revisa toda mensagem antes de enviar.

## Referências do método

- Kit Código MEI Lucrativo · Prospecção ativa no Instagram (PDF revisado de 07/11/2026)
- Kit Código MEI Lucrativo · Roteiro comercial completo (PDF revisado de 07/11/2026)
- Kit Código MEI Lucrativo · Calendário de Reels: 12 reels por mês
- Kit Código MEI Lucrativo · Calendário de Stories: 28 dias
- Kit Código MEI Lucrativo · Carrosséis e estáticos com IA

> **Controle:** A validar · regras da LC 238/2026 (limite de faturamento, empregados, remissão) e de nota fiscal do MEI a partir de 2027 usadas nos conteúdos e na conversa; lista de ocupações permitidas do MEI.
