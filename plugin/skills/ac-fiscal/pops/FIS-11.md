---
codigo: FIS-11
titulo: "POP | Comunicar a Reforma à carteira e mapear os clientes do Simples e do MEI"
departamento: Fiscal
skill_executora: ac-reforma-tributaria-rag
nivel: E2
onda: 2
fonte_notion: 4225eecff00883bf876d81a71608825d
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "antes de oferecer o diagnóstico (FIS-10) ou o acompanhamento (FIS-13); quando sair norma nova; quando a carteira começar a perguntar"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: [simples, mei]
    condicoes: []
  entradas:
    - documento: "lista de clientes do Simples (ME/EPP) e de MEI em Clientes Mensais"
      origem: escritorio
      formato: "cadastro dos clientes (JSON) ou planilha"
      obrigatorio: true
      muda_resultado: true
    - documento: "regime, tipo de venda (B2B ou B2C), clientes grandes, faturamento aproximado, concentração de clientes"
      origem: contadora
      formato: "planilha (CSV)"
      obrigatorio: true
      muda_resultado: true
    - documento: "checklist de adequação do escritório (RSS)"
      origem: escritorio
      formato: "checklist (MD)"
      obrigatorio: false
      muda_resultado: false
  entrevista:
    - "o escritório já passou pelo checklist das 8 etapas?"
    - "quais clientes vendem para empresas grandes ou em cadeia B2B?"
    - "há norma nova que muda o texto da comunicação?"
    - "qual canal a carteira mais responde (WhatsApp ou e-mail)?"
  pare_se:
    - "o cliente quer cancelar a opção pelo regime regular de IBS/CBS depois de 20/12/2026 (fora da janela; próxima mudança só em março/2027, para o 2º semestre)"
    - "o cliente recebeu ressarcimento de CBS ou IBS no ano ou no anterior e quer voltar a recolher dentro do DAS (vedado pelo Decreto 12.955/2026, art. 41, § 5º)"
    - "o texto traz data, alíquota, prazo ou artigo que não foi conferido na norma vigente"
    - "a mensagem promete economia ou diz que o cliente vai pagar menos"
    - "faltar dado para classificar o cliente (marcar NÃO CALCULADO)"
    - "a CEO ainda não aprovou o texto"
    - "alguém quer mandar a mesma mensagem para toda a carteira"
  fontes:
    - id: "fiscal:FIS-KB-018"
      sustenta: "RAG da reforma tributária da AC (v2.3): fichas, contrato de busca e simulação da CBS de 2027 usados pela skill ac-reforma-tributaria-rag"
      vigencia: "foto de ago/2026"
      observacao: "CBS e IBS de 2027 podem mudar até 15/12/2026 (prazo do Senado): reverificar. Desde a foto de ago/2026 saíram o Acórdão TCU 2.933/2026, a Res. CGSN 194, o Ato Conjunto 7, a MP 1.399, o Decreto 13.194, a Res. CGIBS 23 e nova versão da NT 2025.002: até a reingestão do corpus, conferir em references/legislacao-vigente.md"
    - id: "fiscal:FIS-KB-002"
      sustenta: "Res. CGSN 140/2018 multivigente, com a Res. CGSN 194/2026: opção pelo regime regular de IBS/CBS encerrada em 30/10/2026 e cancelamento até 20/12/2026"
    - id: "comum:FED-40"
      sustenta: "Decreto 13.194/2026 (altera o Decreto 12.955/2026, art. 41, § 5º): optante do Simples que recebeu ressarcimento de CBS ou IBS no ano ou no anterior não sai do regime regular"
      vigencia: "02/12/2026"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica (a prioridade é uma classificação por critérios, não um cálculo)"
  meio:
    tipo: modelo
    caminho: "modelos/FIS-11-mapa-carteira.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar o mapa da carteira e as mensagens por perfil em Escritorio/Reforma/<AAAA-MM>/FIS-11/"
    - item: cadastro_cliente
      para: "ler regime e perfil de cada cliente da carteira"
    - item: dado
      para: "carteira com tipo de venda, cliente grande, crédito ao comprador, concentração e faturamento aproximado"
      modelo: "modelos/FIS-11-carteira.exemplo.csv"
  entrega: "mapa da carteira em planilha pronto para conferir (cliente, regime, B2B ou B2C, cliente grande, crédito ao comprador, concentração, prioridade alta, média ou baixa), MEI em lista à parte, tabela O que eu digo, O que eu não digo e O que precisa de dados, e uma mensagem pronta por perfil (Simples B2B, Simples B2C, MEI, Presumido e Real) mais o convite ao diagnóstico para prioridade alta; o envio só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "checklist do escritório revisto"
    - "tabela \"O que eu digo / O que eu não digo / O que precisa de dados\" aprovada pela CEO"
    - "carteira do Simples e do MEI com perfil e prioridade registrados em Clientes Mensais"
    - "mensagem enviada por perfil, com respostas e convites registrados no Controle de Vendas e Negociações"
    - "clientes de prioridade alta encaminhados ao COM-30"
  reverificar_em: "2026-12-16"
  casos_de_borda:
    - "cliente sem dado para classificar"
    - "cliente MEI que pode estar perto do limite"
    - "cliente que acha que pode esperar"
    - "cliente com faturamento concentrado em poucos compradores"
    - "cliente que já tem plano e vai direto ao FIS-13"
  caso_teste: "evaluations/casos/FIS-11.md"
  passa_para: "FIS-10 (diagnóstico), FIS-12 (dúvidas da carteira), FIS-13 (acompanhamento), COM-30 (venda do diagnóstico)"
  executora: ac-reforma-tributaria-rag
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, reverificar_em, casos_de_borda, caso_teste, executora]
---

