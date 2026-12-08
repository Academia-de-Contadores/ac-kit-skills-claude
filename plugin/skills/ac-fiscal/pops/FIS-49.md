---
codigo: FIS-49
titulo: "POP | Entrega da DIRBI"
departamento: Fiscal
skill_executora: ac-fiscal
nivel: E1
onda: 2
fonte_notion: a805eecff00883d3b39101e04d003d41
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "quando a empresa usufrui de um benefício fiscal (por exemplo, a desoneração da folha de pagamentos, CPRB) e precisa declarar o valor do mês"
  aplica_a:
    periodicidade: mensal
    meses: []
    dia_limite: null
    regimes: [presumido, real]
    condicoes: []
  entradas:
    - documento: "competência (mês e ano)"
      origem: contadora
      formato: AAAA-MM
      obrigatorio: true
      muda_resultado: true
    - documento: "benefício usufruído pela empresa (código na lista da DIRBI, por exemplo CPRB)"
      origem: contadora
      formato: "código da lista da DIRBI"
      obrigatorio: true
      muda_resultado: true
    - documento: "memória de cálculo: imposto que seria devido sem o benefício e imposto efetivamente recolhido"
      origem: contadora
      formato: "planilha (CSV)"
      obrigatorio: true
      muda_resultado: true
    - documento: "regime da empresa (Presumido ou Real) e comprovação de que não é MEI nem Simples"
      origem: escritorio
      formato: "cadastro do cliente (JSON)"
      obrigatorio: true
      muda_resultado: true
    - documento: "contadora logada no e-CAC da empresa"
      origem: contadora
      formato: "sessão aberta pela contadora"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "qual o benefício e a competência?"
    - "a empresa é Presumido ou Real?"
    - "o valor sem benefício e o valor pago já estão apurados?"
    - "o valor do benefício mudou por redução de benefícios em lei nova?"
  pare_se:
    - "a empresa é MEI ou do Simples sem CPRB (dispensada)"
    - "o benefício não está na lista da DIRBI vigente"
    - "a memória de cálculo não fecha com a apuração do Domínio"
    - "o prazo (dia 20 do segundo mês seguinte, conforme o aviso do POP) já passou"
    - "qualquer acesso ao e-CAC (a contadora logada faz; nunca automatizar)"
  fontes:
    - id: "fiscal:FIS-KB-064"
      sustenta: "página oficial da DIRBI: quem entrega, lista de benefícios e a IN RFB 2.198/2024 que criou a declaração"
      observacao: "a IN RFB 2.294/2025 e o prazo do dia 20 não estão na base"
    - id: "fiscal:FIS-KB-011"
      sustenta: "Agenda Tributária da RFB: vencimento de cada tributo federal no mês, conferido antes de marcar a data na guia"
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação"
    - id: "softwares:ECAC-06"
      sustenta: "Termo de Uso da RFB, item 7.2: condutas vedadas, entre elas robôs e contornar procuração; por isso a IA prepara e a contadora clica no sistema da Receita"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/dirbi_fruicao.py"
    dados: []
    descricao: "valor do benefício por linha = devido sem o benefício menos o recolhido (exemplo do POP: 10.000 - 2.000 = 8.000), com soma por benefício e tributo (dirbi_fruicao.py)"
  meio:
    tipo: checklist
    caminho: "checklists/FIS-49.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar a memória de cálculo e o quadro de preenchimento em Clientes/<cliente>/<AAAA-MM>/FIS-49/"
    - item: cadastro_cliente
      para: "confirmar o regime (não entrega MEI nem Simples sem CPRB)"
    - item: dado
      para: "memória de cálculo por benefício: devido sem o benefício e recolhido"
      modelo: "modelos/FIS-49-dirbi-fruicao.exemplo.csv"
  entrega: "planilha de fruição por benefício (código, tributo, valor devido sem o benefício, valor pago, valor da exoneração) e quadro de preenchimento da DIRBI pronto para a contadora lançar no e-CAC; o envio só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora confere o quadro preparado, entra no sistema da Receita com o login dela e transmite ou emite ela mesma; a IA não entra no sistema"
  evidencia:
    - "recibo ou protocolo da DIRBI e a planilha de memória de cálculo salvos na pasta do cliente com a competência"
  reverificar_em: null
  casos_de_borda:
    - "empresa com vários benefícios na mesma competência"
    - "benefício reduzido por lei nova"
    - "retificação de DIRBI"
    - "empresa sem benefício no mês (conferir se há dispensa)"
    - "atraso com multa"
  caso_teste: "evaluations/casos/FIS-49.md"
  passa_para: "controle de obrigações mensais do cliente na ac-fiscal"
  executora: ac-fiscal
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, gate_humano, evidencia, casos_de_borda, caso_teste, passa_para]
---

