---
codigo: FIS-33
titulo: "POP | Geração de guias de PIS, COFINS, CSLL, IRPJ e contribuições sociais de PJ a PJ"
departamento: Fiscal
skill_executora: ac-integra-contador
nivel: A
onda: 2
fonte_notion: afe5eecff008829fb5a3014163bcb897
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "quando for preciso gerar o DARF de um desses tributos referente a uma nota fiscal"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: [presumido, real]
    condicoes: []
  entradas:
    - documento: "nota fiscal de serviço (PDF ou XML) com número, data e valor"
      origem: cliente
      formato: "XML ou PDF"
      obrigatorio: true
      muda_resultado: true
    - documento: "CNPJ do contribuinte"
      origem: escritorio
      formato: "cadastro do cliente (JSON)"
      obrigatorio: true
      muda_resultado: true
    - documento: "tributo a gerar (PIS, COFINS, CSLL, IRPJ ou contribuições sociais de PJ a PJ)"
      origem: contadora
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: "período de apuração e valor principal já calculado"
      origem: contadora
      formato: "planilha (CSV)"
      obrigatorio: true
      muda_resultado: true
    - documento: "contadora logada quando o portal pedir"
      origem: contadora
      formato: "sessão aberta pela contadora"
      obrigatorio: false
      muda_resultado: false
  entrevista:
    - "qual o tributo e a nota de referência?"
    - "de quem foi a retenção, do tomador ou do prestador?"
    - "o período de apuração é o mês da nota?"
    - "o valor principal já foi conferido?"
  pare_se:
    - "o código 1708-06 do IRPJ está marcado como A VALIDAR no POP e não pode ser usado sem a contadora conferir (no Sicalc, 1708 é IRRF sobre serviços por PJ)"
    - "o valor total fica abaixo do mínimo do Sicalc"
    - "o débito está inscrito em Dívida Ativa"
    - "o período ou o código de receita estão em dúvida"
    - "o Sicalc pedir captcha"
  fontes:
    - id: "fiscal:FIS-KB-011"
      sustenta: "Agenda Tributária da RFB: vencimento de cada tributo federal no mês, conferido antes de marcar a data na guia"
    - id: "fiscal:FIS-KB-012"
      sustenta: "Manual da DCTFWeb: a DCTF mensal foi substituída pela DCTFWeb com o MIT para fatos geradores a partir de janeiro de 2025"
      vigencia: "jan/2025"
    - id: "fiscal:FIS-KB-013"
      sustenta: "Perguntão PJ 2026: interpretação oficial do IRPJ, CSLL, PIS e Cofins"
    - id: "fiscal:FIS-KB-019"
      sustenta: "documentação do Integra Contador por serviço (PGMEI, PGDASD, PARCSN, PARCMEI, SICALC, DCTFWEB, MIT), para a troca do checklist pela API quando a AC contratar"
    - id: "softwares:IC-01"
      sustenta: "catálogo de serviços do Integra Contador (idSistema e idServico) para conferir qual serviço da API substitui este checklist"
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação"
    - id: "softwares:ECAC-06"
      sustenta: "Termo de Uso da RFB, item 7.2: condutas vedadas, entre elas robôs e contornar procuração; por isso a IA prepara e a contadora clica no sistema da Receita"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/conferir_valores.py"
    dados: []
    descricao: "confere o valor destacado na nota contra o valor principal do DARF (conferir_valores.py); o código de receita é conferido pela contadora"
  meio:
    tipo: checklist
    caminho: "checklists/FIS-33.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar o DARF e a tabela de conferência em Clientes/<cliente>/<AAAA-MM>/FIS-33/"
    - item: cadastro_cliente
      para: "ler o CNPJ e o regime do contribuinte"
    - item: dado
      para: "notas que geram DARF, com tributo, período e valor destacado"
      modelo: "modelos/FIS-33-darf-notas.exemplo.csv"
  entrega: "DARF gerado no Sicalc em PDF salvo como DARF REF NFS, com tabela de conferência (nota, tributo, código de receita, período, valor principal, vencimento) pronta para a contadora; o pagamento só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora confere o quadro preparado, entra no sistema da Receita com o login dela e transmite ou emite ela mesma; a IA não entra no sistema"
  evidencia:
    - "PDF do DARF salvo como DARF REF NFS na pasta do cliente, com a tabela de conferência"
  reverificar_em: null
  casos_de_borda:
    - "dívida já inscrita em Dívida Ativa (usar o Regularize)"
    - "valor abaixo de R$ 10,00 (juntar com outro período se a regra permitir)"
    - "retenção de mais de um tributo na mesma nota"
    - "guia em atraso com juros"
    - "nota cancelada depois da guia"
  caso_teste: "evaluations/casos/FIS-33.md"
  passa_para: "controle de pagamentos do cliente e apuração do mês na ac-fiscal"
  executora: ac-integra-contador
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, gate_humano, evidencia, casos_de_borda, caso_teste, passa_para]
---

