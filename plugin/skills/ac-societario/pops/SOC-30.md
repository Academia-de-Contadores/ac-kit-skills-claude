---
codigo: SOC-30
titulo: "Checklist | Documentos para mudança de contador"
departamento: Societário
skill_executora: ac-entrada-clientes
nivel: E1
onda: 1
fonte_notion: c415eecf-f008-8205-bf04-8117878b5681
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "Na entrada de um cliente que está mudando de contador"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "autorização de acesso na Receita Federal (serve ao e-CAC e ao eSocial), acesso no FGTS Digital e no Empregador Web; Conectividade Social só para competências até 02/2024"
      origem: cliente
      formato: "autorização de acesso (SOC-18) e acesso da contadora"
      obrigatorio: true
      muda_resultado: false
    - documento: "DP: recibos do eSocial, da EFD-Reinf e da DCTFWeb e guias do FGTS Digital dos últimos 12 meses (DIRF só até o ano-calendário 2024 e GFIP só até a competência 02/2024), última RAIS, relatório de médias, folhas dos últimos 12 meses, fichas de registro, rescisões, programação de férias, evolução de cargos e salários"
      origem: cliente
      formato: "pdf e arquivos da contabilidade anterior"
      obrigatorio: false
      muda_resultado: true
    - documento: "Fiscal: dados de acesso do Simples Nacional, inscrição municipal, acesso à prefeitura e ao Posto Fiscal Eletrônico, sem receber senha por mensagem"
      origem: cliente
      formato: "acesso combinado com a contadora"
      obrigatorio: true
      muda_resultado: false
    - documento: "Contábil: balanço, balancete, razão, diário e DRE até a última escrituração"
      origem: cliente
      formato: "pdf e arquivos da contabilidade anterior"
      obrigatorio: true
      muda_resultado: true
    - documento: "ata ou deliberação de aprovação dos lucros apurados até 2025 (aprovada até 31/12/2025), cronograma de pagamento e saldo desses lucros ainda a pagar"
      origem: cliente
      formato: "pdf (ata) e razão da conta de lucros"
      obrigatorio: false
      muda_resultado: true
    - documento: "Legalização: certidão de inteiro teor ou contrato social, RG e CPF dos sócios"
      origem: cliente
      formato: pdf
      obrigatorio: true
      muda_resultado: true
    - documento: "certificado A1, se houver"
      origem: cliente
      formato: "fica com o cliente e a contadora; a IA não recebe"
      obrigatorio: false
      muda_resultado: false
    - documento: "data de início, contador anterior e se tem funcionários"
      origem: contadora
      formato: "modelos/transferencia-dados.exemplo.md"
      obrigatorio: true
      muda_resultado: true
  entrevista:
    - "a empresa tem funcionários?"
    - "qual foi a última escrituração da contabilidade anterior?"
    - "o contador anterior já foi avisado?"
    - "o cliente tem certificado A1?"
    - "há lucros até 2025 com distribuição aprovada até 31/12/2025 e ainda a pagar?"
  pare_se:
    - "contador anterior não responde ou não entrega"
    - "documentos de folha sem fichas ou rescisões"
    - "escrituração parada há muito tempo"
    - "acessos sem autorização do cliente"
    - "lucros até 2025 a pagar sem ata de aprovação: a contadora decide se há retenção de 10% (Lei 15.270/2025)"
  fontes:
    - id: "contabil:ctb-024"
      sustenta: "Res. CFC 1.590/2020: a contabilidade anterior comunica os fatos ao novo responsável (art. 8º), devolve livros, documentos e arquivos na forma e no prazo do distrato (art. 9º) e responde pelas obrigações acessórias das competências do contrato dela (art. 10)"
      vigencia: "vigente desde 01/07/2020; art. 11 revogado pela Res. CFC 1.703/2023"
    - id: "societario:RFB-12"
      sustenta: "serviço Meus Clientes: consulta do vínculo do profissional contábil com o CNPJ na Redesim"
      vigencia: "página modificada em 23/07/2026"
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026: acesso do escritório aos serviços da Receita pela autorização de acesso do titular, no lugar de senha e da procuração do e-CAC"
      vigencia: "06/04/2026, DOU 09/04/2026"
    - id: "comum:FED-70"
      sustenta: "IN RFB 2.181/2024: DIRF substituída por eSocial e EFD-Reinf para fatos a partir de 01/01/2025 (última DIRF: ano-calendário 2024)"
      vigencia: "DOU 15/03/2024"
    - id: "dp:dp-028"
      sustenta: "FAQ do FGTS Digital: recolhimento pelo FGTS Digital desde a competência 03/2024 (antes, SEFIP/GFIP e Conectividade Social)"
      vigencia: "vigente em 30/11/2026"
      observacao: "CC BY-ND: citado por id e link"
    - id: "comum:dp-013"
      sustenta: "Lei 15.270/2025: lucros até 2025 com distribuição aprovada até 31/12/2025 e pagos nos termos do ato ficam fora da retenção de 10% (Lei 9.250, art. 6º-A, § 3º) e da tributação mínima se pagos de 2026 a 2028 (art. 16-A, § 1º, XII)"
      vigencia: "vigente desde 01/01/2026"
    - id: "comum:FED-58"
      sustenta: "STF, ADIs 7.912 e 7.914: liminar que estendeu a 31/01/2026 o prazo de aprovação dos lucros de 2025; referendo não confirmado"
      vigencia: "decisão de 26/12/2025"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: checklist
    caminho: "checklists/SOC-30.md"
  preparo:
    - item: pasta_escritorio
      para: "conferir os documentos recebidos e guardar o checklist e o pacote em Clientes/<cliente>/<AAAA-MM>/SOC-30/"
    - item: cadastro_cliente
      para: "saber razão social, CNPJ, regime, sócios e se tem funcionários"
    - item: dado
      para: "dados da transferência: data de início, contador anterior, última escrituração e funcionários"
      modelo: "modelos/transferencia-dados.exemplo.md"
    - item: dado
      para: "documentos da contabilidade anterior (DP, fiscal, contábil e legalização)"
      como_obter: "o cliente pede à contabilidade anterior, ou o escritório pede com o termo do SOC-32; a contadora salva o que chegar na pasta do cliente"
  entrega: "checklist executado nos quatro departamentos, cada item como recebido ou faltando, mensagem pronta ao cliente pedindo o que falta e carta pronta ao contador anterior, usando o termo do SOC-32; acessos registrados sem senha; o envio só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "checklist salvo na pasta do cliente com os documentos recebidos e a lista final de pendências"
  reverificar_em: "2027-05-31"
  casos_de_borda:
    - "Prazo médio de entrega da documentação: cerca de 30 dias (ver pontos de atenção)"
  caso_teste: "evaluations/casos/SOC-30.md"
  passa_para: "SOC-32 (termo de transferência) e SOC-24 ou SOC-26 (fluxo de entrada)"
  executora: ac-entrada-clientes
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, meio, preparo, entrega, evidencia, reverificar_em, caso_teste, passa_para]
---

