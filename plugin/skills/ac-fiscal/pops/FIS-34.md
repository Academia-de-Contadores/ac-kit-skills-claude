---
codigo: FIS-34
titulo: "POP | Geração do DAM em Curitiba"
departamento: Fiscal
skill_executora: ac-portais-governo
nivel: E3
onda: 1
fonte_notion: 6c25eecff00882de818001230e95ad5f
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "quando for emitir o DAM do ISS das NFS-e de um cliente de Curitiba fora do Simples, escolhendo o mês de competência"
  aplica_a:
    periodicidade: mensal
    meses: []
    dia_limite: null
    regimes: [presumido, real, imune_isenta]
    condicoes: [emite_nfse]
  entradas:
    - documento: "competência do ISS"
      origem: contadora
      formato: "AAAA-MM"
      obrigatorio: true
      muda_resultado: true
    - documento: "CNPJ, inscrição municipal e regime do cliente"
      origem: escritorio
      formato: "cadastro do cliente (cliente.json)"
      obrigatorio: true
      muda_resultado: true
    - documento: "planilha das NFS-e do mês (número, data, valor, alíquota, ISS, retenção, situação)"
      origem: sistema
      formato: "CSV no modelo modelos/FIS-34-notas-do-mes.exemplo.csv, a partir do XML ou do relatório do ISS"
      obrigatorio: true
      muda_resultado: true
    - documento: "contadora logada no sistema do ISS com o acesso da empresa"
      origem: contadora
      formato: "sessão no navegador da contadora"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "qual o mês de competência?"
    - "o cliente emitiu NFS-e no mês?"
    - "há notas com ISS retido pelo tomador (ficam fora do DAM do prestador)?"
    - "o mês já foi pago?"
  pare_se:
    - "o cliente é do Simples ou MEI (o ISS vai no DAS; não emitir DAM à parte)"
    - "conferir_dam_iss.py devolver pendência: valor do DAM diferente do ISS das notas, ISS da nota que não bate com valor x alíquota, nota fora da competência"
    - "existir nota cancelada ou substituída no mês"
    - "o sistema pedir captcha, login de novo ou tiver tela diferente da receita (a contadora entra)"
    - "o mês já foi pago"
  fontes:
    - id: "fiscal:FIS-KB-001"
      sustenta: "LC 123/2006, art. 13, VIII: o ISS do optante pelo Simples é recolhido no DAS (por isso cliente do Simples não leva DAM)"
      observacao: "compilada da base; artigo não relido nesta frente"
    - id: "fiscal:FIS-KB-010"
      sustenta: "Curitiba: índice da legislação tributária do ISS e da NFS-e (onde buscar a regra municipal do DAM)"
    - id: "fiscal:FIS-KB-021"
      sustenta: "Curitiba: Código Tributário Municipal (LC 40/2001), base do ISS do município"
      vigencia: "PDF de 2019; conferir alterações posteriores na base de atos"
    - id: "fiscal:FIS-KB-053"
      sustenta: "Curitiba: manuais e orientações do sistema do ISS (telas do DAM)"
      observacao: "não aberto na base; telas conferidas pelo POP da Day"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/conferir_dam_iss.py"
    dados: []
    descricao: "conferir_dam_iss.py soma o ISS das notas normais sem retenção, confere cada nota (valor x alíquota = ISS), separa o ISS retido pelo tomador, compara com o valor do DAM da tela e para no Simples e no MEI"
  meio:
    tipo: receita_portal
    caminho: "portais/fis-34-dam-curitiba.md"
  preparo:
    - item: navegador
      para: "pesquisar e imprimir o DAM NFS-e no sistema do ISS de Curitiba pelo navegador da contadora"
    - item: login_portal
      para: "entrar no sistema do ISS com o acesso da empresa (usuário, senha e caracteres) e deixar a sessão aberta"
    - item: pasta_escritorio
      para: "guardar o DAM e a conferência em Clientes/<cliente>/<AAAA-MM>/FIS-34/"
    - item: pasta_downloads
      para: "pegar o PDF do DAM impresso pelo navegador"
    - item: cadastro_cliente
      para: "pegar CNPJ, inscrição municipal e regime (Simples e MEI param aqui)"
    - item: dado
      para: "notas do mês com valor, alíquota, ISS e retenção"
      modelo: "modelos/FIS-34-notas-do-mes.exemplo.csv"
  entrega: "DAM NFS-e do mês em PDF e conferencia-dam.json (notas, ISS do DAM, ISS retido pelo tomador, valor da tela), prontos para a contadora; o envio ao cliente e o pagamento só depois do ok"
  ato_externo: true
  gate_humano: "a contadora vê cliente, competência, valor da tela e valor do script e dá o ok antes de imprimir; envio ao cliente e pagamento pedem novo ok"
  evidencia:
    - "PDF do DAM com a competência no nome e conferencia-dam.json no pacote"
  reverificar_em: null
  casos_de_borda:
    - "mês sem NFS-e (sem DAM)"
    - "nota com ISS retido pelo tomador"
    - "DAM em atraso"
    - "empresa com mais de uma inscrição municipal"
    - "nota cancelada depois de emitido o DAM"
  caso_teste: "evaluations/casos/FIS-34.md"
  passa_para: "controle de pagamentos do cliente e apuração do mês; cliente do Simples vai para o FIS-36"
  executora: ac-portais-governo
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, ato_externo, evidencia, casos_de_borda, passa_para]
---

