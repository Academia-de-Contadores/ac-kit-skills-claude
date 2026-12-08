---
codigo: FIS-31
titulo: "POP | Emissão da guia mensal do MEI"
departamento: Fiscal
skill_executora: ac-integra-contador
nivel: A
onda: 1
fonte_notion: 5d05eecff0088211a00901d13e3ccaf1
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "todo mês, para gerar o DAS do cliente MEI"
  aplica_a:
    periodicidade: mensal
    meses: []
    dia_limite: null
    regimes: [mei]
    condicoes: []
  entradas:
    - documento: "CNPJ completo do MEI"
      origem: escritorio
      formato: "cadastro do cliente (JSON)"
      obrigatorio: true
      muda_resultado: true
    - documento: "mês de apuração e data prevista para pagamento"
      origem: cliente
      formato: "AAAA-MM e data"
      obrigatorio: true
      muda_resultado: true
    - documento: "situação do MEI: se há DAS atrasados anteriores ou débito antigo (para checar remissão)"
      origem: contadora
      formato: "consulta da contadora"
      obrigatorio: true
      muda_resultado: true
  entrevista:
    - "qual o mês de apuração?"
    - "o DAS está em dia ou há meses atrasados?"
    - "o MEI mudou de atividade, passou do limite ou tem empregado?"
    - "a guia é para pagar em dia ou com atraso?"
  pare_se:
    - "houver DAS de atraso antigo, para conferir se entra na remissão antes de emitir (ver aviso de legislação no topo do POP)"
    - "o MEI passou do limite de faturamento (outro serviço)"
    - "o CNPJ está inapto ou baixado"
    - "o PGMEI pedir captcha ou tela diferente da receita"
  fontes:
    - id: "fiscal:FIS-KB-001"
      sustenta: "LC 123/2006: regras do Simples Nacional e do MEI que este POP aplica"
      vigencia: "compilada, em vigor"
    - id: "fiscal:FIS-KB-002"
      sustenta: "Resolução CGSN 140/2018: regulamento do Simples Nacional (apuração, declaração, parcelamento)"
      vigencia: multivigente
    - id: "fiscal:FIS-KB-003"
      sustenta: "manuais oficiais do PGDAS-D, do PGMEI e dos parcelamentos do Simples, que descrevem as telas que a contadora usa"
    - id: "fiscal:FIS-KB-005"
      sustenta: "LC 238/2026: limites de receita do MEI de 2027 (R$ 110.000,00) e 2028 (R$ 140.000,00) e remissão de dívidas do MEI"
      vigencia: "publicada em 21/10/2026"
    - id: "comum:RFB-24"
      sustenta: "LC 238/2026: novo teto do MEI e remissão de dívidas; em 2026 o limite continua R$ 81.000,00"
      vigencia: "publicada em 21/10/2026"
      observacao: "art. 3º condiciona a ampliação do teto à previsão orçamentária: reconferir antes de usar o teto de 2027"
    - id: "fiscal:FIS-KB-011"
      sustenta: "Agenda Tributária da RFB: vencimento de cada tributo federal no mês, conferido antes de marcar a data na guia"
    - id: "fiscal:FIS-KB-019"
      sustenta: "documentação do Integra Contador por serviço (PGMEI, PGDASD, PARCSN, PARCMEI, SICALC, DCTFWEB, MIT), para a troca do checklist pela API quando a AC contratar"
    - id: "softwares:IC-01"
      sustenta: "catálogo de serviços do Integra Contador (idSistema e idServico) para conferir qual serviço da API substitui este checklist"
    - id: "softwares:IC-02"
      sustenta: "procuração do e-CAC exigida por serviço do Integra Contador, condição para usar a API no lugar do checklist"
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação"
    - id: "softwares:ECAC-06"
      sustenta: "Termo de Uso da RFB, item 7.2: condutas vedadas, entre elas robôs e contornar procuração; por isso a IA prepara e a contadora clica no sistema da Receita"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/limite_mei.py"
    dados:
      - "dados/mei-limite-2026.json"
    descricao: "percentual do limite do MEI usado até o mês (limite_mei.py); o valor do DAS vem do PGMEI"
  meio:
    tipo: checklist
    caminho: "checklists/FIS-31.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar o DAS do mês, a linha de controle e a mensagem ao cliente em Clientes/<cliente>/<AAAA-MM>/FIS-31/"
    - item: cadastro_cliente
      para: "ler o CNPJ e o início de atividade do MEI"
    - item: dado
      para: "pedido do mês: competência, data de pagamento, faturamento do mês e se há DAS atrasado"
      modelo: "modelos/FIS-31-das-mei.exemplo.csv"
  entrega: "guia DAS do mês gerada no PGMEI em PDF, com planilha de controle do mês por MEI (CNPJ, competência, valor, vencimento, situação) e mensagem pronta para o cliente com o vencimento; o envio da guia ao cliente só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora confere o quadro preparado, entra no sistema da Receita com o login dela e transmite ou emite ela mesma; a IA não entra no sistema"
  evidencia:
    - "PDF do DAS salvo na pasta do cliente com o mês na nomenclatura e linha da planilha de controle atualizada"
  reverificar_em: "2027-01-04"
  casos_de_borda:
    - "MEI sem faturamento (DAS continua devido)"
    - "DAS vencido com acréscimos"
    - "mais de um mês a emitir de uma vez"
    - "MEI caminhoneiro ou com valor diferente"
    - "guia de dívida que pode entrar na remissão"
  caso_teste: "evaluations/casos/FIS-31.md"
  passa_para: "FIS-03 (rotina mensal do acompanhamento do MEI, lembrete do dia 15)"
  executora: ac-integra-contador
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, gate_humano, evidencia, reverificar_em, casos_de_borda, caso_teste, passa_para]
---

