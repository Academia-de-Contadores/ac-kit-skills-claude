---
codigo: FIS-10
titulo: "POP | Diagnóstico de adequação ao Simples 2027 por cliente: dossiê, 4 cenários, reunião, ata e plano D7/D30/D90"
departamento: Fiscal
skill_executora: ac-reforma-tributaria-rag
nivel: E2
onda: 2
fonte_notion: 44f5eecff00883eea2b2819114db3e9c
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "cliente ME/EPP do Simples pergunta \"continuo no Simples?\"; aparece com prioridade alta no mapa da carteira (FIS-11); ou comprou o diagnóstico (COM-30)"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: [simples]
    condicoes: []
  entradas:
    - documento: "dossiê do cliente (regime, anexo, RBT12, folha e fator R, CNAE, filiais, fornecedores, vendas B2B e B2C, margem, prazos, caixa, sistema e emissor)"
      origem: escritorio
      formato: "planilha (CSV) por bloco"
      obrigatorio: true
      muda_resultado: true
    - documento: "documentos enviados pelo cliente (mensagem do FIS-12)"
      origem: cliente
      formato: "PDF, planilha ou XML"
      obrigatorio: true
      muda_resultado: true
    - documento: "Simulador Quatro Regimes do KAC (cópia por cliente)"
      origem: escritorio
      formato: "planilha do KAC"
      obrigatorio: false
      muda_resultado: false
  entrevista:
    - "o cliente é ME ou EPP do Simples, ou MEI?"
    - "quem decide e quem vai à reunião?"
    - "vende para empresas (B2B), consumidor final (B2C) ou os dois?"
    - "tem filiais em outro município ou estado?"
    - "tem contratos longos ou clientes que concentram o faturamento?"
  pare_se:
    - "o cliente quer cancelar a opção pelo regime regular de IBS/CBS depois de 20/12/2026 (fora da janela; próxima mudança só em março/2027, para o 2º semestre)"
    - "o cliente recebeu ressarcimento de CBS ou IBS no ano ou no anterior e quer voltar a recolher dentro do DAS (vedado pelo Decreto 12.955/2026, art. 41, § 5º)"
    - "o cliente é MEI (usar a trilha própria do guia)"
    - "faltar dado para calcular um cenário (marcar NÃO CALCULADO, não chutar)"
    - "o cliente quer saber se sai do Simples só pelo faturamento"
    - "houver janela de opção ou prazo que não foi conferido na norma vigente"
    - "alguém pede garantia de economia"
    - "a revisão técnica de quem assina ainda não foi feita"
  fontes:
    - id: "fiscal:FIS-KB-018"
      sustenta: "RAG da reforma tributária da AC (v2.3): fichas, contrato de busca e simulação da CBS de 2027 usados pela skill ac-reforma-tributaria-rag"
      vigencia: "foto de ago/2026"
      observacao: "CBS e IBS de 2027 podem mudar até 15/12/2026 (prazo do Senado): reverificar. Desde a foto de ago/2026 saíram o Acórdão TCU 2.933/2026, a Res. CGSN 194, o Ato Conjunto 7, a MP 1.399, o Decreto 13.194, a Res. CGIBS 23 e nova versão da NT 2025.002: até a reingestão do corpus, conferir em references/legislacao-vigente.md"
    - id: "fiscal:FIS-KB-003"
      sustenta: "manuais oficiais do PGDAS-D, do PGMEI e dos parcelamentos do Simples, que descrevem as telas que a contadora usa"
    - id: "fiscal:FIS-KB-001"
      sustenta: "LC 123/2006: regras do Simples Nacional e do MEI que este POP aplica"
      vigencia: "compilada, em vigor"
    - id: "fiscal:FIS-KB-002"
      sustenta: "Res. CGSN 140/2018 multivigente, com a Res. CGSN 194/2026: opção pelo regime regular de IBS/CBS encerrada em 30/10/2026 e cancelamento até 20/12/2026"
    - id: "comum:FED-40"
      sustenta: "Decreto 13.194/2026 (altera o Decreto 12.955/2026, art. 41, § 5º): optante do Simples que recebeu ressarcimento de CBS ou IBS no ano ou no anterior não sai do regime regular"
      vigencia: "02/12/2026"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "sem script nesta onda: a matriz A a D é preenchida com os números da simulação da skill ac-reforma-tributaria-rag (cbs-2027-simulation) e do Simulador Quatro Regimes; o que faltar fica NÃO CALCULADO"
  meio:
    tipo: modelo
    caminho: "modelos/FIS-10-diagnostico-simples-2027.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar o dossiê, a matriz, a ata e o plano em Clientes/<cliente>/<AAAA-MM>/FIS-10/"
    - item: cadastro_cliente
      para: "ler regime, anexo, CNAE, filiais e perfil do cliente"
    - item: dado
      para: "dossiê nos 4 blocos com a situação de cada dado"
      modelo: "modelos/FIS-10-dossie.exemplo.csv"
    - item: dado
      para: "documentos que o cliente mandou pela mensagem do FIS-12"
      como_obter: "pasta do cliente ou e-mail; pedir com a lista de documentos do FIS-12"
  entrega: "diagnóstico do cliente pronto para a contadora conferir: Ficha 1 com a data da análise, dossiê nos 4 blocos com situação de cada dado, Ficha 2 de lacunas, matriz dos cenários A a D com premissas e NÃO CALCULADO onde faltar dado, roteiro da reunião de 60 minutos, minuta da ata, minuta do memorando de 6 partes e plano D7/D30/D90 com ações A-01 a A-10; o envio ao cliente só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "na página do cliente: Ficha 1 com a data da análise, dossiê nos 4 blocos, lacunas registradas, matriz dos cenários disponíveis com premissas, ata assinada, memorando enviado, plano com ações, responsáveis e marcos D7/D30/D90, status da ficha atualizado"
  reverificar_em: "2026-12-16"
  casos_de_borda:
    - "empresa com filiais em mais de um município ou estado (IBS por destino)"
    - "cliente sem dados para qualquer cenário"
    - "cliente B2C sem crédito a repassar"
    - "contratos longos com preço fixo"
    - "cliente que ainda precisa de reunião educativa antes de decidir"
    - "MEI que entrou no radar"
  caso_teste: "evaluations/casos/FIS-10.md"
  passa_para: "FIS-11 (mapa da carteira), FIS-12 (dúvidas e minutas), FIS-13 (acompanhamento depois da decisão), COM-30 (venda do diagnóstico)"
  executora: ac-reforma-tributaria-rag
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, reverificar_em, casos_de_borda, caso_teste, executora]
---

