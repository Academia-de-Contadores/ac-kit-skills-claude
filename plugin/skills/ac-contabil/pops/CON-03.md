---
codigo: CON-03
titulo: "POP | SPED Contábil (ECD) pelo Domínio"
departamento: Contábil
skill_executora: ac-contabil
nivel: E1
onda: 4
fonte_notion: cfd5eecf-f008-8254-ada2-81fcb2a5fb38
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "Na entrega da ECD de cada cliente, depois que o balancete do ano trabalhado estiver realizado e fechado"
  aplica_a:
    periodicidade: anual
    meses: [6]
    dia_limite: null
    regimes: [presumido, real, imune_isenta]
    condicoes: [contabil_no_dominio]
  entradas:
    - documento: "balancete do ano trabalhado fechado e zeramento feito (CON-02)"
      origem: escritorio
      formato: "pdf do balancete do Domínio"
      obrigatorio: true
      muda_resultado: true
    - documento: "período da ECD"
      origem: contadora
      formato: "modelos/ecd-dados.exemplo.md"
      obrigatorio: true
      muda_resultado: true
    - documento: "recibo da última ECD transmitida, com o número do livro"
      origem: escritorio
      formato: pdf
      obrigatorio: false
      muda_resultado: true
    - documento: "regime do ano todo ou parte dele, para o indicador de início de período"
      origem: contadora
      formato: "modelos/ecd-dados.exemplo.md"
      obrigatorio: true
      muda_resultado: true
    - documento: "dados dos signatários: CPF ou CNPJ, nome e qualificação de contador e da empresa"
      origem: contadora
      formato: "modelos/ecd-dados.exemplo.md"
      obrigatorio: true
      muda_resultado: false
    - documento: "e-CNPJ para recuperar a ECD anterior, se for preciso, com a contadora logada"
      origem: contadora
      formato: "certificado fica com a contadora; a IA não recebe"
      obrigatorio: false
      muda_resultado: false
    - documento: "arquivo gerado pelo Domínio para o validador"
      origem: contadora
      formato: "arquivo da ECD gerado pelo Domínio"
      obrigatorio: true
      muda_resultado: false
    - documento: "relatório de erros do validador, se houver"
      origem: contadora
      formato: "pdf ou print do validador"
      obrigatorio: false
      muda_resultado: false
  entrevista:
    - "a empresa ficou no mesmo regime o ano todo ou mudou?"
    - "é a primeira ECD?"
    - "qual foi o último livro transmitido?"
    - "quem assina pela empresa e pelo contador?"
    - "o cliente tem e-CNPJ?"
  pare_se:
    - "balancete não fechado"
    - "erros no validador"
    - "falta a ECD anterior e não há e-CNPJ para recuperar"
    - "signatário com dado incompleto (principal causa de erro na transmissão)"
    - "a segunda forma de recuperar a ECD ainda está a validar com a Day"
    - "prazo do art. 5º já passou: entrega em atraso sujeita às multas do art. 11 da IN RFB 2.003/2021; a contadora decide"
    - "cliente do Simples Nacional ou inativo, dispensado da ECD (IN RFB 2.003/2021, art. 3º, § 1º): confirmar com a contadora antes de gerar"
  fontes:
    - id: "contabil:ctb-049"
      sustenta: "IN RFB 2.003/2021: livros da ECD e assinatura com certificado ICP-Brasil (art. 2º), quem é obrigado e quem é dispensado (art. 3º), prazo até o último dia útil de junho do ano seguinte (art. 5º) e multas por atraso, incorreção ou omissão (art. 11)"
      vigencia: "texto vigente com a IN RFB 2.142/2023"
    - id: "contabil:ctb-048"
      sustenta: "Perguntas frequentes da ECD: prazo de entrega e condições para recuperar a ECD anterior"
      vigencia: "atualizada em 09/09/2026"
    - id: "contabil:ctb-012"
      sustenta: "Manual da ECD, leiaute 9: blocos e registros, indicador de início de período, plano referencial e regras de validação"
      vigencia: "leiaute 9, manual de jan/2026"
    - id: "contabil:ctb-028"
      sustenta: "solução 357 do Domínio: configurar os parâmetros e gerar o arquivo da ECD (só por link)"
    - id: "contabil:ctb-029"
      sustenta: "solução 6973 do Domínio: checklist da ECD antes de gerar (só por link)"
    - id: "comum:dp-013"
      sustenta: "Lei 15.270/2025, art. 16-B, §§ 4º a 6º (na Lei 9.250): o redutor da tributação mínima do sócio de renda alta depende de demonstrações financeiras da PJ pela lei societária e pelas normas contábeis (na forma de regulamento); empresa fora do lucro real pode optar por cálculo simplificado do lucro contábil"
      vigencia: "a partir do exercício 2027 (ano-calendário 2026)"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: checklist
    caminho: "checklists/CON-03.md"
  preparo:
    - item: pasta_escritorio
      para: "ler o balancete e o recibo da última ECD e guardar o quadro, o recibo novo e o pacote em Clientes/<cliente>/<AAAA-MM>/CON-03/"
    - item: cadastro_cliente
      para: "saber regime, se é obrigado à ECD e quem assina pela empresa"
    - item: dominio_aberto
      para: "a contadora gravar os parâmetros e os signatários e gerar o arquivo da ECD na empresa certa"
    - item: certificado_login
      para: "a contadora assinar e transmitir a ECD e, se preciso, recuperar a anterior pelo Receitanet com o certificado dela; a IA não recebe o certificado"
    - item: dado
      para: "período, regime no ano, último livro e signatários"
      modelo: "modelos/ecd-dados.exemplo.md"
    - item: dado
      para: "recibo da última ECD transmitida"
      como_obter: "a contadora salva o recibo na pasta do cliente; sem ele, recupera pelo Receitanet (sistema da Receita: a IA não entra)"
      obrigatorio: false
  entrega: "roteiro da ECD com os números prontos: parâmetros do Domínio, período, indicador de início de período, plano referencial, número do livro, demonstrativos a marcar e signatários preenchidos, mais o checklist de validação; geração no validador, assinatura e transmissão são da contadora (sistemas da Receita, sem robô), só depois do ok dela"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "recibo de transmissão da ECD e escrituração com status laranja no validador, salvos na pasta do exercício"
  reverificar_em: "2027-05-31"
  casos_de_borda:
    - "empresa que mudou de regime no ano"
    - "primeira ECD sem anterior para recuperar"
    - "ECD substituta"
    - "cliente sem e-CNPJ"
    - "signatário errado ou faltando"
    - "cliente dispensado da ECD (Simples ou presumido com livro caixa) com sócio de renda alta: a escrituração completa e as demonstrações financeiras sustentam o redutor do art. 16-B da Lei 9.250 (comum:dp-013); avisar a contadora, regulamento ainda pendente"
  caso_teste: "evaluations/casos/CON-03.md"
  passa_para: "ECF na ac-fiscal, quando houver"
  executora: ac-contabil
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, meio, preparo, entrega, evidencia, reverificar_em, casos_de_borda, caso_teste, passa_para, executora]
---

