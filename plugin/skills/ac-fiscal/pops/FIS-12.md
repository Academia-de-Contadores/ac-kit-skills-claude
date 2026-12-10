---
codigo: FIS-12
titulo: "POP | Atendimento consultivo da Reforma com IA: triagem e minuta revisada"
departamento: Fiscal
skill_executora: ac-reforma-tributaria-rag
nivel: E1
onda: 2
fonte_notion: 7af5eecff0088377b9fd01ce0d10957f
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "o cliente pergunta sobre a Reforma (o que muda, split payment, ERP e notas, crédito, classificação, Simples, setor com redução, contratos) ou precisa receber um pedido de documentos"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "dúvida do cliente como chegou (canal, data e texto)"
      origem: cliente
      formato: "mensagem (texto)"
      obrigatorio: true
      muda_resultado: true
    - documento: "dados mínimos do caso"
      origem: escritorio
      formato: "cadastro do cliente (JSON)"
      obrigatorio: true
      muda_resultado: true
    - documento: "casos do Pacote de 40 Mensagens (IARSS)"
      origem: escritorio
      formato: PDF
      obrigatorio: false
      muda_resultado: false
  entrevista:
    - "o cliente é do Simples, Presumido, Real ou MEI?"
    - "a dúvida é informativa, pede dado ou pede decisão?"
    - "já existe diagnóstico do FIS-10 para este cliente?"
    - "o que o cliente precisa fazer e até quando?"
  pare_se:
    - "o cliente quer cancelar a opção pelo regime regular de IBS/CBS depois de 20/12/2026 (fora da janela; próxima mudança só em março/2027, para o 2º semestre)"
    - "o cliente recebeu ressarcimento de CBS ou IBS no ano ou no anterior e quer voltar a recolher dentro do DAS (vedado pelo Decreto 12.955/2026, art. 41, § 5º)"
    - "a dúvida pede decisão de regime, cálculo de impacto, classificação fiscal final ou revisão de contrato (escalar para FIS-10 ou COM-30)"
    - "a resposta depende de data, alíquota ou prazo não conferido"
    - "alguém quer colar senha, certificado, token ou acesso ao e-CAC na IA (nunca)"
    - "a minuta ainda não passou pelas 5 caixas"
  fontes:
    - id: "fiscal:FIS-KB-018"
      sustenta: "RAG da reforma tributária da AC (v2.3): fichas, contrato de busca e simulação da CBS de 2027 usados pela skill ac-reforma-tributaria-rag"
      vigencia: "foto de ago/2026"
      observacao: "CBS e IBS de 2027 podem mudar até 15/12/2026 (prazo do Senado): reverificar. Desde a foto de ago/2026 saíram o Acórdão TCU 2.933/2026, a Res. CGSN 194, o Ato Conjunto 7, a MP 1.399, o Decreto 13.194, a Res. CGIBS 23 e nova versão da NT 2025.002: até a reingestão do corpus, conferir em references/legislacao-vigente.md"
    - id: "fiscal:FIS-KB-038"
      sustenta: "Soluções de Consulta Cosit e Pareceres Normativos para dúvida de retenção ou de enquadramento"
    - id: "fiscal:FIS-KB-002"
      sustenta: "Res. CGSN 140/2018 multivigente, com a Res. CGSN 194/2026: opção pelo regime regular de IBS/CBS encerrada em 30/10/2026 e cancelamento até 20/12/2026"
    - id: "comum:FED-40"
      sustenta: "Decreto 13.194/2026 (altera o Decreto 12.955/2026, art. 41, § 5º): optante do Simples que recebeu ressarcimento de CBS ou IBS no ano ou no anterior não sai do regime regular"
      vigencia: "02/12/2026"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: modelo
    caminho: "modelos/FIS-12-minuta-reforma.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar a minuta e o registro da dúvida em Clientes/<cliente>/<AAAA-MM>/FIS-12/"
    - item: cadastro_cliente
      para: "ler regime, tipo de venda e setor do cliente para a triagem"
    - item: dado
      para: "dúvida do cliente como chegou, com canal, data, texto e dados mínimos"
      modelo: "modelos/FIS-12-duvida.exemplo.md"
    - item: email
      para: "ler a dúvida que chegou por e-mail e deixar o rascunho da resposta"
      obrigatorio: false
  entrega: "minuta pronta para a contadora conferir, em WhatsApp curto ou e-mail formal, com as 5 caixas preenchidas (dados usados, dados faltantes, fonte ou lacuna, leitura preliminar, próximo passo), lista de documentos a pedir ao cliente e a linha de registro da dúvida na página do cliente; o envio só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "cada dúvida registrada na página do cliente com caso, dados faltantes, fonte ou lacuna conferida, mensagem enviada, pendência e responsável"
    - "nenhuma minuta enviada sem revisão pelas 5 caixas"
  reverificar_em: "2026-12-16"
  casos_de_borda:
    - "cliente insiste em resposta imediata sobre sair do Simples"
    - "dúvida de classificação NCM, NBS ou cClassTrib (a classificação final fica com a contadora)"
    - "cliente de setor com redução"
    - "marketplace ou intermediador"
    - "dúvida repetida que vira comunicado pelo FIS-11"
  caso_teste: "evaluations/casos/FIS-12.md"
  passa_para: "FIS-10 e COM-30 (quando a dúvida pede decisão de regime, cálculo, classificação ou contrato); FIS-11 (dúvida que se repete vira comunicado)"
  executora: ac-reforma-tributaria-rag
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, reverificar_em, casos_de_borda, caso_teste, executora]
---