# FIS-10 · POP | Diagnóstico de adequação ao Simples 2027 por cliente: dossiê, 4 cenários, reunião, ata e plano D7/D30/D90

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

> **Como a IA ajuda neste POP:** a IA monta o dossiê nos 4 blocos com o cadastro e os documentos, marca as lacunas, preenche a matriz dos cenários A a D com o que a skill ac-reforma-tributaria-rag sustenta (NÃO CALCULADO onde faltar dado) e deixa prontos o roteiro da reunião, a minuta da ata, o memorando e o plano D7/D30/D90. CBS e IBS de 2027 podem mudar até 15/12/2026; nada de promessa de economia, e o envio só com o ok da contadora.

## Passo a passo (texto do POP da Day)

> **Objetivo:** levar cada cliente do Simples a uma decisão registrada sobre o caminho do IBS/CBS em 2027, com dados na mesa: dossiê, comparação dos cenários disponíveis, reunião, ata, memorando e plano D7/D30/D90. O escritório não entrega conclusão pronta nem chute: "Você não recebe uma conclusão pronta. Recebe uma estrutura para levantar, comparar, revisar e registrar." (GAES)

### Informações do processo

- **Processo:** diagnóstico de adequação ao Simples 2027, um CNPJ por vez
- **Departamento:** Fiscal
- **Tipo · Recorrência:** POP · por demanda (um ciclo por cliente; a ficha é revista uma vez por ano ou quando houver mudança relevante)
- **Quando usar:** cliente ME/EPP do Simples pergunta "continuo no Simples?", aparece com prioridade alta no mapa da carteira (FIS-11) ou comprou o diagnóstico (COM-30). O MEI segue a trilha própria do guia
- **Responsável:** CEO (reunião, decisão e assinatura) · Analista (dossiê, lacunas e simulação)
- **Sistemas:** Notion (Clientes Mensais e página do cliente), Simulador Quatro Regimes do KAC (uma cópia por cliente), assistente de IA do FIS-12, sistema fiscal e emissor de notas do cliente
- **Versão:** 1.0 · nov/2026
- **Fonte:** Guia de Adequação do Simples Nacional 2027 (GAES, V2, corte normativo de 11/08/2026); Kit de Adequação de Clientes à Reforma Tributária (KAC: Simulador Quatro Regimes e tutorial v6, Ficha de Diagnóstico, Checklist e Manual de Uso)