# CON-03 · POP | SPED Contábil (ECD) pelo Domínio

> **Como a IA ajuda neste POP:** prepara o quadro dos parâmetros e dos signatários, o período, o indicador de início de período e o número do livro, e preenche o `checklists/CON-03.md`; depois lê o relatório de erros do validador que a contadora salvou. Validador da ECD, Receitanet e transmissão são sistemas da Receita: a contadora faz, sem robô (IN RFB 2.320/2026, art. 13). Prazo geral: último dia útil de junho do ano seguinte (`contabil:ctb-049`, art. 5º).

## Passo a passo (texto do POP da Day)

> **Objetivo:** gerar no Domínio o arquivo do SPED Contábil (ECD) e validar, assinar e transmitir no validador da ECD, recuperando a ECD anterior quando for preciso.

**Processo:** SPED Contábil (ECD) gerado pelo Domínio e transmitido pelo validador da ECD
**Departamento:** Contábil
**Tipo:** POP (passo a passo) · **Recorrência:** Anual
**Quando usar:** na entrega da ECD de cada cliente, depois que o balancete do ano trabalhado estiver realizado e fechado
**Sistemas e portais:** Domínio (Contabilidade), Validador ECD (baixado no site do SPED), Receitanet (Receitanet BX nas telas) e certificado digital e-CNPJ
**Fonte:** PDF - POPS SPED CONTÁBIL PELA DOMÍNIO.pdf · Contabilidade Estruturada, Aula 11 (Contábil)

### Orientações de uso

1. Para iniciar o SPED, o balancete do ano trabalhado precisa estar realizado e fechado.

---

### 1. Parâmetros no Domínio