# FIS-12 · POP | Atendimento consultivo da Reforma com IA: triagem e minuta revisada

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

> **Como a IA ajuda neste POP:** a IA faz a triagem da dúvida (escala para FIS-10 ou COM-30 quando pede decisão de regime, cálculo ou contrato), busca a resposta na skill ac-reforma-tributaria-rag e escreve a minuta com as 5 caixas (dados usados, dados faltantes, fonte ou lacuna, leitura preliminar, próximo passo). Nunca recebe senha, certificado ou token; o envio só com o ok da contadora.

## Passo a passo (texto do POP da Day)

> **Objetivo:** responder as dúvidas dos clientes sobre a Reforma com rapidez e segurança. A IA organiza a dúvida, aponta os dados que faltam e redige uma minuta; a contadora revisa, decide e envia. A IA é ferramenta interna do escritório: o cliente recebe a resposta da contadora, não da IA.

### Informações do processo

- **Processo:** triagem da dúvida e minuta revisada (WhatsApp ou e-mail)
- **Departamento:** Fiscal
- **Tipo · Recorrência:** POP · por demanda (toda dúvida de cliente sobre a Reforma)
- **Quando usar:** o cliente pergunta sobre a Reforma (o que muda, split payment, ERP e notas, crédito, classificação, Simples, setor com redução, contratos) ou precisa receber um pedido de documentos
- **Responsável:** Analista (triagem, dados e minuta) · contadora responsável ou CEO (revisão e envio)
- **Sistemas:** assistente de IA do kit IA Reforma Sem Surto (no material, um GPT personalizado no ChatGPT), Notion (página do cliente em Clientes Mensais, para o registro), WhatsApp e e-mail
- **Versão:** 1.0 · nov/2026
- **Fonte:** IA Reforma Sem Surto (IARSS): Manual de Uso, Pacote de 30 Exemplos, Pacote de 40 Mensagens (20 casos) e Guia de Implementação (regra das 5 caixas); manual de uso da IA para adequação do Simples 2027 (rascunho)

### Orientações de uso

