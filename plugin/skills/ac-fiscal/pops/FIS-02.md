---
codigo: FIS-02
titulo: "POP | MEI Lucrativo: do sim ao início (onboarding do cliente MEI)"
departamento: Fiscal
skill_executora: ac-entrada-clientes
nivel: E2
onda: 2
fonte_notion: 1735eecff00882c1a1490117e50a84da
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "logo depois do sim na conversa de venda (FIS-01)"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: [mei]
    condicoes: []
  entradas:
    - documento: "proposta aceita e primeira mensalidade"
      origem: escritorio
      formato: "registro do CRM e comprovante (PDF ou print)"
      obrigatorio: true
      muda_resultado: false
    - documento: "dados do diagnóstico (atividade, faturamento no ano, forma de recebimento, tipo de emissão, empregados, pendências)"
      origem: cliente
      formato: "planilha (CSV) ou entrevista"
      obrigatorio: true
      muda_resultado: true
    - documento: "modelo de contrato do escritório"
      origem: escritorio
      formato: "DOCX ou PDF"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "o sim veio com qual pacote e qual dia de vencimento?"
    - "o primeiro pagamento já caiu?"
    - "o cliente emite nota de serviço ou de mercadoria?"
    - "tem empregado ou pretende ter?"
    - "o escritório é optante pelo Simples?"
  pare_se:
    - "o primeiro pagamento não foi confirmado"
    - "a atividade não está na lista de ocupações permitidas"
    - "o faturamento já passou do limite (outro serviço)"
    - "o cliente não tem gov.br nível prata ou ouro"
    - "faltar contrato assinado"
    - "a regra ética de não cobrar inscrição ou primeira declaração precisa ser conferida"
  fontes:
    - id: "fiscal:FIS-KB-005"
      sustenta: "LC 238/2026: limites de receita do MEI de 2027 (R$ 110.000,00) e 2028 (R$ 140.000,00) e remissão de dívidas do MEI"
      vigencia: "publicada em 21/10/2026"
    - id: "comum:RFB-24"
      sustenta: "LC 238/2026: novo teto do MEI e remissão de dívidas; em 2026 o limite continua R$ 81.000,00"
      vigencia: "publicada em 21/10/2026"
      observacao: "art. 3º condiciona a ampliação do teto à previsão orçamentária: reconferir antes de usar o teto de 2027"
    - id: "fiscal:FIS-KB-015"
      sustenta: "CNAE oficial do IBGE (seções, classes e subclasses) para conferir o código e a descrição"
    - id: "fiscal:FIS-KB-023"
      sustenta: "Resolução CGSN 140/2018, Anexos VI e VII: CNAE impeditivos e ambíguos no Simples"
    - id: "fiscal:FIS-KB-026"
      sustenta: "Anexo XI da Resolução CGSN 140/2018: ocupações permitidas ao MEI com o CNAE de cada uma"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/limite_mei.py"
    dados:
      - "dados/mei-limite-2026.json"
    descricao: "percentual do limite do MEI usado no ano (limite_mei.py com a tabela datada); o alerta de 80% é regra do escritório"
  meio:
    tipo: modelo
    caminho: "modelos/FIS-02-onboarding-mei.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar a minuta do contrato, o diagnóstico e as mensagens em Clientes/<cliente>/<AAAA-MM>/FIS-02/"
    - item: cadastro_cliente
      para: "criar ou completar o cadastro do MEI (CNPJ, CNAE, município e perfil) com o diagnóstico"
    - item: dado
      para: "diagnóstico do MEI: atividade, início, faturamento no ano, recebimento, emissão, empregados e pendências"
      modelo: "modelos/FIS-02-diagnostico-mei.exemplo.csv"
    - item: dado
      para: "proposta aceita e comprovante da primeira mensalidade"
      como_obter: "registro da venda no CRM (FIS-01) e o comprovante que o cliente mandou"
  entrega: "pacote de onboarding pronto para conferir: minuta do contrato com incluído, extras, tarefas do cliente, valor, vencimento e aviso de 30 dias; registro do cliente no Notion preenchido; diagnóstico inicial com % do limite e pendências; mensagem de boas-vindas com a rotina dos dias 5, 15 e 25; manual de nota e do DAS personalizados; o envio só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "contrato assinado com incluído, extras e tarefas do cliente"
    - "primeira mensalidade confirmada"
    - "cliente com status \"Cliente\" no CRM e registro com pacote, vencimento, % do limite e pendências"
    - "tarefas recorrentes criadas"
    - "diagnóstico registrado em até 1 semana"
    - "boas-vindas enviada"
    - "manuais personalizados enviados"
  reverificar_em: null
  casos_de_borda:
    - "cliente com débitos antigos (regularização é extra)"
    - "cliente que recebe no CPF"
    - "MEI que mistura conta pessoal e do negócio"
    - "cliente com empregado já no primeiro mês (pacote Crescimento)"
    - "cliente sem acesso ao gov.br"
  caso_teste: "evaluations/casos/FIS-02.md"
  passa_para: "FIS-03 (rotina mensal do acompanhamento)"
  executora: ac-entrada-clientes
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, casos_de_borda, caso_teste]
---

