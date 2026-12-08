---
codigo: FIS-45
titulo: "POP | DCTF com movimento"
departamento: Fiscal
skill_executora: ac-integra-contador
nivel: A
onda: 2
fonte_notion: e295eecff0088276b1748186b34493e8
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "na DCTF mensal de empresa que teve movimento no mês"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: [presumido, real, imune_isenta]
    condicoes: []
  entradas:
    - documento: "competência a regularizar"
      origem: contadora
      formato: AAAA-MM
      obrigatorio: true
      muda_resultado: true
    - documento: "motivo de usar este POP (somente retificar período até dezembro/2024)"
      origem: contadora
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: "arquivo da DCTF original e recibo, se for retificação"
      origem: contadora
      formato: "arquivo da DCTF e recibo (PDF)"
      obrigatorio: false
      muda_resultado: true
    - documento: "contadora logada no e-CAC"
      origem: contadora
      formato: "sessão aberta pela contadora"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "o período é até dezembro/2024 e é só retificação?"
    - "o recibo da DCTF original está salvo?"
    - "o débito do período atual está sendo declarado na DCTFWeb pelo MIT?"
  pare_se:
    - "este POP está OBSOLETO: a DCTF mensal foi extinta para fatos geradores a partir de janeiro/2025 e os débitos federais agora vão na DCTFWeb pelo MIT, no e-CAC (não usar este POP para competência nova; não automatizar; o novo POP DCTFWeb com MIT, com movimento ainda será gravado com a Day)"
    - "só retificação de período até dezembro/2024 pode seguir, com a contadora"
  fontes:
    - id: "fiscal:FIS-KB-012"
      sustenta: "Manual da DCTFWeb: a DCTF mensal foi substituída pela DCTFWeb com o MIT para fatos geradores a partir de janeiro de 2025"
      vigencia: "jan/2025"
    - id: "dp:dp-169"
      sustenta: "Manual do MIT (Módulo de Inclusão de Tributos): como os débitos federais entram na DCTFWeb desde 2025"
    - id: "fiscal:FIS-KB-011"
      sustenta: "Agenda Tributária da RFB: vencimento de cada tributo federal no mês, conferido antes de marcar a data na guia"
    - id: "fiscal:FIS-KB-013"
      sustenta: "Perguntão PJ 2026: interpretação oficial do IRPJ, CSLL, PIS e Cofins"
    - id: "fiscal:FIS-KB-019"
      sustenta: "documentação do Integra Contador por serviço (PGMEI, PGDASD, PARCSN, PARCMEI, SICALC, DCTFWEB, MIT), para a troca do checklist pela API quando a AC contratar"
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação"
    - id: "softwares:ECAC-06"
      sustenta: "Termo de Uso da RFB, item 7.2: condutas vedadas, entre elas robôs e contornar procuração; por isso a IA prepara e a contadora clica no sistema da Receita"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: checklist
    caminho: "checklists/FIS-45.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar a conferência da retificação ou o registro de que o pedido foi redirecionado em Clientes/<cliente>/<AAAA-MM>/FIS-45/"
    - item: cadastro_cliente
      para: "ler o regime e o CNPJ do cliente"
    - item: dado
      para: "competência e motivo (só retificação de período até 12/2024)"
      modelo: "modelos/FIS-45-46-retificacao.exemplo.csv"
    - item: dado
      para: "DCTF original e recibo"
      como_obter: "pasta do cliente ou e-CAC, baixados pela contadora"
      obrigatorio: false
  entrega: "para competência nova, nenhuma entrega por este POP: apenas o aviso de que o POP está obsoleto e o pedido para gravar o novo POP DCTFWeb com MIT; para retificação de período até dezembro/2024, conferência do arquivo e dos pagamentos pronta para a contadora transmitir; a transmissão só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora confere o quadro preparado, entra no sistema da Receita com o login dela e transmite ou emite ela mesma; a IA não entra no sistema"
  evidencia:
    - "no caso de retificação, recibo da DCTF retificadora salvo na pasta"
    - "no caso comum, registro de que o POP foi encaminhado para atualização"
  reverificar_em: null
  casos_de_borda:
    - "retificação de período até dezembro/2024"
    - "empresa que ainda declara pelo programa antigo por engano"
    - "competência de transição na virada de 2024 para 2025"
    - "débito declarado na DCTFWeb e no programa antigo ao mesmo tempo"
  caso_teste: "evaluations/casos/FIS-45.md"
  passa_para: "POP novo DCTFWeb com MIT, com movimento (a gravar com a Day); FIS-35 e FIS-47 seguem normais"
  executora: ac-integra-contador
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, gate_humano, evidencia, casos_de_borda, caso_teste, passa_para]
---

# FIS-45 · POP | DCTF com movimento