1. Acessar **Contabilidade** → **Controle** → **Parâmetros**.
2. Ir em **Geral** → **Informativos** → **Geral** e ticar as opções **SPED Contábil** e **SPED ECF**. O restante não precisa alterar.
3. Na aba **SPED Contábil**, marcar a primeira opção: **Livro Diário Completo**.
4. Em **Dados SPED** → **Plano Referencial**, não é necessário alterar as informações.
5. Em **Dados SPED** → **Signatários** (abas **SPED ECF** e **SPED Contábil**), colocar as informações corretas para a assinatura no SPED:
   - sempre cadastrar o contador(a) e a empresa;
   - preencher todas as colunas: **CPF/CNPJ**, **Nome do Signatário** e **Qualificação do Assinante** (no exemplo, **900 - Contador** para o contador e **999 - Outros** para a empresa).
6. Depois de preencher todas as informações, clicar em **Gravar**.

---

### 2. Geração do arquivo da ECD no Domínio

1. Acessar **Relatórios** → **Informativos** → **SPED Contábil**.
2. Colocar o período da ECD em **Inicial** e **Final** (no exemplo, 01/01/2024 a 31/12/2024).
3. Indicar em **Caminho** a pasta onde o arquivo vai ser salvo no computador.
4. Clicar em **Outros Dados...**.
5. Na aba **Geral**, configurar conforme a empresa:
   - empresa no Lucro Presumido o ano todo (no exemplo, cliente no Lucro Presumido desde 2023): **Indicador de início de período** = **0 - Normal (Início no primeiro dia do ano)**;
   - empresa que virou Lucro Presumido há alguns meses: colocar somente esse tempo, e não o ano todo; no exemplo do documento, a opção escolhida é **1 - Abertura** e no início vai a competência apenas do período que vai ser transmitido;
   - marcar **Gerar somente contas com movimento**;
   - em **Plano de Contas Referencial**, selecionar **2 - PJ em Geral - Lucro Presumido**.
6. Na aba **Dados**, conferir qual foi a última ECD transmitida e colocar o número seguinte em **Número do Livro** (no exemplo, o último livro do cliente foi o 13, então este é o 14).
7. Na aba **Demonstrativos**, marcar **Balanço Patrimonial** e **Demonstrativo do Resultado do Exercício (DRE)**.
8. Nas outras abas não é preciso configurar: só clicar em **OK**. O arquivo fica salvo na pasta indicada, pronto para importar no validador.

---

### 3. Importação e validação no validador da ECD

1. No site do SPED, em **Downloads**, baixar e instalar o **Validador ECD**.
2. Abrir o validador e clicar na opção **ECD** na parte de cima.
3. Na janela **Importar Escrituração**, procurar onde o arquivo foi salvo e importar.
4. Validar o arquivo (no **Passo a Passo**: Importar → **Validar** → Gerar → Assinar → Transmitir), para verificar se não existe nenhum erro.
5. Se aparecerem erros: eles podem ser por falta de informação ou por falta da ECD anterior. No segundo caso, recuperar a ECD anterior (etapa 4).

---

### 4. Recuperação da ECD anterior

1. No validador, acessar **Escrituração** → **Recuperar ECD anterior**.
2. Baixar o sistema de recuperação: no mesmo site do SPED em que foi instalado o validador, instalar o **Receitanet**. O documento diz que existem duas formas de recuperar, mas só descreve esta. [A VALIDAR: qual é a outra forma de recuperar a ECD anterior]
3. No Receitanet, selecionar o certificado **e-CNPJ** (é necessário ter e-CNPJ).
4. Ir em **Pesquisa** e selecionar:
   - sistema: **SPED Contábil**;
   - tipo de arquivo: **Escrituração Contábil Digital**;
   - tipo de pesquisa: **Por Período da Escrituração**.
5. Colocar o período do ano anterior em **Data de início** e **Data de fim**.
6. Assim que a escrituração aparecer, instalar e importar no validador da ECD.

---

### 5. Geração, assinatura e transmissão

1. Depois de validar, gerar a ECD e salvar.
2. Assinar pelo contador(a) e pelo empresário ou empresa, conforme foi colocado nos signatários do Domínio.
3. Depois de assinar, transmitir.

---

### Pontos de atenção

- Os signatários (**Dados SPED** → **Signatários**) são o lugar onde mais dá erro ao transmitir o SPED: preencher todas as informações.
- A configuração da aba **Geral** depende da empresa: Lucro Presumido no ano todo ou só há alguns meses.
- O número do livro é sempre o seguinte ao da última ECD transmitida.
- Alguns erros podem ser resolvidos direto no validador.

> **Critério de conclusão:** depois da transmissão, a escrituração fica da cor laranja; e fim.

**Versão em PDF:** (anexo no Notion)

> **Controle:** Revisar: falta a 2ª forma de recuperar a ECD · dados reais tarjados no PDF · Aula 11 (Contábil)
