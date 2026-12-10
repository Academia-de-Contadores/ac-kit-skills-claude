---
codigo: FIS-50
titulo: "POP | Manual do Lucro Presumido (EFD Contribuições e EFD ICMS IPI)"
departamento: Fiscal
skill_executora: ac-fiscal
nivel: E1
onda: 2
fonte_notion: 20a5eecff008834690d481e2da6a7d9b
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "todo mês, na entrega da EFD Contribuições ou da EFD ICMS IPI da empresa do Lucro Presumido"
  aplica_a:
    periodicidade: mensal
    meses: []
    dia_limite: null
    regimes: [presumido]
    condicoes: []
  entradas:
    - documento: "competência (período inicial e final)"
      origem: contadora
      formato: "data inicial e final"
      obrigatorio: true
      muda_resultado: true
    - documento: "notas de entrada e saída do mês escrituradas no Domínio"
      origem: sistema
      formato: "escrituração no Domínio"
      obrigatorio: true
      muda_resultado: true
    - documento: "tipo de escrituração do mês: EFD Contribuições, EFD ICMS IPI ou as duas"
      origem: contadora
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: "recibo da escrituração anterior"
      origem: contadora
      formato: "recibo (PDF)"
      obrigatorio: true
      muda_resultado: false
    - documento: "certificado digital da empresa, usado pela contadora"
      origem: contadora
      formato: "certificado no computador da contadora"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "qual a competência e qual EFD é?"
    - "a apuração do Domínio já foi processada?"
    - "há crédito de PIS e Cofins a informar?"
    - "há movimento de ICMS, IPI ou apenas serviços?"
  pare_se:
    - "a apuração do Domínio diverge das guias pagas"
    - "o programa da EFD mostra erro de validação que não é de cadastro"
    - "falta competência anterior entregue"
    - "a empresa mudou de regime no ano"
    - "é retificadora (a contadora decide)"
    - "EFD-Contribuições de período de 2027 em diante: a entrega mensal normal acabou no PA 12/2026; só segue para fatos geradores anteriores ainda exigíveis pelo regime de caixa e para os créditos presumidos da CBS (F120, F130 e F150) conforme a NT EFD-Contribuições 13/2026 (a contadora decide)"
    - "assinatura e transmissão (a contadora com o certificado)"
  fontes:
    - id: "fiscal:FIS-KB-054"
      sustenta: "Guia Prático da EFD ICMS/IPI: blocos, registros e validação do arquivo"
      vigencia: "versão 3.2.2 de 25/03/2026"
    - id: "fiscal:FIS-KB-055"
      sustenta: "página dos manuais da EFD-Contribuições e da EFD-Reinf"
      observacao: "a base só tem o link; manual não aberto"
    - id: "fiscal:FIS-KB-154"
      sustenta: "NT EFD-Contribuições 13/2026: apuração regular de PIS e Cofins até o PA 12/2026; em 2027 a escrituração fica só para fatos geradores anteriores exigíveis pelo regime de caixa e para os créditos presumidos da CBS (F120, F130 e F150 do estoque de abertura, este até o último dia de junho/2027)"
      vigencia: "a partir do PA 01/2027"
    - id: "fiscal:FIS-KB-046"
      sustenta: "Leis 9.718/1998, 10.637/2002 e 10.833/2003: PIS e Cofins cumulativos e não cumulativos"
      vigencia: "compiladas, em vigor"
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação"
    - id: "softwares:ECAC-06"
      sustenta: "Termo de Uso da RFB, item 7.2: condutas vedadas, entre elas robôs e contornar procuração; por isso a IA prepara e a contadora clica no sistema da Receita"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/conferir_valores.py"
    dados: []
    descricao: "confere PIS, Cofins, ICMS e IPI do Domínio contra as guias e a EFD gerada (conferir_valores.py)"
  meio:
    tipo: checklist
    caminho: "checklists/FIS-50.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar o relatório de validação, a conferência e o recibo em Clientes/<cliente>/<AAAA-MM>/FIS-50/"
    - item: cadastro_cliente
      para: "ler regime e se o cliente é contribuinte do ICMS ou do IPI"
    - item: dominio_aberto
      para: "gerar o arquivo da EFD e os relatórios de apuração no Domínio"
    - item: dado
      para: "valores do mês no Domínio, nas guias e na EFD"
      modelo: "modelos/FIS-50-conferencia-efd.exemplo.csv"
  entrega: "arquivo da EFD gerado e conferido, com relatório de validação do programa e tabela de conferência da apuração (PIS, Cofins, ICMS, IPI) contra as guias, pronto para a contadora assinar e transmitir; a assinatura e a transmissão só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora confere a validação e a conferência, assina com o certificado e transmite ela mesma no programa da Receita"
  evidencia:
    - "recibo de transmissão da EFD e arquivo da escrituração salvos na pasta do cliente com a competência"
  reverificar_em: "2027-01-31"
  casos_de_borda:
    - "Presumido no regime de caixa com receita de 2026 recebida em 2027 (EFD-Contribuições residual)"
    - "estoque de abertura em 01/01/2027 com crédito presumido da CBS (registro F150, uma vez até junho/2027)"
    - "empresa sem movimento (arquivo zerado ou dispensa, a conferir)"
    - retificadora
    - "empresa que só presta serviço (sem EFD ICMS IPI)"
    - "crédito de PIS e Cofins indevido"
    - "mudança de regime no ano"
  caso_teste: "evaluations/casos/FIS-50.md"
  passa_para: "FIS-47 (EFD ICMS IPI do Presumido) e controle de obrigações do cliente na ac-fiscal"
  executora: ac-fiscal
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, gate_humano, evidencia, casos_de_borda, caso_teste, passa_para]
---