# FIS-49 · POP | Entrega da DIRBI

> **Atualização de legislação (30/11/2026)**
>
> A IN RFB 2.294/2025 ampliou a lista da DIRBI de 88 para **173 benefícios** a partir de jan/2026. Entrega mensal até o **dia 20 do 2º mês seguinte** (ex.: competência 10/2026 vence em 20/12/2026). Entregam: PJ que usufrui de benefício da lista (Lucro Presumido ou Real, inclusive imunes e isentas). Dispensados: MEI e Simples (exceto Simples com CPRB). Multa por atraso de 0,5% a 1,5% da receita bruta, mais 3% sobre valor omitido ou errado. A LC 224/2025 reduziu em 10% vários benefícios a partir de 2026, o que muda os valores declarados. O exemplo do passo 5 (desoneração da folha em 01/2024) é só ilustrativo: a desoneração está em redução gradual.
>
> Base: `references/legislacao-vigente.md` desta skill.

> **Como a IA ajuda neste POP:** a IA confere se a empresa entrega a DIRBI, calcula o valor de cada benefício com o dirbi_fruicao.py e monta o quadro de preenchimento para a contadora lançar no e-CAC logada. O prazo de entrega não está na base: a contadora confere na página oficial. Sem automação no e-CAC.

## Passo a passo (texto do POP da Day)

> **Objetivo:** entregar a DIRBI no e-CAC, informando o valor que a empresa deixou de recolher em impostos devido ao benefício fiscal.

### Informações do processo

- **Processo:** Entrega da DIRBI (declaração de incentivos, renúncias, benefícios e imunidades) da empresa que usufrui de benefício fiscal
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Mensal (por mês de apuração)
- **Quando usar:** quando a empresa usufrui de um benefício fiscal (por exemplo, a desoneração da folha de pagamentos, CPRB) e precisa declarar o valor do mês
- **Sistemas e portais:** e-CAC (Receita Federal)
- **Fonte:** PDF - ENTREGA DIRBI.pdf · Contabilidade Estruturada, Aula 12 (Fiscal parte 1)

---

### Passo a passo

1. Acessar o e-CAC da empresa.
2. Clicar em **Regimes e Registros Especiais** e, depois, em **Declarar Incentivos, Renúncias, Benefícios e Imunidades**.
3. Na subguia **Nova Declaração**, informar o **Mês** e o **Ano** (Período de Apuração) que deseja preencher o informativo e clicar em **Preencher**.
4. Localizar o benefício que deseja declarar e clicar em **Incluir Fruição**.
5. Informar, no campo **Valor** do tributo, o valor da exoneração tributária, ou seja, o valor que deixou de ser recolhido em impostos devido ao benefício.
   - **Exemplo do documento:** empresa beneficiada pela desoneração da folha de pagamentos (CPRB) que, em 01/2024, teria de pagar R\$ 10.000,00 caso fosse tributada sobre a folha, mas acabou pagando apenas R\$ 2.000,00 pelo benefício. O valor informado na DIRBI deve ser a diferença de R\$ 8.000,00.
6. No final da página, clicar em **Próximo**, conferir novamente os valores preenchidos e clicar em **Concluir** para finalizar o envio do informativo.

---

> **Critério de conclusão:** o informativo foi enviado ao clicar em Concluir, depois de conferidos os valores.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · Aula 12 (Fiscal parte 1)
