---
codigo: FIS-37
titulo: "POP | Simples Nacional sem movimento"
departamento: Fiscal
skill_executora: ac-integra-contador
nivel: A
onda: 1
fonte_notion: faf5eecff00882bab0d001e07839dd07
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "todo mês, para a empresa do Simples Nacional sem movimento (receita zerada) na competência"
  aplica_a:
    periodicidade: mensal
    meses: []
    dia_limite: null
    regimes: [simples]
    condicoes: []
  entradas:
    - documento: "competência (MM/AAAA)"
      origem: contadora
      formato: "MM/AAAA"
      obrigatorio: true
      muda_resultado: true
    - documento: "confirmação escrita do cliente de que não houve receita, nota nem movimento no mês"
      origem: cliente
      formato: "confirmação escrita (MD ou mensagem)"
      obrigatorio: true
      muda_resultado: true
    - documento: "consulta ao ISS e ao Domínio mostrando que não há notas na competência"
      origem: contadora
      formato: "consulta (print ou relatório)"
      obrigatorio: true
      muda_resultado: true
    - documento: "contadora logada no e-CAC com perfil de procurador do CNPJ"
      origem: contadora
      formato: "sessão aberta pela contadora"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "o cliente confirma que não houve nenhuma receita no mês?"
    - "há nota emitida, mesmo que cancelada, ou receita recebida?"
    - "é o primeiro mês da empresa?"
    - "há meses anteriores sem declaração?"
  pare_se:
    - "o cliente teve receita, nota ou recebimento no mês (usar FIS-36)"
    - "PA 12/2026 de cliente que estava no regime de caixa e tem valores a receber em 31/12/2026: eles entram na apuração de dezembro, então o mês não é sem movimento (usar FIS-36)"
    - "PA 11 ou 12/2026: o PGDAS-D pedir a folha dos 12 meses (FS12); a notícia da Receita fala em todas as atividades e não trata de PA zerado, então a contadora confere na tela antes de transmitir"
    - "há competência anterior não declarada ou em atraso (a contadora avalia multa)"
    - "o CNPJ está com pendência cadastral"
    - "qualquer acesso ao e-CAC (a contadora logada transmite; nunca automatizar)"
  fontes:
    - id: "fiscal:FIS-KB-001"
      sustenta: "LC 123/2006: regras do Simples Nacional e do MEI que este POP aplica"
      vigencia: "compilada, em vigor"
    - id: "fiscal:FIS-KB-002"
      sustenta: "Resolução CGSN 140/2018: regulamento do Simples Nacional (apuração, declaração, parcelamento)"
      vigencia: multivigente
    - id: "fiscal:FIS-KB-003"
      sustenta: "manuais oficiais do PGDAS-D, do PGMEI e dos parcelamentos do Simples, que descrevem as telas que a contadora usa"
    - id: "fiscal:FIS-KB-004"
      sustenta: "Perguntão do Simples Nacional e do MEI: interpretação oficial das regras do regime"
      observacao: "o Perguntão do MEI está desatualizado frente à LC 238/2026"
    - id: "fiscal:FIS-KB-019"
      sustenta: "documentação do Integra Contador por serviço (PGMEI, PGDASD, PARCSN, PARCMEI, SICALC, DCTFWEB, MIT), para a troca do checklist pela API quando a AC contratar"
    - id: "softwares:IC-01"
      sustenta: "catálogo de serviços do Integra Contador (idSistema e idServico) para conferir qual serviço da API substitui este checklist"
    - id: "softwares:IC-02"
      sustenta: "procuração do e-CAC exigida por serviço do Integra Contador, condição para usar a API no lugar do checklist"
    - id: "softwares:SN-03"
      sustenta: "PGDAS-D atualizado: nos PA 11/2026 e 12/2026 a folha dos 12 meses (FS12) é informada em todas as atividades"
      vigencia: "PA 11/2026"
    - id: "fiscal:FIS-KB-151"
      sustenta: "Res. CGSN 196/2026, art. 144-C: no regime de caixa, os valores não recebidos até 31/12/2026 entram na apuração de 12/2026"
      vigencia: "DOU 24/11/2026"
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação"
    - id: "softwares:ECAC-06"
      sustenta: "Termo de Uso da RFB, item 7.2: condutas vedadas, entre elas robôs e contornar procuração; por isso a IA prepara e a contadora clica no sistema da Receita"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica (declaração zerada)"
  meio:
    tipo: checklist
    caminho: "checklists/FIS-37.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar a tabela por CNPJ, a declaração e o recibo em Clientes/<cliente>/<AAAA-MM>/FIS-37/"
    - item: cadastro_cliente
      para: "ler o CNPJ e o município do ISS do cliente"
    - item: dado
      para: "confirmação escrita do cliente de mês sem movimento"
      modelo: "modelos/FIS-37-confirmacao-sem-movimento.exemplo.md"
    - item: dado
      para: "consulta de notas da competência no ISS e no Domínio"
      como_obter: "a contadora consulta o ISS do município e o Domínio e salva o print ou o relatório"
  entrega: "declaração zerada pronta para a contadora transmitir: tabela por CNPJ com competência, confirmação do cliente, consulta de notas e situação (zerada, com movimento ou atrasada) e a mensagem ao cliente com o recibo; a transmissão no PGDAS-D só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora confere o quadro preparado, entra no sistema da Receita com o login dela e transmite ou emite ela mesma; a IA não entra no sistema"
  evidencia:
    - "recibo e declaração do mês em PDF, obtidos em Consultar Declarações, salvos na pasta do cliente"
  reverificar_em: "2027-01-20"
  casos_de_borda:
    - "empresa nova sem faturamento"
    - "vários meses zerados em lote"
    - "empresa com mais de um estabelecimento (somar as receitas de todos)"
    - "receita que o cliente esqueceu de informar"
    - "retificação de mês zerado por engano"
  caso_teste: "evaluations/casos/FIS-37.md"
  passa_para: "FIS-36 (se aparecer movimento no mês) e controle de entregas do cliente na ac-fiscal"
  executora: ac-integra-contador
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, gate_humano, evidencia, casos_de_borda, caso_teste, passa_para]
---