# FIS-33 · POP | Geração de guias de PIS, COFINS, CSLL, IRPJ e contribuições sociais de PJ a PJ

> **Como a IA ajuda neste POP:** a IA lê a nota, monta a tabela de conferência (nota, tributo, código de receita, período, valor e vencimento) e confere o valor com o conferir_valores.py; o código 1708-06 marcado A VALIDAR no POP não é usado sem a contadora. O DARF é gerado pela contadora no Sicalc; a IA não entra no sistema e não paga.

## Passo a passo (texto do POP da Day)

> **Objetivo:** gerar no Sicalc da Receita Federal a guia (DARF) de PIS, COFINS, CSLL, IRPJ ou das contribuições sociais de PJ a PJ referente a uma nota.

### Informações do processo

- **Processo:** Geração de guias (DARF) de PIS, COFINS, CSLL, IRPJ e contribuições sociais de PJ a PJ no Sicalc
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Mensal
- **Quando usar:** quando for preciso gerar o DARF de um desses tributos referente a uma nota fiscal
- **Sistemas e portais:** Sicalc (Receita Federal)
- **Fonte:** POP\_GUIAS\_CONTRIBUIES\_SOCIAIS.pdf · POP do Fiscal que já estava no Notion (Time → POPs → Fiscal)

---

### Passo a passo

1. Acessar o link: [https://sicalc.receita.economia.gov.br/sicalc/rapido/contribuinte](https://sicalc.receita.economia.gov.br/sicalc/rapido/contribuinte)
2. Preencher o CNPJ.
   - Na tela **Contribuinte**, marcar **Pessoa Jurídica**, preencher o **CNPJ**, marcar a verificação **Sou humano** e clicar em **Continuar**.
3. Em **Observações (a serem impressas no Darf)**, preencher a qual nota a guia se refere (no print, “DARF REF NFS” seguido do número da nota).
   - A tela já traz **CNPJ**, **Nome**, **Atividade** e **Domicílio atual do contribuinte**.
4. Em **Código ou nome da receita**, preencher o código do imposto que deseja gerar a guia:
   - PIS – 8109-02
   - COFINS – 2172-01
   - CSLL – 2372-01
   - Contribuições Sociais de PJ a PJ – 5952-07
   - IRPJ – 1708-06 \[A VALIDAR: no Sicalc, 1708 é o código do IRRF sobre serviços prestados por PJ\]
   - Depois de escolher a receita, preencher **Período de Apuração** e **Valor do Principal**, campos destacados no print.
5. Clicar em **Calcular**.
6. Selecionar a guia na coluna **Sel** e clicar em **Emitir Darf**.
7. Salvar o DARF como “DARF REF NFS”.

---

### Pontos de atenção

Avisos que o Sicalc mostra no print (código 5952-07, tela de 2023):

- Antes de efetuar o pagamento, verificar se o débito não foi inscrito em Dívida Ativa da União, pelo Portal e-CAC, serviço Certidões e Situação Fiscal → Consulta Pendências. Se já foi inscrito, o DARF deve ser emitido no Portal Regularize (acesso autenticado), opção Emitir Guia de Pagamento.
- O período de apuração é mensal (ME); informe a data no formato MM/AAAA (mês e ano).
- O valor total não pode ser inferior a R\$ 10,00.

> **Critério de conclusão:** o DARF foi emitido e salvo como “DARF REF NFS”.

### Versão em PDF

(anexo no Notion)

> **Controle:** Revisar: código 1708-06 a validar · dados reais tarjados no PDF · POP do Fiscal que já estava no Notion