### Orientações de uso

Este POP segue os 7 passos do GAES (delimitar, validar enquadramento, aquisições e créditos, carteira e contratos, construir cenários, testar robustez, revisar e orientar) e usa a Ficha de Diagnóstico e o Simulador do KAC. Comece pelos clientes de prioridade alta do FIS-11. A venda está no COM-30, o acompanhamento depois da decisão no FIS-13 e o apoio da IA para dados e minutas no FIS-12. Trabalhe numa cópia da planilha por cliente, fixe a data da análise em todos os documentos e faça a revisão técnica antes de assinar: a ficha do KAC lembra que "este diagnóstico reflete o cenário conhecido no momento da análise".

> **Confira a norma vigente antes de usar.** Os kits divergem entre si em datas e regras. Exemplos: para a opção pelo regime regular de IBS/CBS, o GAES (corte normativo de 11/08/2026) fala em setembro de 2026 e os anúncios do mesmo guia falam em até 30/10; o e-book RSS diz que a cobrança da CBS começa em 2027, e o GAES cita um decreto de 2026 que permite implantação gradual da CBS e do split payment. Este POP não adota nenhuma dessas datas. Antes de cada diagnóstico, confira na legislação e nas normas vigentes quais janelas de opção e de cancelamento estão abertas para o cliente na data da análise, e não cite alíquota, prazo, artigo ou limite que você não conferiu. O simulador do KAC é pedagógico: "não é calculadora oficial" e "não escolhe automaticamente o melhor regime"; a versão derivada do simulador está marcada no material como aguardando validação.

### 1 · Delimitar o caso e montar o dossiê

**Responsável:** Analista

1. Abra a página do cliente (uma ficha por CNPJ) e preencha a Ficha 1 · Escopo temporal: data da análise e período que a decisão cobre.
2. Valide o enquadramento: ME/EPP ou MEI. Para MEI, use a Ficha MEI e a trilha própria do guia, e confira na norma vigente o que vale para o SIMEI.
3. Monte o dossiê em 4 blocos:

| Bloco | O que levantar | Situação (conferido, informado ou falta) |
| --- | --- | --- |
| Cadastral e tributário | regime, anexo, RBT12, folha e fator R, CNAE e enquadramento, filiais |  |
| Compras e créditos | principais fornecedores e compras que geram crédito |  |
| Vendas e carteira | vende para empresas (B2B) ou consumidor final (B2C), clientes concentrados, contratos longos |  |
| Operação e finanças | margem, prazos de recebimento e pagamento, caixa, sistema e emissor |  |