# FIS-11 · POP | Comunicar a Reforma à carteira e mapear os clientes do Simples e do MEI

> **Atualização de legislação (10/12/2026): datas já confirmadas**
>
> O aviso "Confira a norma vigente" do passo a passo continua valendo; estas datas já foram conferidas e estão em `references/legislacao-vigente.md`:
>
> | Item | Data ou regra | Fonte |
> |---|---|---|
> | Opção pelo regime regular de IBS/CBS (1º semestre de 2027) | encerrada em 30/10/2026 | Res. CGSN 194/2026 (`fiscal:FIS-KB-002`) |
> | Cancelamento dessa opção | **até 20/12/2026**; depois, a próxima mudança é na janela de março/2027, para o 2º semestre (datas exatas no Portal do Simples) | Res. CGSN 194/2026 (`fiscal:FIS-KB-002`) |
> | Optante que recebeu ressarcimento de CBS ou IBS no ano ou no anterior | não pode sair do regime regular | Decreto 12.955/2026, art. 41, § 5º, com o Decreto 13.194/2026 (`comum:FED-40`) |
> | CBS | cobrada desde 01/01/2027; alíquota de 2027 pendente da resolução do Senado (prazo 15/12/2026) | LC 214/2025 (`fiscal:FIS-KB-112`) |
> | Simples em 2027 | Res. CGSN 196/2026: regime de caixa acaba, novos Anexos com CBS e IBS | `fiscal:FIS-KB-151` |
>
> Novas normas desde a foto do RAG (ago/2026): Decreto 13.194/2026 e Res. CGIBS 23/2026 (regulamentos da CBS e do IBS, `comum:FED-40` e `comum:FED-42`), MP 1.399/2026 (Imposto Seletivo, efeitos em 02/02/2027, `comum:FED-41`).

> **Como a IA ajuda neste POP:** a IA cruza o cadastro dos clientes com a planilha da carteira, classifica a prioridade (alta, média ou baixa) pelos critérios do POP, separa o MEI e escreve uma mensagem por perfil com a tabela O que eu digo, O que eu não digo e O que precisa de dados. Texto sem data, alíquota ou prazo não conferido na skill ac-reforma-tributaria-rag; nada sai sem o ok da CEO e da contadora.

## Passo a passo (texto do POP da Day)

> **Objetivo:** avisar toda a carteira sobre a Reforma em linguagem de empresário, sem prometer resultado, e separar os clientes do Simples e do MEI que precisam de diagnóstico primeiro, para o escritório atender por impacto, e não por quem pergunta mais.

### Informações do processo

- **Processo:** comunicação da Reforma à carteira e mapa de prioridade dos clientes do Simples e do MEI
- **Departamento:** Fiscal
- **Tipo · Recorrência:** POP · por demanda (uma rodada de mapa por ciclo de decisão; comunicação a cada mudança relevante de norma e na pauta das reuniões mensais)
- **Quando usar:** antes de oferecer o diagnóstico (FIS-10) ou o acompanhamento (FIS-13), quando sair norma nova ou quando a carteira começar a perguntar
- **Responsável:** Coordenação (mapa, envios e registro) · CEO (aprova textos e prioridades)
- **Sistemas:** Notion (Clientes Mensais e Controle de Vendas e Negociações), WhatsApp, e-mail
- **Versão:** 1.0 · nov/2026
- **Fonte:** Guia Reforma Tributária Sem Surto (RSS) V4: cap. 11, 13, 14 e 15, Checklist de Adequação do Escritório à Reforma (8 etapas) e Playbook comercial; Guia de Adequação do Simples Nacional 2027 (GAES): triagem de prioridade; IA Reforma Sem Surto (IARSS): Pacote de 40 Mensagens