# SOC-30 · Checklist | Documentos para mudança de contador

> **Como a IA ajuda neste POP:** confere na pasta do cliente o que chegou e preenche as quatro seções de `checklists/SOC-30.md` (recebido, faltando ou não se aplica), prepara a mensagem ao cliente e a carta ao contador anterior com o termo do SOC-32. Onde o texto abaixo fala em senha, a IA só registra se o acesso da contadora existe: senha, código de acesso e certificado não passam pela IA. O envio é com o ok da contadora.

> **Atualização de legislação (10/12/2026):** procuração do e-CAC virou autorização de acesso (IN RFB 2.320/2026, `comum:RFB-28`); DIRF extinta para fatos de 2025 em diante (`comum:FED-70`); FGTS pelo FGTS Digital desde a competência 03/2024 (`dp:dp-028`); lucros até 2025 pedem a ata de aprovação (Lei 15.270/2025, `comum:dp-013`).

## Passo a passo (texto do POP da Day)

> **Objetivo:** listar, por departamento, os documentos necessários para a mudança de contador.

**Processo:** Lista de documentos necessários para mudança de contador
**Departamento:** Legalização e Contábil (a lista separa Departamento Pessoal, Fiscal, Contábil e Legalização)
**Tipo:** Checklist · **Recorrência:** Entrada de cliente
**Quando usar:** na entrada de um cliente que está mudando de contador
**Sistemas e portais:** Portal de Serviços da Receita (autorização de acesso), eSocial, e-CAC, FGTS Digital, Empregador Web, Conectividade Social (competências até 02/2024), Portal do Simples Nacional, site da prefeitura, Posto Fiscal Eletrônico, portal da Sefaz e certificado digital A1
**Fonte:** DOC - LISTA DE DOCUMENTOS NECESSÁRIOS PARA MUDANÇA DE CONTADOR.docx · Contabilidade Estruturada, Aula 11 (Contábil); cópia em PDF na Aula 16 (Legalização e mapeamento): PDF - LISTA DE DOCUMENTOS NECESSÁRIOS PARA MUDANÇA DE CONTADOR.pdf