Posicionamento do próprio kit: "a IA não substitui a contadora. Ela funciona como apoio consultivo e operacional para organizar dúvidas, levantar dados faltantes, estruturar minutas revisáveis e acelerar a primeira resposta com mais segurança." Use os 20 casos do Pacote de 40 Mensagens como ponto de partida. Dúvida que pede decisão de regime ou cálculo vira diagnóstico (FIS-10) e proposta (COM-30). O manual de adequação do Simples 2027 traz 14 prompts que seguem as etapas do FIS-10, mas está marcado como rascunho, com prompts ainda não testados: use com revisão redobrada.

> **Confira a norma vigente antes de usar.** A IA responde a partir de uma base com data de corte, e os próprios kits divergem entre si em datas e regras: o prazo da opção pelo regime regular de IBS/CBS muda entre o GAES e os anúncios dele, e o início da cobrança da CBS muda entre o e-book RSS e o GAES. Este POP não adota nenhuma dessas datas. Nenhuma data, alíquota, prazo, artigo ou limite sugerido pela IA vai para o cliente sem conferência na fonte oficial vigente. O kit proíbe dizer que a IA "garante economia", "escolhe o melhor regime automaticamente", "entrega parecer definitivo" ou "faz classificação fiscal final".

### 1 · Receber e triar a dúvida

**Responsável:** Analista

1. Registre a dúvida como chegou: cliente, data, canal e texto.
2. Ache o caso parecido entre os 20 do Pacote de 40 Mensagens:

| Casos 1 a 10 | Casos 11 a 20 |
| --- | --- |
| 1 · Reforma 2026: o que muda agora | 11 · Classificação NCM/NBS/cClassTrib |
| 2 · Cliente acha que pode esperar | 12 · Setor com redução |
| 3 · "Vai aumentar tudo" | 13 · SaaS e serviços digitais |
| 4 · Split payment e caixa | 14 · Exportação |
| 5 · ERP, DFe e XML | 15 · Marketplace, intermediador e meio de pagamento |
| 6 · Revisão de cadastro fiscal | 16 · Contratos de longo prazo e preço |
| 7 · Simples sem dados para decidir regime | 17 · Pedido de documentos |
| 8 · Simples B2B e crédito do comprador | 18 · Convite para reunião de diagnóstico |
| 9 · Simples B2C e acompanhamento | 19 · Resultado de simulação consultiva |
| 10 · Crédito IBS/CBS em compras | 20 · Fonte, lacuna ou pendência antes de concluir |

3. Classifique: resposta informativa, precisa de dados ou precisa escalar (decisão de regime, cálculo, classificação ou contrato).
4. Cada caso traz situação de uso, pergunta típica, dados mínimos, prompt, WhatsApp, e-mail, checklist e "quando escalar". Siga o "quando escalar" do caso.

### 2 · Coletar os dados mínimos

**Responsável:** Analista

1. Peça só os dados mínimos do caso. Exemplo do caso 7 (Simples sem dados para decidir regime):

```txt
[nome], sobre sair ou não do Simples: não dá para responder com segurança só pelo faturamento. Preciso de RBT12, anexo, folha/fator R, margem, compras e perfil dos clientes.
```

2. Nunca peça nem cole na IA: senhas, certificados digitais, tokens, códigos de autenticação e acesso ao e-CAC (lista do próprio kit).
3. Anonimize: uma conversa por cliente, com código (CASO-01, CASO-02), sem nome nem CNPJ.

### 3 · Rodar o prompt e revisar pelas 5 caixas

**Responsável:** Analista (roda o prompt) · contadora responsável (revisa)

1. Rode o prompt do caso (Pacote de 40 Mensagens ou Pacote de 30 Exemplos) com os dados coletados.
2. Revise a resposta pelas 5 caixas do Guia de Implementação:

| Caixa | Pergunta de revisão (complemento) |
| --- | --- |
| Dados usados | A IA usou só o que eu informei? |
| Dados faltantes | O que ainda falta para concluir? |
| Fonte/lacuna | Qual é a fonte? Conferi na norma vigente? O que ficou sem fonte? |
| Leitura preliminar | O que dá para dizer agora, sem concluir? |
| Próximo passo | O que o cliente faz, e até quando? |

