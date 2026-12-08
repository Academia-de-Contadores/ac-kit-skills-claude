---
codigo: FIS-72
titulo: "POP | Emissão da guia de parcelamento na PGFN"
departamento: Fiscal
skill_executora: ac-portais-governo
nivel: E3
onda: 3
fonte_notion: 6c35eecff008836cbd6c01fdab8a3820
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "sempre que precisar emitir a guia da parcela vigente de um parcelamento ou acordo de transação do cliente na PGFN"
  aplica_a:
    periodicidade: mensal
    meses: []
    dia_limite: null
    regimes: []
    condicoes: [tem_parcelamento]
  entradas:
    - documento: "tabela de controle das parcelas (negociação, modalidade, situação da conta, parcela, vencimento, valor, pagamento)"
      origem: escritorio
      formato: "CSV no modelo modelos/FIS-69-parcelas.exemplo.csv"
      obrigatorio: true
      muda_resultado: true
    - documento: "mês da parcela a emitir"
      origem: contadora
      formato: "AAAA-MM"
      obrigatorio: true
      muda_resultado: true
    - documento: "CNPJ do cliente devedor"
      origem: escritorio
      formato: "cadastro do cliente (cliente.json)"
      obrigatorio: true
      muda_resultado: false
    - documento: "contadora logada no e-CAC pelo certificado do escritório com procuração (nunca pedir senha)"
      origem: contadora
      formato: "sessão dela; a IA não entra"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "qual a negociação e o mês da parcela?"
    - "a negociação está deferida?"
    - "as parcelas anteriores foram pagas?"
    - "o cliente quer antecipar parcelas?"
  pare_se:
    - "controle_parcelas.py apontar parcela vencida sem pagamento (risco de rescisão; a contadora decide)"
    - "a negociação não está deferida"
    - "o valor da prestação ou os juros divergem da tabela"
    - "o sistema de negociações está fora do horário de funcionamento"
    - "o nome do arquivo e a pasta citam MEI no POP (A VALIDAR): a contadora confirma"
    - "qualquer passo no e-CAC ou na PGFN: modo guiado, a contadora clica"
  fontes:
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026, art. 13: vedada automação no e-CAC, porta de entrada do sistema da PGFN; modo guiado"
    - id: "softwares:ECAC-06"
      sustenta: "Termo de Uso da RFB, item 7.2.2: bots e scrapers vedados"
    - id: "softwares:ECAC-04"
      sustenta: "lista de serviços do e-CAC: dívida ativa da União, pagamento e parcelamento"
      observacao: "LACUNA DE FONTE OFICIAL: a norma do parcelamento e da transação na PGFN e as regras de rescisão não estão na base; vencimento e situação vêm da tela"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/controle_parcelas.py"
    dados: []
    descricao: "controle_parcelas.py confere na tabela a situação da conta, as parcelas vencidas sem pagamento e a parcela do mês, e registra valor e vencimento lidos da guia emitida; não calcula juros"
  meio:
    tipo: receita_portal
    caminho: "portais/fis-72-parcelamento-pgfn.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar a guia e a tabela de controle em Clientes/<cliente>/<AAAA-MM>/FIS-72/"
    - item: pasta_downloads
      para: "pegar o PDF da guia que a contadora emitir"
    - item: certificado_login
      para: "a contadora entra no e-CAC com o certificado do escritório e troca o perfil para o CNPJ do cliente; a IA não entra"
    - item: cadastro_cliente
      para: "pegar o CNPJ do devedor e confirmar que ele tem parcelamento"
    - item: dado
      para: "tabela de controle das parcelas da negociação"
      modelo: "modelos/FIS-69-parcelas.exemplo.csv"
  entrega: "tabela de controle conferida, receita lida com a contadora, guia da parcela salva em PDF e registrada na tabela, e mensagem ao cliente com valor e vencimento; o envio e o pagamento só depois do ok"
  ato_externo: true
  gate_humano: "a contadora confere a tabela e o demonstrativo e decide emitir; envio ao cliente e pagamento pedem novo ok"
  evidencia:
    - "PDF da guia da parcela e tabela de controle atualizada no pacote"
  reverificar_em: null
  casos_de_borda:
    - "mais de uma negociação do mesmo CNPJ"
    - "acordo de transação com entrada"
    - "parcela atrasada"
    - "negociação rescindida"
    - "empresa com procuração vencida"
  caso_teste: "evaluations/casos/FIS-72.md"
  passa_para: "controle de pagamentos do cliente e FIS-68 (certidão, quando o parcelamento regulariza)"
  executora: ac-portais-governo
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, ato_externo, evidencia, casos_de_borda, passa_para]
---

# FIS-72 · POP | Emissão da guia de parcelamento na PGFN