# FIS-50 · POP | Manual do Lucro Presumido (EFD Contribuições e EFD ICMS IPI)

> **Atualização de legislação (10/12/2026)**
>
> - **EFD-Contribuições em 2027 (NT EFD-Contribuições 13/2026):** a entrega mensal normal vai até o **PA 12/2026**, porque PIS e Cofins acabam em 01/01/2027. De 2027 em diante a escrituração continua só para fatos geradores anteriores ainda exigíveis pelo regime de caixa e para os créditos presumidos da CBS: depreciação e ativo (F120 e F130) e estoque de abertura (F150, uma vez, até o último dia de junho/2027) (`fiscal:FIS-KB-154`). A EFD ICMS IPI segue normal.
>
> Base: `references/legislacao-vigente.md` desta skill.

> **Como a IA ajuda neste POP:** a IA confere a sequência das entregas, compara a apuração do Domínio com as guias e com a EFD (conferir_valores.py) e lê o relatório de validação do programa. A assinatura e a transmissão ficam com a contadora no programa da Receita, sem automação.

## Passo a passo (texto do POP da Day)

> **Objetivo:** apurar no Domínio a empresa do Lucro Presumido, gerar o arquivo do SPED Fiscal ou da EFD Contribuições, preencher no programa da EFD, assinar com certificado digital e transmitir a escrituração fiscal.

### Informações do processo

- **Processo:** Apuração no Domínio e entrega da EFD Contribuições ou da EFD ICMS IPI (SPED Fiscal) da empresa do Lucro Presumido
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Mensal
- **Quando usar:** todo mês, na entrega da EFD Contribuições ou da EFD ICMS IPI da empresa do Lucro Presumido
- **Sistemas e portais:** Domínio Web, programa da EFD Contribuições ou da EFD ICMS IPI (Sped Fiscal) e certificado digital
- **Fonte:** PDF - POP MANUAL LUCRO PRESUMIDO.pdf · Contabilidade Estruturada, Aula 14 (Fiscal parte 3); POP\_LUCRO\_PRESUMIDO.pdf · POP do Fiscal que já estava no Notion

---

### Passo a passo

1. Acessar o link [https://www.dominioweb.com.br](https://www.dominioweb.com.br).
2. Entrar com o módulo Fiscal.
3. Selecionar a empresa desejada na janela **Troca de empresas**.
   - A busca é por **Código** ou por **Apelido**; em **Empresas**, ficam marcadas as opções **Só deste módulo** e **Ocultar inativas**.
4. Apurar: **Movimentos** → **Apuração**.
5. Colocar a competência desejada em **Período** (**Inicial** e **Final**) → **Processa período**.
6. Clicar em **Relatórios** → **Informativos** → **Federais** → **SPED Fiscal** ou **EFD Contribuições** (a que estiver fazendo) → selecionar para onde vai o arquivo.
7. Abrir no computador o programa da EFD Contribuições ou da EFD ICMS IPI e preencher por sequência.
   - O print mostra o programa **Sped Fiscal - EFD ICMS/IPI - Sistema Público de Escrituração Digital**, com os menus Escrituração Fiscal, Contribuinte, Tabelas, Cópias de Segurança, Configurações, OIE e Sobre.
8. Assinar com certificado digital.
9. Transmitir a escrituração fiscal.

---

> **Critério de conclusão:** a escrituração fiscal foi assinada com certificado digital e transmitida.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · Aula 14 (Fiscal parte 3)