### Orientações de uso

O RSS é material de estudo e base técnica; aqui ele vira rotina do escritório. Antes de falar com a carteira, adeque o próprio escritório com o Checklist de 8 etapas do RSS: ele é pré-requisito para vender os serviços da Reforma. O mapa deste POP alimenta a venda (COM-30) e o diagnóstico (FIS-10); dúvidas pontuais que chegarem depois dos envios seguem o FIS-12. As mensagens informam, pedem dados e convidam para conversa: não decidem nada pelo cliente.

> **Confira a norma vigente antes de usar.** Os kits divergem entre si em datas e regras. Exemplos: para a opção pelo regime regular de IBS/CBS, o GAES (corte normativo de 11/08/2026) fala em setembro de 2026 e os anúncios do mesmo guia falam em até 30/10; o e-book RSS diz que a cobrança da CBS começa em 2027, e o GAES cita um decreto de 2026 que permite implantação gradual da CBS e do split payment. Este POP não adota nenhuma dessas datas. Nenhum informativo ou mensagem sai com data, alíquota, prazo, artigo ou limite que não foi conferido na legislação vigente no dia do envio.

### 1 · Preparar o escritório e o discurso

**Responsável:** CEO

1. Passe o escritório pelo Checklist de Adequação do RSS:

- [ ] 1 · Diagnóstico e foco
- [ ] 2 · Fiscal e sistemas
- [ ] 3 · Crédito, pagamento e split
- [ ] 4 · Prazos e controles
- [ ] 5 · Capacidade
- [ ] 6 · Comunicação
- [ ] 7 · Contratual e setorial
- [ ] 8 · Operacional

2. Na etapa 5, reavalie o tempo por cliente: o RSS lembra que a Reforma aumenta tempo, análise e responsabilidade. Se o esforço cresceu, revise os honorários pelo FIN-03.
3. Padronize o discurso da equipe (etapa 6 do Checklist). A primeira linha é exemplo; complete com a equipe:

| O que eu digo | O que eu não digo | O que precisa de dados antes |
| --- | --- | --- |
| "Estou revisando os impactos da Reforma por segmento." | "Você vai pagar menos." · "Garanto economia." · data ou alíquota que não conferi | "Vale a pena sair do Simples?" · "Quanto vou pagar?" |
|  |  |  |

### 2 · Mapear a carteira do Simples e do MEI

**Responsável:** Coordenação

1. Puxe de Clientes Mensais todos os clientes do Simples (ME/EPP) e os MEI.
2. Preencha o mapa:

| Cliente | Regime | Vende para empresas (B2B) ou consumidor final (B2C) | Vende para empresas grandes ou em cadeia B2B | Pode gerar crédito ao comprador | Faturamento ou clientes concentrados | Prioridade |
| --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |

3. Classifique a prioridade (critérios da triagem do GAES e do cap. 11 do RSS):
   - **Alta:** vende para outras empresas e precisa gerar crédito ao comprador, vende para empresas grandes ou tem faturamento ou clientes concentrados.
   - **Média e baixa:** os demais, na ordem do mesmo critério (complemento).
4. Sem dado para classificar, marque "NÃO CALCULADO" e liste o que pedir ao cliente.
5. Deixe o MEI numa lista à parte: o GAES trata o MEI em trilha própria.
6. Registre a prioridade na página de cada cliente em Clientes Mensais (complemento).

### 3 · Comunicar a carteira por perfil

**Responsável:** Coordenação (envio e registro) · CEO (aprova o texto)

1. Planeje a orientação por perfil, como pede a etapa 6 do Checklist ("o que muda e quando muda"), sempre conferido na norma vigente. Perfis: Simples B2B, Simples B2C, MEI, Presumido e Real.
2. Envie o informativo da Reforma com a mensagem do perfil. O Informativo de envio da Reforma é um kit à parte; você também pode montar o seu.
3. Mensagem para cliente atual (Playbook do RSS):

```txt
Oi, [nome]. Estou revisando os impactos da Reforma Tributária por segmento e identifiquei pontos que podem afetar seu negócio. Queria te explicar com calma.
```

4. Para quem acha que pode esperar (Pacote de 40 Mensagens, caso 2, adaptado sem datas):

```txt
[nome], eu não recomendo simplesmente esperar. [O que muda e quando, conferido na norma vigente.] Se deixarmos para depois, o risco é chegar com dado fiscal desorganizado. O melhor agora é fazer uma revisão mínima e separar pendências.
```