# FIS-31 · POP | Emissão da guia mensal do MEI

> **Atualização de legislação (30/11/2026)**
>
> Teto do MEI até 31/12/2026: R$ 81 mil. **A partir de 01/01/2027: R$ 110 mil** (R$ 9.166,67 por mês de atividade); **a partir de 01/01/2028: R$ 140 mil**; até **2 empregados** (LC 238/2026). Dívidas federais do MEI constituídas até 13/10/2026 terão remissão de 100% a partir de 01/01/2027, se o DAS ficar em dia nos 6 meses seguintes; antes de emitir guia de atraso antiga, conferir se ela entra na remissão.
>
> Base: `references/legislacao-vigente.md` desta skill.

> **Como a IA ajuda neste POP:** a IA confere o pedido do mês e o percentual do limite (limite_mei.py), avisa se há DAS atrasado que pode entrar na remissão da LC 238/2026, deixa o checklist para a contadora gerar o DAS no PGMEI logada e, depois, salva o PDF, atualiza a planilha de controle e escreve a mensagem ao cliente. Sem automação no PGMEI; a API do Integra Contador só com o ok da AC.

## Passo a passo (texto do POP da Day)

> **Objetivo:** emitir no PGMEI a guia de pagamento mensal (DAS) do MEI.

### Informações do processo

- **Processo:** Emissão da guia mensal (DAS) do MEI
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Mensal
- **Quando usar:** todo mês, para gerar o DAS do cliente MEI
- **Sistemas e portais:** PGMEI (Programa Gerador de DAS do Microempreendedor Individual), no portal do Simples Nacional
- **Fonte:** PDF - POP EMISSÃO DE GUIA DE MENSAL MEI.pdf · Contabilidade Estruturada, Aula 12 (Fiscal parte 1); PDF - POP EMISSÃO DE GUIA MENSAL MEI.pdf · Contabilidade Estruturada, Aula 13 (Fiscal parte 2); POP\_EMISSO\_DE\_GUIA\_MENSAL\_MEI.pdf · POP do Fiscal que já estava no Notion

---

### Passo a passo

1. Acessar o link [http://www8.receita.fazenda.gov.br/SimplesNacional/Aplicacoes/ATSPO/pgmei.app/Identificacao](http://www8.receita.fazenda.gov.br/SimplesNacional/Aplicacoes/ATSPO/pgmei.app/Identificacao).
2. Preencher o CNPJ completo do MEI → **Continuar**.
3. Clicar em **Emitir Guia de Pagamento (DAS)**.
4. Selecionar o ano em **Informe o Ano-Calendário** → **Ok** e, na lista **Selecione o(s) período(s) de apuração**, marcar o mês.
5. Conferir a data em **Informe a data para pagamento do(s) DAS** e clicar em **Apurar/Gerar DAS**.
6. Imprimir.

---

### Pontos de atenção

- O aviso do PGMEI que aparece no print do passo 3 lembra que o MEI, mesmo sem faturamento, deve pagar mensalmente o DAS, e que, se o DAS não tiver sido pago até a data de vencimento, o MEI deve emitir e pagar o novo DAS com acréscimos legais (multa e juros).
- O mesmo aviso diz que a contagem da carência para os benefícios previdenciários começa a partir do primeiro pagamento em dia.

> **Critério de conclusão:** o DAS do mês foi gerado em Apurar/Gerar DAS e impresso.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · dados reais tarjados no PDF · Aula 12 (Fiscal parte 1); cópia na Aula 13 (Fiscal parte 2)
