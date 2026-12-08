---
codigo: CON-06
titulo: "POP | Integração contábil da folha"
departamento: Contábil
skill_executora: ac-contabil
nivel: E1
onda: 2
fonte_notion: 9ab5eecf-f008-8220-81da-01d51e4f8466
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "Para parametrizar a integração de uma empresa e, a cada competência, para dar baixa nos pagamentos da folha e dos encargos e gerar a integração contábil"
  aplica_a:
    periodicidade: mensal
    meses: []
    dia_limite: null
    regimes: [simples, presumido, real, imune_isenta]
    condicoes: [folha_no_dominio, contabil_no_dominio]
  entradas:
    - documento: "empresa modelo de origem e empresa de destino da cópia da configuração"
      origem: contadora
      formato: texto
      obrigatorio: false
      muda_resultado: true
    - documento: "competência"
      origem: contadora
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: "folha do mês fechada e relatório de encargos"
      origem: escritorio
      formato: "relatórios da folha no Domínio"
      obrigatorio: true
      muda_resultado: true
    - documento: "comprovantes de pagamento de INSS e FGTS (consulta no e-CAC)"
      origem: contadora
      formato: "pdf salvo pela contadora"
      obrigatorio: true
      muda_resultado: true
    - documento: "datas de pagamento corretas de folha e encargos"
      origem: contadora
      formato: "modelos/pagamentos-folha.exemplo.csv"
      obrigatorio: true
      muda_resultado: true
    - documento: "plano de contas da empresa com as contas da folha"
      origem: escritorio
      formato: "plano de contas exportado do Domínio"
      obrigatorio: true
      muda_resultado: true
  entrevista:
    - "é a primeira vez (parametrizar) ou a rotina do mês?"
    - "qual a competência?"
    - "quais encargos foram pagos e em que data?"
    - "a empresa de origem é a mesma de sempre?"
  pare_se:
    - "folha da competência não fechada"
    - "empresa de origem errada"
    - "integração já gerada para a competência (duplicidade)"
    - "plano de contas sem as contas da folha"
    - "valor pago diferente do calculado sem explicação"
  fontes:
    - id: "contabil:ctb-027"
      sustenta: "solução 822 do Domínio: configurar e gerar a integração contábil da folha (só por link)"
    - id: "contabil:ctb-006"
      sustenta: "ITG 2000 (R1), item 6: os lançamentos que a integração gera precisam de data, conta devedora, conta credora, histórico e valor"
      vigencia: "R1 de dezembro de 2014"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: checklist
    caminho: "checklists/CON-06.md"
  preparo:
    - item: pasta_escritorio
      para: "ler a folha e os comprovantes e guardar o quadro de pagamentos e o relatório de integração em Clientes/<cliente>/<AAAA-MM>/CON-06/"
    - item: cadastro_cliente
      para: "saber se a folha e a contabilidade são feitas no Domínio e se o cliente tem funcionários ou só pró-labore"
    - item: dominio_aberto
      para: "a contadora copiar a configuração, dar as baixas e gerar a integração no módulo Folha da empresa certa"
    - item: dado
      para: "valor calculado, valor pago e data de pagamento da folha e de cada encargo"
      modelo: "modelos/pagamentos-folha.exemplo.csv"
    - item: dado
      para: "comprovantes de pagamento do INSS e do FGTS"
      como_obter: "a contadora consulta no e-CAC e no FGTS Digital e salva na pasta do cliente (sistemas do governo: a IA não entra)"
  entrega: "roteiro pronto com empresa de origem e destino, competência, quadro de pagamentos (folha e cada encargo, valor e data de baixa) e conferência entre a folha e a integração; a geração e a gravação no Domínio só depois do ok da contadora"
  ato_externo: false
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "relatório de integração contábil da competência e balancete com os valores da folha salvos na pasta do cliente"
  reverificar_em: "2027-05-31"
  casos_de_borda:
    - "empresa nova sem configuração"
    - "competência com rescisão ou férias"
    - "pagamento em data diferente da folha"
    - "encargo pago com atraso e juros"
    - "cliente só com pró-labore"
  caso_teste: "evaluations/casos/CON-06.md"
  passa_para: "CON-07 (baixas e honorários) e CON-05 (balancete mensal)"
  executora: ac-contabil
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, meio, preparo, entrega, ato_externo, evidencia, reverificar_em, casos_de_borda, caso_teste, passa_para]
---

# CON-06 · POP | Integração contábil da folha

> **Como a IA ajuda neste POP:** monta o quadro de pagamentos da folha e dos encargos (valor calculado, valor pago e data, de cada comprovante) e o roteiro do `checklists/CON-06.md`; depois confere no relatório de integração e no balancete que os valores entraram uma vez só. Copiar a configuração, dar as baixas e gerar a integração no Domínio é da contadora. Nada sai do escritório neste POP.

## Passo a passo (texto do POP da Day)

> **Objetivo:** parametrizar a integração contábil da folha, dar baixa nos pagamentos da folha e dos encargos e gerar a integração contábil.

**Processo:** Integração contábil da folha de pagamento
**Departamento:** Contábil e Departamento Pessoal
**Tipo:** POP (passo a passo) · **Recorrência:** Mensal
**Quando usar:** para parametrizar a integração de uma empresa e, a cada competência, para dar baixa nos pagamentos da folha e dos encargos e gerar a integração contábil
**Sistemas e portais:** Domínio, módulo Folha (o documento não nomeia o sistema)
**Fonte:** DOC - INTEGRAÇÃO CONTÁBIL DA FOLHA.docx · Contabilidade Estruturada, Aula 11 (Contábil)

---

### 1. Para parametrizar

1. Trocar a empresa.
2. Acessar **Arquivo** → **Contabilidade** → **Configurar Integração**.
3. Clicar em **Copiar**.
4. Ticar **"Todas as Contas"**.
5. Clicar em **Empresas**.
6. Procurar a empresa na listagem e clicar em cima.
7. Clicar em **OK**.
8. Selecionar a empresa de origem e a empresa de destino (obs.: a empresa de origem é sempre a mesma; o nome dela foi retirado desta página).
9. Clicar em **Copiar**.

---

### 2. Pagamentos

#### Folha

1. Acessar **Processos** → **Pagamentos** → **Folha**.
2. Clicar em **Novo** → **Gerar**.
3. Conferir a competência.
4. Clicar em **Gravar**.

#### Encargos

1. Selecionar o encargo.
2. Clicar em **Pagar** → **Novo** → **Gerar**.
3. Conferir a competência.
4. Clicar em **Gravar**.

---

### 3. Integração contábil

1. Acessar **Processos** → **Integração Contábil**.
2. Clicar em **Gerar**.
3. Clicar em **Gravar**.

> **Critério de conclusão:** a integração contábil foi gerada e gravada.

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · dados reais tarjados no PDF · Aula 11 (Contábil)