# FIS-34 · POP | Geração do DAM em Curitiba

> **Como a IA ajuda neste POP:** a IA confere as notas do mês com `conferir_dam_iss.py` (regime, notas sem retenção, ISS de cada nota e valor do DAM). No Simples e no MEI o ISS vai no DAS e não se emite DAM. Depois do ok da contadora, a IA guia a emissão no portal de Curitiba pelo navegador dela (receita `portais/fis-34-dam-curitiba.md` da ac-portais-governo); login e senha são dela.

## Passo a passo (texto do POP da Day)

> **Objetivo:** gerar e imprimir o DAM das notas fiscais de serviço (NFS-e) de uma empresa no sistema de ISS da Prefeitura de Curitiba, pelo mês de competência.

### Informações do processo

- **Processo:** geração do DAM das NFS-e no sistema de ISS de Curitiba
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Mensal
- **Quando usar:** quando for emitir o DAM do ISS das NFS-e de um cliente de Curitiba, escolhendo o mês de competência
- **Sistemas e portais:** sistema de ISS da Prefeitura de Curitiba (acesso da empresa)
- **Fonte:** PDF - POP COMO GERAR DAM.pdf · Contabilidade Estruturada, Aula 13 (Fiscal parte 2)

---

### Passo a passo

1. Acessar o link [https://www.curitiba.pr.gov.br/servicos/iss-curitiba-acesso-ao-sistema-emissao-da-nota-curitibana-nfs-e/601](https://www.curitiba.pr.gov.br/servicos/iss-curitiba-acesso-ao-sistema-emissao-da-nota-curitibana-nfs-e/601)
2. Entrar com o acesso da empresa para a qual será emitido o DAM.
   - No quadro **Acesso ao Sistema**, preencher **Usuário** e **Senha**, digitar os caracteres de validação mostrados ao lado e clicar em **Entrar**.
3. Clicar em **Emissão DAM's** → **DAM NFS-e**.
   - A aba **Emissão DAM's** fica ao lado de Contribuinte, Arquivos, Declarações e AIDF's NF. O link **DAM NFS-e** está no bloco **Emissão** (as outras opções são DAM's normal, DAM NFS-e - Retenção Fonte, DAM estimativa e DAM avulso).
4. Escolher o mês de competência.
   - Na tela **Emissão DAM Nota Fiscal de Serviços Eletrônica (NFS-e)**, escolher o **Ano** e o **Mês**.
5. Clicar em **Pesquisar** → **Imprimir**.

> **Critério de conclusão:** o DAM do mês de competência foi pesquisado e impresso.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · Aula 13 (Fiscal parte 2)