4. Use os blocos da Ficha de Diagnóstico do KAC como checklist: modelo de negócio, destino da operação, CNAE e enquadramento, perfil do cliente final, cadeia de crédito, caixa e split payment, preço, margem e contratos, sistemas e ERP.
5. Empresa com filiais em mais de um município ou estado pede análise específica do IBS por destino (KAC).
6. Peça os documentos ao cliente com a mensagem do FIS-12.

### 2 · Registrar lacunas e o que não dá para calcular

**Responsável:** Analista

1. Preencha a Ficha 2 · Registro de lacunas:

| O que falta | Cenário que fica sem cálculo | Quem envia | Até quando |
| --- | --- | --- | --- |
|  |  |  |  |

2. Sem dado suficiente, marque o cliente como "NÃO CALCULADO". Não chute.
3. Mapeie compras, créditos e perfil dos compradores: quem vende para empresa precisa saber quanto crédito gera para o comprador e qual o custo líquido para ele.
4. Marque o status da simulação, como no simulador: NAO_SIMULAR, SIMULACAO_PARCIAL ou PRONTO_PARA_REVISAO.

### 3 · Construir os cenários e testar a robustez

**Responsável:** Analista (simulação) · CEO (revisão)

| Cenário | O que é |
| --- | --- |
| A | Simples com IBS/CBS no regime simplificado (dentro do DAS) |
| B | Simples com IBS/CBS no regime regular (fora do DAS) |
| C | Lucro Presumido |
| D | Lucro Real |

1. Comece pelo tutorial e trabalhe numa cópia do Simulador Quatro Regimes. No Modo Essencial, preencha as células amarelas: receita, RBT12, folha, compras creditáveis, mix B2B, DAS efetivo e crédito limitado do comprador.
2. Compare "apenas os cenários disponíveis para aquela empresa". O comparador não faz ranking: leia tributos líquidos, crédito e custo do comprador, resultado do fornecedor e capital de giro.
3. Teste a sensibilidade: mix B2B, compras creditáveis e alíquota efetiva do DAS são as entradas que mais mexem no resultado.
4. Registre o efeito do split payment no caixa (Ficha Caixa do GAES).
5. Cruze a ficha com o checklist do KAC para definir o foco da conversa:

| Se o diagnóstico mostra | Foco |
| --- | --- |
| Risco concentrado em split payment | caixa |
| Cliente B2C sem crédito | preço e repasse |
| Operação interestadual | destino e IBS |
| Contratos longos | jurídico-tributário |

6. Revise fontes e premissas antes de levar ao cliente. As 5 simulações do guia são hipotéticas e não servem como parecer.

### 4 · Reunião de decisão com o cliente

**Responsável:** CEO

1. Marque 60 minutos com quem decide e siga a pauta do GAES, com as 10 perguntas do guia.
2. Mostre o que foi levantado, o que ficou "NÃO CALCULADO" e os cenários disponíveis lado a lado, com as premissas.
3. Conduza a conversa por crédito do comprador, preço, resultado e caixa. Frase-chave do KAC: "O risco não é pagar mais imposto. O risco é precificar errado ou ficar sem caixa."
4. Se o cliente precisa entender a Reforma antes de decidir, faça antes uma reunião educativa de 30 a 60 minutos (o Kit Anti-Surto, vendido à parte, traz slides, roteiro e perguntas frequentes).
5. Se faltam dados, a reunião termina com a lista de documentos e uma nova data, não com decisão.

### 5 · Registrar a decisão e abrir o plano D7/D30/D90

**Responsável:** CEO (ata e memorando) · Analista (plano)

1. Registre a decisão na Ficha 3 · Ata de decisão: cenário escolhido, premissas, o que ficou de fora, quem decidiu e a data.
2. Envie ao cliente o memorando no modelo de 6 partes do GAES.
3. Abra a Ficha 4 · Plano de ação auditável (ações A-01 a A-10):

| Ação | O que fazer | Responsável | Marco (D7, D30 ou D90) | Evidência | Status |
| --- | --- | --- | --- | --- | --- |
| A-01 |  |  |  |  |  |