5. Para prioridade alta, convide para o diagnóstico (Pacote de 40 Mensagens, caso 18):

```txt
[nome], sua empresa tem pontos da Reforma que merecem diagnóstico. Minha sugestão é uma reunião curta para mapear operação, documentos fiscais, ERP e principais riscos. Não é para tomar decisão no escuro, é para organizar dados e próximos passos. Antes da reunião, vou te mandar uma ficha simples. Com ela conseguimos sair com prioridades claras. Pode ser [dia/horário]?
```

6. Registre quem recebeu, quem respondeu e quem aceitou reunião no Controle de Vendas e Negociações.

### 4 · Manter a Reforma na pauta

**Responsável:** CEO

1. "Traga o tema 'Reforma' pras reuniões mensais." (RSS, cap. 13)
2. "Gere relatórios de impacto pro cliente." Exemplo do e-book: a contadora que acompanha um e-commerce percebe que o split payment vai reduzir o caixa, antecipa a informação e propõe uma reserva mensal.
3. Produza conteúdo a partir das dúvidas reais da carteira: vídeos curtos, e-mails educativos semanais, lives e carrosséis (RSS, cap. 15).
4. A cada norma nova, revise a coluna "O que eu digo" e avise só os perfis afetados (complemento).
5. Encaminhe: prioridade alta para o COM-30 e o FIS-10; cliente que já tem plano para o FIS-13; dúvida pontual para o FIS-12.

## Erros comuns

- Mandar a mesma mensagem para toda a carteira.
- Citar data, alíquota ou regra que você não conferiu.
- Prometer economia ou dizer que o cliente vai pagar menos.
- Responder "sair ou ficar no Simples" sem dados.
- Atender primeiro quem pergunta mais, e não quem tem mais impacto.
- Reaproveitar os casos de alunas do e-book em material do escritório: eles têm nome e valor de contrato.

> **Critério de conclusão:** Checklist do escritório revisto; tabela "O que eu digo / O que eu não digo / O que precisa de dados" aprovada pela CEO; carteira do Simples e do MEI com perfil e prioridade registrados em Clientes Mensais; mensagem enviada por perfil, com respostas e convites registrados no Controle de Vendas e Negociações; clientes de prioridade alta encaminhados ao COM-30.

## Como fazer com IA

**Onde a IA ajuda:** transformar a lista da carteira numa tabela de prioridade e adaptar a mensagem para cada perfil.

```txt
Você é coordenadora fiscal de um escritório contábil. Vou colar a lista da carteira do Simples e do MEI, sem nomes nem CNPJ (use Cliente 1, Cliente 2...), com: regime, segmento, se vende para empresas ou para consumidor final, se vende para empresas grandes, faturamento aproximado e se tem clientes concentrados.
Tarefas:
1. Monte uma tabela com prioridade alta, média ou baixa. Alta: vende para outras empresas e precisa gerar crédito ao comprador, vende para empresas grandes ou tem faturamento ou clientes concentrados. Explique o motivo em uma linha.
2. Marque NÃO CALCULADO quando faltar dado para priorizar e liste o que pedir ao cliente.
3. Escreva uma mensagem curta de WhatsApp para cada perfil (Simples B2B, Simples B2C, MEI), em linguagem de empresário, sem citar datas, alíquotas, prazos ou artigos, sem prometer economia, terminando com convite para uma conversa.
[cole a lista]
```

**Cuidados:** a IA não conhece a norma vigente; não deixe que ela ponha data, alíquota ou regra na mensagem. A prioridade final é da CEO. Não cole nome, CNPJ ou faturamento identificável do cliente. Revise cada texto antes de enviar.

## Referências do método

- Material: Guia Reforma Tributária Sem Surto (RSS), V4: cap. 11 (Simples Nacional e MEI), cap. 13 (novo papel do contador consultivo), cap. 14 (preparação estratégica do escritório) e cap. 15 (Reforma em conteúdo e autoridade); Checklist de Adequação do Escritório à Reforma; Playbook comercial
- Material: Guia de Adequação do Simples Nacional 2027 (GAES): triagem de prioridade da carteira
- Material: IA Reforma Sem Surto (IARSS): Pacote de 40 Mensagens (casos 2 e 18)
- M12 · Esteira de produtos

> **Controle:** A validar · conferir na norma vigente, antes de cada envio, toda data, alíquota e regra que entrar no informativo ou nas mensagens (opção pelo regime regular de IBS/CBS, início da cobrança da CBS, crédito ao comprador do Simples) · RSS V4
