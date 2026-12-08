---
codigo: FIS-47
titulo: "POP | EFD ICMS/IPI no Lucro Presumido"
departamento: Fiscal
skill_executora: ac-fiscal
nivel: E1
onda: 2
fonte_notion: 4325eecff008834090e381f76ba33d25
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "todo mês, na entrega da EFD ICMS IPI dos clientes do Lucro Presumido"
  aplica_a:
    periodicidade: mensal
    meses: []
    dia_limite: null
    regimes: [presumido]
    condicoes: [contribuinte_icms]
  entradas:
    - documento: "competência (mês inteiro, data inicial e final)"
      origem: contadora
      formato: "data inicial e final"
      obrigatorio: true
      muda_resultado: true
    - documento: "notas de entrada e saída do mês escrituradas no Domínio, com impostos apurados"
      origem: sistema
      formato: "escrituração no Domínio"
      obrigatorio: true
      muda_resultado: true
    - documento: "inventário (bloco H) quando a competência exigir"
      origem: sistema
      formato: "relatório do Domínio"
      obrigatorio: false
      muda_resultado: true
    - documento: "recibo da EFD anterior para conferir a sequência"
      origem: contadora
      formato: "recibo (PDF)"
      obrigatorio: true
      muda_resultado: false
    - documento: "certificado digital da empresa instalado, usado pela contadora"
      origem: contadora
      formato: "certificado no computador da contadora"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "qual a competência e a finalidade (original ou retificadora)?"
    - "a apuração do ICMS e do IPI está fechada no Domínio?"
    - "há inventário ou ajustes de apuração a informar?"
    - "o tipo de atividade e a classificação do estabelecimento estão corretos?"
  pare_se:
    - "a escrituração apresenta erro de validação que não é simples de corrigir"
    - "a apuração do Domínio diverge do valor da guia"
    - "falta nota ou competência anterior sem entrega"
    - "é retificadora (a contadora decide)"
    - "a assinatura e a transmissão (certificado digital da empresa, a contadora faz)"
  fontes:
    - id: "fiscal:FIS-KB-054"
      sustenta: "Guia Prático da EFD ICMS/IPI: blocos, registros e validação do arquivo"
      vigencia: "versão 3.2.2 de 25/03/2026"
    - id: "fiscal:FIS-KB-044"
      sustenta: "LC 87/1996, art. 8º, II e § 5º: base de cálculo do ICMS-ST com MVA e dedução do ICMS próprio, a conta do icms_st.py"
      vigencia: "compilada, em vigor"
    - id: "fiscal:FIS-KB-039"
      sustenta: "Ajustes SINIEF, Atos Cotepe e protocolos do CONFAZ que regulam a ST entre estados"
    - id: "fiscal:FIS-KB-040"
      sustenta: "Convênios ICMS do CONFAZ (ST e DIFAL entre estados)"
    - id: "fiscal:FIS-KB-048"
      sustenta: "RICMS do Paraná: regras do ICMS e da ST para cliente ou destino no PR"
    - id: "fiscal:FIS-KB-066"
      sustenta: "Convênio ICMS 142/2018, Anexos II a XXVI: CEST e segmentos sujeitos à ST"
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação"
    - id: "softwares:ECAC-06"
      sustenta: "Termo de Uso da RFB, item 7.2: condutas vedadas, entre elas robôs e contornar procuração; por isso a IA prepara e a contadora clica no sistema da Receita"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/conferir_valores.py"
    dados: []
    descricao: "confere ICMS e IPI do Domínio contra a guia e a EFD gerada (conferir_valores.py)"
  meio:
    tipo: checklist
    caminho: "checklists/FIS-47.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar o relatório de validação, a conferência e o recibo em Clientes/<cliente>/<AAAA-MM>/FIS-47/"
    - item: cadastro_cliente
      para: "ler regime, inscrição estadual e se o cliente tem ST"
    - item: dominio_aberto
      para: "gerar o arquivo da EFD e o relatório da apuração do ICMS no Domínio"
    - item: dado
      para: "valores do ICMS e do IPI do mês no Domínio, na guia e na EFD"
      modelo: "modelos/FIS-47-conferencia-icms.exemplo.csv"
  entrega: "arquivo da EFD gerado e validado no programa, com o relatório de erros e avisos, tabela de conferência do ICMS e IPI apurado contra o Domínio e a guia, pronto para a contadora assinar e transmitir; a assinatura e a transmissão só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora confere o relatório de validação e a conferência, assina com o certificado e transmite ela mesma no programa da Receita"
  evidencia:
    - "recibo de transmissão da EFD e arquivo da escrituração salvos na pasta do cliente com a competência"
  reverificar_em: null
  casos_de_borda:
    - retificadora
    - "competência com inventário"
    - "ST ou diferencial de alíquota a informar"
    - "empresa sem movimento (arquivo zerado)"
    - "mudança de classificação do estabelecimento"
  caso_teste: "evaluations/casos/FIS-47.md"
  passa_para: "controle de guias e obrigações do cliente na ac-fiscal e, se houver ICMS-ST, FIS-30"
  executora: ac-fiscal
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, gate_humano, evidencia, casos_de_borda, caso_teste, passa_para]
---