# FIS-02 · POP | MEI Lucrativo: do sim ao início (onboarding do cliente MEI)

> **Como a IA ajuda neste POP:** a IA preenche o modelo de onboarding com o cadastro e o diagnóstico, calcula o percentual do limite com o limite_mei.py, confere a atividade no Anexo XI e nos Anexos VI e VII, e deixa prontos a minuta do contrato, a mensagem de boas-vindas e os manuais personalizados. Para se faltar o pagamento, o contrato ou o gov.br do cliente; o envio só com o ok da contadora.

## Passo a passo (texto do POP da Day)

> **Objetivo:** transformar o sim em cliente ativo na primeira semana: contrato claro, primeira mensalidade confirmada, cadastro no Notion, diagnóstico feito e cliente sabendo a rotina dos dias 5, 15 e 25.

### Informações do processo

- **Processo:** onboarding do cliente do acompanhamento mensal de MEI
- **Departamento:** Fiscal
- **Tipo · Recorrência:** POP · por demanda (a cada cliente novo)
- **Quando usar:** logo depois do sim na conversa de venda (FIS-01)
- **Responsável:** analista (cadastro, coleta, diagnóstico); CEO (contrato e revisão do diagnóstico)
- **Sistemas:** Notion (CRM de leads MEI e Clientes Mensais, ou a base "Clientes MEI" que o kit sugere), WhatsApp, PGMEI ou app MEI oficial, Emissor Nacional de NFS-e ou app Nota Fiscal Fácil
- **Versão:** 1.0 · nov/2026
- **Fonte:** Kit Código MEI Lucrativo, PDFs revisados de 07/11/2026: Roteiro comercial completo (do sim ao início); Manual de nota fiscal do MEI; Passo a passo da guia DAS

### Orientações de uso

O kit não traz modelo de contrato nem de proposta: use o seu, com os pontos do passo 1. O cliente precisa sair da primeira semana sabendo o que você faz, o que é extra e o que é tarefa dele. A rotina mensal segue no FIS-03. Os entregáveis e os extras abaixo são os do kit; o preço dos pacotes está no FIS-01.

> **Confira a norma vigente antes de usar.** O diagnóstico confere limite de faturamento, empregados, pendências e nota fiscal com base nas regras da LC 238/2026 descritas no kit, que não foram conferidas aqui. A regra ética citada no kit (escritório optante pelo Simples não cobra a inscrição nem a primeira declaração do MEI) também deve ser conferida antes de montar o contrato.

### 1 · Fechar o contrato

**Responsável:** CEO

**O contrato do acompanhamento precisa ter:**

- [ ] O que está incluído (entregáveis do pacote)
- [ ] O que é extra
- [ ] O que é tarefa do cliente (ex.: mandar o faturamento até o dia combinado, pagar o DAS, não cancelar nem substituir nota sem falar com a contadora)
- [ ] Valor, vencimento (dia 5 ou 15), periodicidade e reajuste
- [ ] Aviso de cancelamento de 30 dias
- [ ] Horário de atendimento pelo WhatsApp

| Incluído no acompanhamento (kit) | Extra, cobrado à parte (kit) |
| --- | --- |
| Diagnóstico inicial (semana 1) | Migração de MEI para ME |
| Lembrete do DAS todo dia 15, com tutorial | Regularização de débitos e pedido de remissão |
| Controle do faturamento e do limite (coleta no dia 5) | Folha de empregado (pode ir para o pacote Crescimento) |
| Resumo mensal de 4 linhas no dia 25 |  |
| Orientação de nota fiscal, com manual personalizado |  |
| DASN-Simei anual |  |
| Aviso de mudança de regra |  |
| Dúvidas pelo WhatsApp em horário combinado |  |

### 2 · Confirmar o pagamento e cadastrar

**Responsável:** analista

1. Confirme a primeira mensalidade.
2. Mova o lead para "Cliente" no CRM.
3. Crie o registro do cliente com: pacote, mensalidade, dia de vencimento, % do limite usado e pendências.
4. Crie as tarefas recorrentes dos dias 5, 15 e 25, a tarefa anual da DASN-Simei (abril e maio) e o gatilho de revisão MEI × ME (outubro). A rotina está no FIS-03.

### 3 · Coletar os dados e fazer o diagnóstico