### Orientações de uso

1. A maioria desses documentos pode ser obtida de forma eletrônica; logo, com as devidas autorizações de acesso, o novo responsável técnico terá acesso a boa parte das informações. Todavia, alguns documentos exigem atenção; portanto, listamos os documentos necessários por departamento.

---

### 1. Departamento Pessoal

- [ ] Procuração no Conectividade Social (só para competências até 02/2024)
- [ ] Acesso no FGTS Digital
- [ ] Autorização de acesso na Receita Federal para o eSocial e o e-CAC (SOC-18)
- [ ] Procuração no Empregador Web
- [ ] Senha de acesso do Empregador Web
- [ ] Última DIRF enviada (só até o ano-calendário 2024)
- [ ] Última RAIS enviada
- [ ] Recibos do eSocial, da EFD-Reinf e da DCTFWeb e guias do FGTS Digital dos últimos 12 meses (GFIP só até a competência 02/2024)
- [ ] Relatório de médias (dos últimos dois anos dos empregados ativos)
- [ ] Relatório das folhas de pagamento dos últimos 12 meses, detalhando os cálculos e os valores pagos aos trabalhadores
- [ ] Fichas de registro dos trabalhadores
- [ ] Rescisões calculadas e pagas aos trabalhadores desligados
- [ ] Relatório de programação de férias com o detalhamento dos períodos aquisitivos, incluindo os detalhes das férias gozadas
- [ ] Relatório que demonstre a evolução de cargos e salários de todos os funcionários

---

### 2. Departamento Fiscal

- [ ] Dados de acesso ao portal do Simples Nacional
- [ ] CCM (Inscrição Municipal)
- [ ] Senha de acesso ao site da prefeitura
- [ ] Senha do Posto Fiscal Eletrônico

---

### 3. Departamento Contábil

- [ ] Balanço Patrimonial (até a última escrituração da contabilidade anterior)
- [ ] Balancete (até a última escrituração da contabilidade anterior)
- [ ] Livro Razão (até a última escrituração da contabilidade anterior)
- [ ] Livro Diário (até a última escrituração da contabilidade anterior)
- [ ] DRE – Demonstração do Resultado do Exercício
- [ ] Ata de aprovação dos lucros até 2025 (até 31/12/2025), cronograma de pagamento e saldo desses lucros a pagar

---

### 4. Departamento de Legalização

- [ ] Certidão de Inteiro Teor ou documentos constitucionais (Contrato Social, Certificado do MEI, Requerimento do Empresário)
- [ ] Cópia do RG e do CPF dos sócios

---

### Pontos de atenção

- As autorizações de acesso são suficientes para a entrega das declarações acessórias; todavia, se a empresa emitir um certificado digital A1, é de grande valia enviar uma cópia ao novo contador, facilitando assim alguns processos, como a consulta de NF-e ou CT-e no portal da Sefaz.
- No geral, o prazo médio para entrega da documentação é de 30 dias.

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · Aula 11 (Contábil); cópia na Aula 16 (Legalização e mapeamento)