3. Se a resposta depende de dado que falta ou de fonte não conferida, a minuta diz isso ao cliente (caso 20) em vez de concluir.
4. Escale para o FIS-10 ou o COM-30 quando a dúvida pedir decisão de regime, cálculo de impacto, classificação fiscal ou revisão de contrato.

### 4 · Adaptar, enviar e registrar

**Responsável:** contadora responsável (envio) · Analista (registro)

1. Adapte a minuta ao tom do escritório: WhatsApp curto ou e-mail formal (o pacote traz os dois).
2. Para caso ainda em levantamento (manual de adequação do Simples 2027):

```txt
Olá! Estamos organizando a análise da sua empresa para o Simples 2027. Antes de indicar qualquer caminho, precisamos conferir os dados da carteira e os contratos que você informou.
```

3. Envie com a lista de documentos e o próximo passo.
4. Registre o atendimento na página do cliente:

| Data | Caso | Prompt usado | Dados faltantes | Fonte/lacuna | Mensagem enviada | Pendência | Responsável |
| --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |

5. Dúvida que se repete vira conteúdo ou comunicado da carteira pelo FIS-11 (complemento).

## Erros comuns

- Copiar a resposta da IA direto para o cliente.
- Mandar data, alíquota ou prazo sem conferir na norma vigente.
- Colar CNPJ, senha, certificado ou documento do cliente sem necessidade.
- Responder decisão de regime pelo WhatsApp, sem diagnóstico.
- Não registrar: a mesma dúvida recebe respostas diferentes.
- Oferecer a IA ao cliente: ela é ferramenta interna.

> **Critério de conclusão:** cada dúvida tem registro na página do cliente com caso, dados faltantes, fonte/lacuna conferida, mensagem enviada, pendência e responsável, e nenhuma minuta saiu sem revisão pelas 5 caixas.

## Como fazer com IA

**Onde a IA ajuda:** em todo o processo, como organizadora e redatora. Quando a dúvida não se encaixa em nenhum dos 20 casos, use este prompt no assistente do kit ou na IA que o escritório usa.

```txt
Você é assistente técnica de um escritório contábil e me ajuda a responder um cliente sobre a Reforma Tributária do Consumo. Você não decide, não dá parecer definitivo, não faz classificação fiscal final e não garante economia.
Caso: CASO-[nº]. Perfil: [regime, segmento, vende para empresas ou consumidor final, sistema e emissor].
Dúvida do cliente, como ele escreveu: [cole]
Dados que eu tenho: [liste]
Responda em 5 caixas:
1. Dados usados.
2. Dados faltantes: o que pedir ao cliente.
3. Fonte e lacuna: qual norma ou documento oficial eu preciso conferir. Se você não tiver certeza, escreva LACUNA.
4. Leitura preliminar, em até 5 linhas, sem datas, alíquotas ou prazos que eu não informei.
5. Próximo passo para o cliente.
Depois, escreva uma minuta de WhatsApp de até 6 linhas e uma de e-mail formal, em linguagem de empresário, marcadas como MINUTA PARA REVISÃO.
```

**Cuidados:** a IA não decide, não confere a norma e pode errar. Segundo o material, o uso depende de conta com acesso a GPTs personalizados, de preferência em plano pago, e os documentos do kit apontam dois endereços diferentes para o assistente: confira na área de membros qual é o vigente. Não cole dados sensíveis do cliente. A contadora revisa e responde pelo que envia.

## Referências do método

- Material: IA Reforma Sem Surto (IARSS): Manual de Uso da IA, Pacote de 30 Exemplos Validados, Pacote de 40 Mensagens para Cliente e Guia de Implementação
- Material: manual de uso da IA para adequação do Simples 2027 (rascunho)
- M12 · Esteira de produtos

> **Controle:** A validar · conferir na norma vigente toda data, alíquota, prazo e regra que entrar numa minuta; o manual de adequação do Simples 2027 ainda é rascunho, com prompts não testados · IARSS