# FIS-47 · POP | EFD ICMS/IPI no Lucro Presumido

> **Como a IA ajuda neste POP:** a IA confere a sequência das entregas, compara o ICMS e o IPI do Domínio com a guia e com a EFD (conferir_valores.py) e lê o relatório de erros e avisos do programa. A assinatura com o certificado e a transmissão ficam com a contadora no programa da Receita, sem automação.

## Passo a passo (texto do POP da Day)

> **Objetivo:** gerar no Domínio o arquivo da EFD ICMS IPI das empresas do Lucro Presumido, validar, assinar e transmitir a escrituração no programa da EFD ICMS IPI e salvar o recibo de entrega.

### Informações do processo

- **Processo:** geração e transmissão da EFD ICMS IPI das empresas do Lucro Presumido
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Mensal
- **Quando usar:** todo mês, na entrega da EFD ICMS IPI dos clientes do Lucro Presumido
- **Sistemas e portais:** Domínio, programa da EFD ICMS IPI e certificado digital da empresa
- **Fonte:** DOC - POP LUCRO PRESUMIDO EFD IPI ICMS.docx e PDF - POP EFD ICMS IPI.pdf (mesmo conteúdo) · Contabilidade Estruturada, Aula 13 (Fiscal parte 2)

---

### Passo a passo

1. No Domínio Sistemas, apurar os impostos.
2. Clicar em **Relatórios** → **Informativos** → **Federais** → **SPED Fiscal**.
3. Conferir o caminho onde vai salvar o arquivo.
   - Na tela do SPED Fiscal, o caminho fica no quadro **Arquivo**, campo **Caminho** (no exemplo, um arquivo sped\_fiscal.txt numa pasta da área de trabalho).
   - O print mostra o quadro **Opções** assim: Finalidade do arquivo "0 - Remessa do arquivo original"; Tipo de Atividade "0 - Industrial ou equiparada a industrial"; Classificação do Estabelecimento "09 - Outros"; Gera as contas contábeis por "Código"; Gera a unidade de medida por "Código"; "Gerar observação de interesse do contribuinte" marcado.
4. Por fim, clicar em **OK** para gerar o arquivo.
   - Na mesma tela, o quadro **Período** traz a Data inicial e a Data final (no exemplo, o mês inteiro: de 01/10/2023 a 31/10/2023).
5. Abrir o programa da EFD ICMS IPI.
6. Clicar em **Importar escrituração** e selecionar o arquivo que foi baixado do Domínio.
   - O botão fica na barra de ferramentas do programa. Na janela **Importar Escrituração**, escolher o arquivo (no exemplo, sped.txt, na pasta Downloads) e clicar em **Abrir**.
7. Depois de importar, o programa já valida a escrituração automaticamente. Mesmo que não dê nenhum erro, clicar em **Editar Escrituração** (ícone da barra de ferramentas).
8. Validar novamente (ícone de visto verde na barra de ferramentas).
9. Clicar em **Fechar escrituração** (ícone da barra de ferramentas).
10. Clicar em **Gerar arquivo de escrituração para entrega**, selecionar a escrituração desejada e clicar em **OK**.
    - A janela **Gerar Arquivo para Entrega** lista Contribuinte, CNPJ, SCP, Data Inicial, Data Final, Tipo e Estado (a escrituração aparece como "Validada").
11. Gravar o arquivo.
    - Na janela de salvar, escolher a pasta, conferir o **Nome do arquivo** (tipo "Escrituração Fiscal (\*.txt)") e clicar em **Gravar**.
12. Clicar em **Assinar escrituração**, selecionar a escrituração desejada na janela **Assinar Escrituração** e clicar em **OK**.
13. Selecionar o certificado digital com que deseja assinar.
    - Na janela **Lista de Certificados**, escolher o certificado em "Selecione um certificado digital" e clicar em **OK**.
14. Clicar em **Transmitir escrituração**, selecionar a escrituração desejada e clicar em **OK**.
    - Na janela **Transmitir Escrituração**, a coluna Estado mostra "Assinada" nas escriturações prontas para transmitir.
15. Por fim, salvar o recibo de entrega.
    - Na janela **Recibo de Transmissão**, clicar no ícone de salvar da barra (em destaque no print).

> **Critério de conclusão:** a escrituração foi transmitida e o recibo de entrega foi salvo.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · dados reais tarjados no PDF · Aula 13 (Fiscal parte 2)