# FIS-37 · POP | Simples Nacional sem movimento

> **Atualização de legislação (10/12/2026)**
>
> - **PA 11/2026 e 12/2026:** o PGDAS-D pede a folha dos 12 meses (FS12) de todas as atividades (`softwares:SN-03`). Para empresa zerada a regra não foi conferida: a contadora vê na tela.
> - **PA 12/2026:** cliente que estava no regime de caixa e tem valores a receber em 31/12/2026 inclui esses valores na apuração de dezembro (Res. CGSN 196/2026, art. 144-C, `fiscal:FIS-KB-151`); nesse caso o mês vai para o FIS-36.
>
> Base: `references/legislacao-vigente.md` desta skill.

> **Como a IA ajuda neste POP:** a IA confere a confirmação do cliente e a consulta de notas, marca a situação de cada CNPJ (zerada, com movimento ou atrasada) e deixa o checklist para a contadora transmitir no PGDAS-D logada. Se aparecer receita, manda para o FIS-36. Sem automação no sistema da Receita.

## Passo a passo (texto do POP da Day)

> **Objetivo:** declarar no PGDAS-D, pelo e-CAC, o Simples Nacional zerado da empresa sem movimento no mês e pegar o recibo e a declaração da competência.

### Informações do processo

- **Processo:** Declaração mensal do Simples Nacional zerado (empresa sem movimento)
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Mensal
- **Quando usar:** todo mês, para a empresa do Simples Nacional sem movimento (receita zerada) na competência
- **Sistemas e portais:** e-CAC (Receita Federal), [gov.br](http://gov.br) com certificado digital e PGDAS-D do Simples Nacional
- **Fonte:** PDF - POP MANUAL SIMPLES NACIONAL ZERADO.pdf · Contabilidade Estruturada, Aula 14 (Fiscal parte 3); POP\_SIMPLES\_ZERADO.pdf · POP do Fiscal que já estava no Notion

---

### Passo a passo

1. Acessar o link [https://cav.receita.fazenda.gov.br/ecac/](https://cav.receita.fazenda.gov.br/ecac/).
2. Entrar com certificado digital: no e-CAC, **Entrar com** [**gov.br**](http://gov.br); no [gov.br](http://gov.br), escolher o certificado na janela **Selecionar um certificado** → **OK**.
3. Alterar o perfil de acesso: **Alterar perfil de acesso** → **Procurador de pessoa jurídica - CNPJ** → informar o CNPJ do cliente → **Alterar**.
4. Clicar em **Simples Nacional**, no menu de serviços do e-CAC.
5. Clicar em **PGDAS-D e Defis 2018**, no grupo **Cálculo e Declaração (Simples Nacional)**.
6. Confirmar o captcha: na tela **PGDAS-D 2018 › Entrada - Captcha**, marcar **Sou humano** → **Prosseguir**.
7. Clicar em **Declaração Mensal** → **Declarar/Retificar**.
8. Informar o **Período de Apuração** no formato MM/AAAA → **Salvar**.
9. Informar o valor zerado em **Receitas no mercado interno** → **Calcular** → **Transmitir**.
   - Na tela **Receita Bruta Total do Período de Apuração**, o campo **Receitas no mercado externo** já aparece com 0,00.
   - A tela lembra que deve ser informado o somatório das receitas brutas de todos os estabelecimentos.
10. Pegar o recibo e a declaração do mês da competência em **Declaração Mensal** → **Consultar Declarações**.

---

> **Critério de conclusão:** a declaração zerada foi transmitida e o recibo e a declaração do mês foram pegos em Consultar Declarações.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · dados reais tarjados no PDF · Aula 14 (Fiscal parte 3)
