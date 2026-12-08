---
codigo: FIS-46
titulo: "POP | DCTF sem movimento"
departamento: Fiscal
skill_executora: ac-integra-contador
nivel: A
onda: 2
fonte_notion: 6155eecff00882ab96300149a8aa016c
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "na DCTF mensal de empresa sem movimento no mês"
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
    - documento: "arquivo e recibo da DCTF original, se for retificação"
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
    - "a empresa realmente não teve movimento ou há débito a declarar?"
    - "a DCTFWeb sem movimento do período atual está sendo feita pelo MIT?"
  pare_se:
    - "este POP está OBSOLETO: a DCTF mensal foi extinta para fatos geradores a partir de janeiro/2025 e a declaração sem movimento passou para a DCTFWeb pelo MIT, no e-CAC (não usar para competência nova; não automatizar; o novo POP DCTFWeb com MIT, sem movimento ainda será gravado com a Day)"
    - "só retificação de período até dezembro/2024 pode seguir, com a contadora"
  fontes:
    - id: "fiscal:FIS-KB-012"
      sustenta: "Manual da DCTFWeb: a DCTF mensal foi substituída pela DCTFWeb com o MIT para fatos geradores a partir de janeiro de 2025"
      vigencia: "jan/2025"
    - id: "dp:dp-169"
      sustenta: "Manual do MIT (Módulo de Inclusão de Tributos): como os débitos federais entram na DCTFWeb desde 2025"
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
    caminho: "checklists/FIS-46.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar a conferência da retificação ou o registro de que o pedido foi redirecionado em Clientes/<cliente>/<AAAA-MM>/FIS-46/"
    - item: cadastro_cliente
      para: "ler o regime e o CNPJ do cliente"
    - item: dado
      para: "competência e motivo (só retificação de período até 12/2024)"
      modelo: "modelos/FIS-45-46-retificacao.exemplo.csv"
    - item: dado
      para: "DCTF original e recibo"
      como_obter: "pasta do cliente ou e-CAC, baixados pela contadora"
      obrigatorio: false
  entrega: "para competência nova, nenhuma entrega por este POP: aviso de que está obsoleto e pedido para gravar o novo POP DCTFWeb com MIT, sem movimento; para retificação de período até dezembro/2024, conferência do arquivo pronta para a contadora transmitir; a transmissão só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora confere o quadro preparado, entra no sistema da Receita com o login dela e transmite ou emite ela mesma; a IA não entra no sistema"
  evidencia:
    - "no caso de retificação, recibo da DCTF retificadora salvo"
    - "no caso comum, registro de que o POP foi encaminhado para atualização"
  reverificar_em: null
  casos_de_borda:
    - "retificação de período até dezembro/2024"
    - "empresa com movimento que foi declarada como inativa por engano"
    - "competência de transição na virada de 2024 para 2025"
    - "empresa recém-aberta"
  caso_teste: "evaluations/casos/FIS-46.md"
  passa_para: "POP novo DCTFWeb com MIT, sem movimento (a gravar com a Day)"
  executora: ac-integra-contador
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, gate_humano, evidencia, casos_de_borda, caso_teste, passa_para]
---

# FIS-46 · POP | DCTF sem movimento

> **Atualização de legislação (30/11/2026)**
>
> **Este POP está obsoleto.** A DCTF mensal foi extinta para fatos geradores a partir de janeiro/2025; a declaração sem movimento passou para a **DCTFWeb/MIT** no e-CAC. O programa DCTF Mensal só serve para retificar períodos até dezembro/2024. **Não automatizar.** Novo POP a gravar com a Day: "DCTFWeb com MIT, sem movimento".
>
> Base: `references/legislacao-vigente.md` desta skill.

> **Como a IA ajuda neste POP:** a IA confere a competência: de 2025 em diante a declaração sem movimento vai pela DCTFWeb com o MIT e o pedido vai para o POP novo (a gravar com a Day); até 12/2024, monta a conferência da retificação para a contadora transmitir logada. Sem automação no e-CAC.

## Passo a passo (texto do POP da Day)

> **Objetivo:** gerar no Domínio a DCTF mensal de empresa sem movimento, marcando a PJ como inativa no mês da declaração, e entregar a declaração com certificado digital.

### Informações do processo

- **Processo:** DCTF mensal sem movimento (PJ inativa no mês da declaração)
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Mensal
- **Quando usar:** na DCTF mensal de empresa sem movimento no mês
- **Sistemas e portais:** Domínio (módulo Fiscal), programa DCTF Mensal 3.6 e certificado digital
- **Fonte:** POP\_DCTF\_SEM\_MOVIMENTO.pdf · POP do Fiscal que já estava no Notion (Time → POPs → Fiscal)

---

### Passo a passo

1. Acessar o **Domínio** no módulo **Fiscal**.
2. Clicar em **Relatórios** → **Informativos** → **Federais** → **DCTF** → **Mensal**.
3. Na janela **DCTF Mensal**, clicar em **Outros dados**.
4. Preencher como no print, marcando a opção **PJ inativa no mês da declaração**.
5. Clicar em **OK** para salvar as informações preenchidas.
6. Clicar em **Exportar**.
7. Abrir o programa **DCTF Mensal** (no print, DCTF Mensal 3.6, aberto pela busca do Windows).
8. Importar o arquivo no programa: **Declaração** → **Importar...**
9. Confirmar os dados e os meses na tela **Dados Iniciais**. A opção **PJ inativa no mês da declaração** aparece marcada.
10. Validar: clicar no ícone de visto (✓) da barra de ferramentas.
11. Salvar: clicar no ícone ao lado do visto, destacado no print.
12. Entregar: clicar no ícone do globo.
13. Na janela **Transmitir via Internet**, selecionar a declaração que deseja e marcar a opção **Transmitir Utilizando Certificação Digital**.
14. Clicar em **Ok** e selecionar o certificado.
15. Pronto: declaração entregue.

> **Critério de conclusão:** a DCTF sem movimento está concluída quando a declaração é entregue, transmitida com o certificado digital.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · dados reais tarjados no PDF · POP do Fiscal que já estava no Notion