> **Atualização de legislação (30/11/2026)**
>
> **Este POP está obsoleto.** A DCTF mensal foi extinta para fatos geradores a partir de janeiro/2025. Os débitos federais (IRPJ, CSLL, PIS, Cofins, IPI e outros) agora são declarados na **DCTFWeb**, pelo **MIT (Módulo de Inclusão de Tributos)**, no e-CAC. O programa DCTF Mensal só serve para retificar períodos até dezembro/2024. **Não automatizar.** Novo POP a gravar com a Day: "DCTFWeb com MIT, com movimento" (gerar o MIT no Domínio ou preencher no e-CAC, transmitir, emitir o DARF pela DCTFWeb).
>
> Base: `references/legislacao-vigente.md` desta skill.

> **Como a IA ajuda neste POP:** a IA confere a competência: de 2025 em diante a DCTF mensal foi substituída pela DCTFWeb com o MIT e o pedido vai para o POP novo (a gravar com a Day); até 12/2024, monta a conferência da retificação para a contadora transmitir logada. Sem automação no e-CAC.

## Passo a passo (texto do POP da Day)

> **Objetivo:** gerar no Domínio a DCTF mensal de empresa com movimento, informar os pagamentos da competência no programa DCTF e entregar a declaração com certificado digital.

### Informações do processo

- **Processo:** DCTF mensal com movimento (Domínio, programa DCTF Mensal e e-CAC)
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Mensal
- **Quando usar:** na DCTF mensal de empresa que teve movimento no mês
- **Sistemas e portais:** Domínio (módulo Fiscal), programa DCTF Mensal 3.6, e-CAC e certificado digital
- **Fonte:** POP\_DCTF\_COM\_MOVIMENTO.pdf · POP do Fiscal que já estava no Notion (Time → POPs → Fiscal)

---

### Passo a passo

1. Acessar o **Domínio** no módulo **Fiscal**.
2. Clicar em **Relatórios** → **Informativos** → **Federais** → **DCTF** → **Mensal**.
3. Na janela **DCTF Mensal**, clicar em **Outros dados**.
4. Preencher como no print (campos destacados):
   - **Forma de tributação do lucro:** Presumido
   - **Qualificação:** PJ em Geral
   - **Situação da PJ no mês da declaração:** PJ não se enquadra em nenhuma das situações anteriores no mês da declaração
5. Clicar em **OK** para salvar as informações preenchidas.
6. Clicar em **Exportar**. O arquivo vai para o **Caminho** indicado na janela (no print, dctf.rfb na pasta Downloads).
7. Abrir o programa **DCTF Mensal** (no print, DCTF Mensal 3.6, aberto pela busca do Windows).
8. Importar o arquivo no programa: **Declaração** → **Importar...**
9. Confirmar os dados e os meses na tela **Dados Iniciais** (período, situação, qualificação da pessoa jurídica e forma de tributação do lucro).
10. Acessar o **e-CAC** para consultar os pagamentos realizados nessa competência: **Pagamentos e Parcelamentos** → **Consulta Pagamentos**.
11. Caso tenha pagamento, seguir neste passo a passo. Caso **não** tenha pagamentos, pular para o passo 16.
12. Preencher os parâmetros da pesquisa que deseja fazer (**Tipo do Documento**, **Data de arrecadação**, **Código de Receita**, **Número do Documento** ou **Faixa de Valores**) e clicar em **Consultar**.
13. Abrir o pagamento feito. A tela **Saldo Disponível da Arrecadação Localizada** mostra o tipo e o número do documento, a data de arrecadação e os valores de principal, multa, juros e total.
14. Entrar no programa da DCTF para dar andamento no preenchimento.
15. Clicar no tipo de guia que está informando o pagamento e em **Incluir**.
    - No print: **IRPJ** → **2089-01 / 2º Trimestre** → **Pagamento** → **Incluir**. A área **Informações do DARF** pede período de apuração, CNPJ, código da receita, data de vencimento, número de referência e valores de principal, multa e juros.
16. No canto inferior esquerdo, clicar em **Resumo**.
17. Confirmar os valores.
18. Validar: clicar no ícone de visto (✓) da barra de ferramentas.
19. Salvar: clicar no ícone ao lado do visto, destacado no print.
20. Entregar: clicar no ícone do globo.
21. Na janela **Transmitir via Internet**, selecionar a declaração que deseja e marcar a opção **Transmitir Utilizando Certificação Digital**.
22. Clicar em **Ok** e selecionar o certificado.
23. Pronto: declaração entregue.

> **Critério de conclusão:** a DCTF está concluída quando a declaração é entregue, transmitida com o certificado digital.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · dados reais tarjados no PDF · POP do Fiscal que já estava no Notion