4. Feche o checklist do KAC: riscos, fonte de cada risco (destino, crédito, caixa, preço ou sistema), oportunidades, ajustes e horizonte (imediato, médio prazo ou estrutural).
5. Atualize o status da ficha: Diagnóstico entregue, Em acompanhamento ou Convertido em serviço pago.
6. Ofereça a continuidade: acompanhamento (FIS-13) e, se couber, os serviços que o KAC sugere: planejamento tributário completo, revisão de precificação e diagnóstico avançado CBS/IBS.

## Erros comuns

- Usar data do guia, do anúncio ou da IA sem conferir a norma vigente.
- Responder pelo faturamento: "não dá para responder com segurança só pelo faturamento" (IARSS).
- Preencher número no chute em vez de marcar "NÃO CALCULADO".
- Tratar a planilha como calculadora oficial ou como quem escolhe o regime.
- Prometer economia: o diagnóstico mostra cenários, não garante resultado.
- Entregar o documento sem data da análise ou sem a revisão de quem assina.

> **Critério de conclusão:** na página do cliente estão a Ficha 1 com a data da análise, o dossiê nos 4 blocos, as lacunas registradas, a matriz dos cenários disponíveis com premissas, a ata assinada, o memorando enviado, o plano com ações, responsáveis e marcos D7/D30/D90 e o status da ficha atualizado.

## Como fazer com IA

**Onde a IA ajuda:** organizar o dossiê, listar as lacunas e montar a primeira versão da matriz e da ata a partir dos dados que você já conferiu no simulador.

```txt
Você é analista fiscal de um escritório contábil e me ajuda a organizar o diagnóstico de adequação ao Simples 2027 de um cliente. Você não decide o regime e não inventa número, alíquota, prazo ou artigo de lei.
Data da análise: [data]
Dados do cliente (sem nome nem CNPJ): segmento [ ], regime e anexo [ ], RBT12 [ ], folha e fator R [ ], margem [ ], compras que geram crédito [ ], vendas para empresas e para consumidor final em % [ ], contratos longos [sim/não], filiais em outro município ou estado [sim/não], sistema e emissor [ ].
Resultados que conferi no simulador, por cenário: [cole]
Tarefas:
1. Monte o dossiê em 4 blocos (cadastral e tributário; compras e créditos; vendas e carteira; operação e finanças) e marque cada campo como conferido, informado pelo cliente ou falta.
2. Liste as lacunas e diga que cenário cada uma impede de calcular. Se faltar dado essencial, escreva NÃO CALCULADO.
3. Monte uma tabela com os cenários A (Simples com IBS/CBS no simplificado), B (Simples com IBS/CBS no regular), C (Lucro Presumido) e D (Lucro Real), só com os números que eu dei, e uma linha de premissas.
4. Sugira 5 perguntas para a reunião de 60 minutos e um rascunho de ata com campos em branco para a decisão.
Marque tudo como MINUTA PARA REVISÃO da contadora responsável.
```

**Cuidados:** a IA não escolhe o regime nem confere a norma: datas, regras e números vêm da legislação vigente e do simulador revisado. Não cole CNPJ, nome, senhas, certificados ou acesso ao e-CAC. A contadora confere tudo, decide com o cliente e assina.

## Referências do método

- Material: Guia de Adequação do Simples Nacional 2027 (GAES), V2, corte normativo de 11/08/2026
- Material: Kit de Adequação de Clientes à Reforma Tributária (KAC): Simulador Quatro Regimes, tutorial v6, Ficha de Diagnóstico, Checklist e Manual de Uso
- Material: IA Reforma Sem Surto (IARSS): manual de uso da IA para adequação do Simples 2027 (rascunho)
- M12 · Esteira de produtos

> **Controle:** A validar · conferir na norma vigente os prazos de opção e de cancelamento do regime regular de IBS/CBS, o início da cobrança da CBS e as regras do SIMEI; confirmar a versão validada do Simulador Quatro Regimes · GAES V2 e KAC