**Responsável:** analista; revisão da CEO

Prazo do kit: em até 1 semana depois do primeiro pagamento.

- [ ] Atividade conferida na lista de ocupações permitidas do MEI
- [ ] Faturamento acumulado no ano e % do limite usado (atenção acima de 80%)
- [ ] Receita da atividade recebida no CPF (pode entrar na conta do limite)
- [ ] Vende para empresa, para pessoa física ou para os dois (muda a orientação de nota)
- [ ] Tem ou pretende ter empregado
- [ ] DAS e declaração anual em dia; pendências e débitos
- [ ] Acesso ao gov.br nível prata ou ouro no CPF do titular
- [ ] Tipo de emissão: serviço (NFS-e no Emissor Nacional, pelo site ou pelo app NFS-e Mobile) ou mercadoria (NF-e ou NFC-e no app Nota Fiscal Fácil, que exige Inscrição Estadual e varia por estado)
- [ ] Contas: onde recebe e se mistura conta pessoal com a do negócio (transferência entre contas próprias não é receita)

Registre no Notion a dor principal e os 2 pontos que serão resolvidos primeiro (os mesmos da proposta).

### 4 · Enviar as boas-vindas com a rotina

**Responsável:** analista

**Mensagem modelo (complemento, a partir da rotina do kit):**

> Oi, [nome]! Seja bem-vindo(a) ao acompanhamento do [escritório]. Vamos combinar assim: todo dia 5 eu te peço o faturamento do mês; no dia 15 eu te lembro do DAS, com o passo a passo; no dia 25 eu te mando um resumo de 4 linhas (quanto faturou, quanto acumulou, quanto falta para o limite e o alerta do mês). Atendo pelo WhatsApp de [dias] das [hora] às [hora]. Nesta semana faço o seu diagnóstico e te conto o que encontrei.

### 5 · Personalizar os materiais e pedir indicação

**Responsável:** analista

1. Personalize o Manual de nota fiscal e o Passo a passo do DAS do kit: troque "[SUA LOGO]" e "[Nome] · CRC" pelos dados do escritório, use prints reais sem dados de cliente e valores atualizados.
2. Envie o manual que combina com o tipo de emissão do cliente (serviço ou mercadoria).
3. Depois do primeiro valor entregue (o diagnóstico ou o primeiro resumo), peça indicação: "Se conhecer outro MEI que precise disso, me passa o contato. Eu só falo com quem você autorizar."

## Erros comuns

- Começar sem contrato ou sem dizer o que é tarefa do cliente.
- Deixar o diagnóstico passar da primeira semana.
- Mandar manual sem a logo do escritório ou com print que mostra dados de outro cliente.
- Prometer que o cliente não vai pagar multa.
- Tratar a remissão de débitos como perdão automático ou suspender obrigações correntes por causa dela.

> **Critério de conclusão:** contrato assinado com incluído, extras e tarefas do cliente; primeira mensalidade confirmada; cliente com status "Cliente" no CRM e registro com pacote, vencimento, % do limite e pendências; tarefas recorrentes criadas; diagnóstico registrado em até 1 semana; boas-vindas enviada; manuais personalizados enviados.

## Como fazer com IA

**Onde a IA ajuda:** transformar as respostas do diagnóstico num retorno claro para o cliente.

```txt
Você é contadora que acompanha MEIs.
Respostas do diagnóstico do cliente (sem nome, CPF ou CNPJ): [cole as respostas do checklist]
Pacote contratado: [Essencial, Organizado ou Crescimento]

Faça:
1. Uma lista de achados em linguagem simples, sem assustar.
2. Os 2 pontos que vamos resolver primeiro e por quê.
3. O que é tarefa do cliente a partir de agora.
4. Uma mensagem de WhatsApp de até 8 linhas com esse retorno.
Não afirme regra fiscal nem valores de limite: onde depender de regra, escreva [conferir regra vigente].
```

**Cuidados:** nunca cole CPF, CNPJ ou extrato na IA. A IA não confirma enquadramento, limite nem regra de nota: confira na fonte oficial. A contadora revisa o retorno antes de enviar.

## Referências do método

- Kit Código MEI Lucrativo · Roteiro comercial completo (PDF revisado de 07/11/2026)
- Kit Código MEI Lucrativo · Manual de nota fiscal do MEI (PDF revisado de 07/11/2026)
- Kit Código MEI Lucrativo · Passo a passo da guia DAS (PDF revisado de 07/11/2026)

> **Controle:** A validar · regras da LC 238/2026 usadas no diagnóstico (limite, empregados, remissão), regras de nota fiscal do MEI e regra ética de gratuidade da inscrição e da primeira declaração para escritório optante pelo Simples. Lacuna: o kit não traz modelo de contrato nem de proposta.