> **Como a IA ajuda neste POP:** a IA confere a tabela de parcelas com `controle_parcelas.py` e guia a contadora pela receita `portais/fis-72-parcelamento-pgfn.md` da ac-portais-governo em modo guiado: no e-CAC e na PGFN quem clica é ela. A IA registra valor e vencimento da guia emitida.

## Passo a passo (texto do POP da Day)

> **Objetivo:** emitir a guia (documento de arrecadação) da parcela do mês de um parcelamento na PGFN, pelo Sistema de Negociações, e salvá-la na pasta de parcelamentos do Fiscal.

### Informações do processo

- **Processo:** emissão da guia de parcelamento da dívida ativa da União na PGFN
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Por demanda
- **Quando usar:** sempre que precisar emitir a guia da parcela vigente de um parcelamento ou acordo de transação do cliente na PGFN
- **Sistemas e portais:** e-CAC (Receita Federal) com login [Gov.br](http://Gov.br) e certificado digital do escritório; Regularize (PGFN) e Sistema de Negociações (SISPAR)
- **Fonte:** DOC - POP PARCELAMENTLO PGFN.docx (versão mais recente, base desta página) e PDF - POP EMISSÃO DE GUIA DE PARCELAMENTO PGFN.pdf (versão de 2023) · Contabilidade Estruturada, Aula 14 (Fiscal parte 3); POP\_EMISSAO\_DE\_PARCELAMENTO\_PGFN.pdf (mesma versão de 2023) · POP do Fiscal que já estava no Notion (Time → POPs → Fiscal)

---

### Passo a passo

1. Entrar no link [https://cav.receita.fazenda.gov.br/autenticacao/login](https://cav.receita.fazenda.gov.br/autenticacao/login)
2. Clicar em **Entrar com** [**gov.br**](http://gov.br); em outras opções de identificação, selecionar **Seu certificado digital** e, em seguida, escolher o certificado do escritório (no documento, o da Soluconte).
   - Na janela **Selecionar um certificado**, a lista mostra Assunto, Emissor e Série; escolher o certificado e clicar em **OK**.
3. Clicar em **Alterar perfil de acesso**, digitar o CNPJ da empresa em **Procurador de pessoa jurídica – CNPJ** e clicar em **Alterar**.
   - O botão fica no alto da tela, à direita. A janela também tem o campo **Procurador de pessoa física – CPF**.
4. Seguir o caminho **Dívida Ativa da União** → **Pagamento e Parcelamento** → **Parcelamento Dívida Ativa da União**.
5. Na nova página, que abre automaticamente, clicar em **Ciente**.
   - O aviso "Atenção!" recomenda fazer o login com certificado digital e ativar a opção "Habilitar acesso somente com certificado digital" em Minha Conta → Segurança da Conta.
6. Clicar em **Negociar Dívida**.
7. Em **Acesso ao Sistema de Negociações - Parcelamento ou Acordo de Transação**, clicar em **Acessar (novo)**.
   - A tela avisa o horário de funcionamento do sistema de negociações (no print, de segunda a sexta-feira, exceto feriados nacionais, das 8h às 21h, horário de Brasília).
8. Clicar em **Consultar** → **Continuar**.
9. Na tela de **Negociações Solicitadas**, clicar em **Emissão de Documento** → **Documento de arrecadação**.
10. Selecionar a negociação que estiver como **Deferida** na coluna **Situação da Conta** e clicar em **Documento de Arrecadação**.
11. Selecionar a impressora do mês vigente (ícone na coluna **Emissão** da prestação); o documento aparece para ser salvo.
12. Criar a pasta e salvar o arquivo como "PARC.MEI competência que está tirando e nome do cliente". Exemplo: PARC.SIMPLES NACIONAL 062025 NOME DO CLIENTE.
13. Salvar o arquivo na pasta Fiscal → Parcelamentos → Ano vigente → Competência vigente → MEI. \[A VALIDAR: o nome do arquivo e a pasta citam MEI e o exemplo cita Simples Nacional, num POP de parcelamento da PGFN\]

> **Critério de conclusão:** a guia da parcela do mês vigente foi emitida e salva na pasta de parcelamentos do ano e da competência vigentes.

### Versão em PDF

O PDF abaixo é a versão de 2023: entra pelo e-CAC com [Gov.br](http://Gov.br) nível Ouro, altera o perfil em "Responsável Legal do CNPJ perante a RFB" e usa o link Parcelamento Simplificado não Previdenciário; depois segue Negociar Dívida → Acessar → Documento de arrecadação → parcelamento → emissão da guia.

(anexo no Notion)

> **Controle:** Revisar: nome e pasta do arquivo citam MEI · dados reais tarjados no PDF · Aula 14 (Fiscal parte 3)
