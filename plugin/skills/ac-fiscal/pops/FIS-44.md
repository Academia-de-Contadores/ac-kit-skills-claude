---
codigo: FIS-44
titulo: "POP | Geração do CSC da NFC-e na Receita Estadual do PR"
departamento: Fiscal
skill_executora: ac-portais-governo
nivel: E3
onda: 3
fonte_notion: d835eecff00882d0985d8166ec28ba50
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "quando o sistema emissor de NFC-e da empresa pedir o CSC e o Id Token"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: []
    condicoes: [emite_nfce]
  entradas:
    - documento: "pedido do CSC (CNPJ base, ambiente, sistema emissor, emissor autorizado, CSC válidos hoje)"
      origem: contadora
      formato: "CSV no modelo modelos/FIS-44-pedido-csc.exemplo.csv"
      obrigatorio: true
      muda_resultado: true
    - documento: "CNPJ do cliente e sistema emissor da NFC-e"
      origem: escritorio
      formato: "cadastro do cliente (cliente.json)"
      obrigatorio: true
      muda_resultado: false
    - documento: "contadora logada no Receita/PR com cadastro ativo"
      origem: contadora
      formato: "sessão no navegador da contadora"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "o ambiente é produção ou homologação?"
    - "o emissor já está autorizado para NFC-e (modelo 65)?"
    - "já existem 2 CSC válidos?"
  pare_se:
    - "a empresa já tem 2 CSC válidos (a contadora decide qual revogar)"
    - "o emissor ainda não tem autorização de uso para NFC-e em produção"
    - "o cadastro no Receita/PR não existe (FIS-42)"
    - "alguém pedir o CSC por e-mail ou chat"
    - "a tela estiver diferente da receita"
  fontes:
    - id: "fiscal:FIS-KB-131"
      sustenta: "portal de documentos fiscais eletrônicos do PR (NFC-e): onde fica o serviço do CSC"
      observacao: "não aberto na base; a tela do CSC vem do POP da Day"
    - id: "fiscal:FIS-KB-048"
      sustenta: "RICMS/PR: regras do ICMS e dos documentos fiscais no Paraná"
      observacao: "LACUNA DE FONTE OFICIAL: a NPF 101/2014, citada na tela do CSC, não está na base"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica: sem conta; a IA confere a tabela de CSC e registra o Id Token com o CSC tarjado"
  meio:
    tipo: receita_portal
    caminho: "portais/fis-44-csc-nfce-pr.md"
  preparo:
    - item: navegador
      para: "abrir DF-e > NFC-e > CSC > Controle no Receita/PR pelo navegador da contadora"
    - item: login_portal
      para: "entrar no Receita/PR com o acesso do escritório ou do sócio e deixar a sessão aberta"
    - item: pasta_escritorio
      para: "guardar o registro do Id Token (CSC tarjado) em Clientes/<cliente>/FIS-44/"
    - item: cadastro_cliente
      para: "pegar o CNPJ base e o sistema emissor da NFC-e"
    - item: dado
      para: "ambiente, emissor e quantos CSC válidos existem"
      modelo: "modelos/FIS-44-pedido-csc.exemplo.csv"
  entrega: "registro com CNPJ base, ambiente, Id Token, situação e data, com o CSC tarjado, e instrução do campo do emissor em que cada valor entra; a solicitação no portal e o cadastro no emissor só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora confere ambiente, CNPJ e CSC ativos e dá o ok antes de Solicitar; ela mesma copia o CSC para o emissor"
  evidencia:
    - "registro do Id Token e da situação (CSC tarjado) e confirmação de que o emissor aceitou os códigos"
  reverificar_em: null
  casos_de_borda:
    - "revogação de CSC"
    - "mais de um estabelecimento no estado"
    - "troca de sistema emissor"
    - "CSC de homologação usado por engano em produção"
    - "sócio sem acesso ao portal"
  caso_teste: "evaluations/casos/FIS-44.md"
  passa_para: "emissão de NFC-e do cliente e FIS-42, se faltar cadastro no Receita/PR"
  executora: ac-portais-governo
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, meio, preparo, entrega, ato_externo, evidencia, casos_de_borda, passa_para]
---

# FIS-44 · POP | Geração do CSC da NFC-e na Receita Estadual do PR

> **Como a IA ajuda neste POP:** a IA confere o pedido do CSC e guia a contadora no Receita/PR pela receita `portais/fis-44-csc-nfce-pr.md` da ac-portais-governo. O CSC é segredo do cliente: a IA não lê nem guarda o código; registra só o identificador e a data.

## Passo a passo (texto do POP da Day)

> **Objetivo:** gerar na Receita/PR o código CSC e o Id Token que precisam ser informados no sistema emissor de nota (NFC-e).

### Informações do processo

- **Processo:** Geração do CSC (Código de Segurança do Contribuinte) da NFC-e na Receita Estadual do PR
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Por demanda
- **Quando usar:** quando o sistema emissor de NFC-e da empresa pedir o CSC e o Id Token
- **Sistemas e portais:** Receita/PR (Receita Estadual do PR) e o sistema emissor de nota da empresa
- **Fonte:** POP\_GERAR\_CSC\_RECEITA\_PR.pdf · POP do Fiscal que já estava no Notion (Time → POPs → Fiscal)

---

### Passo a passo

1. Acessar o link: [https://receita.pr.gov.br/](https://receita.pr.gov.br/)
2. No canto esquerdo, clicar em **DF-e** → **NFC-e** → **CSC** → **Controle**.
3. Em **Ambiente**, marcar a opção **Produção**, preencher o **CNPJ** da empresa e clicar em **Solicitar**.
4. Informar no seu sistema emissor de nota o código **CSC** e o **Id Token** que aparecem na tabela.
   - A tabela mostra **Base CNPJ**, **CSC**, **Id Token**, **Situação** (no print, Ativo) e o CPF e a data de ativação e de revogação. O botão **Revogar** fica acima da tabela.

---

### Pontos de atenção

Orientações que a própria tela da Receita/PR mostra (print de 2023):

- O CSC (Código de Segurança do Contribuinte) é um código de segurança alfanumérico de conhecimento apenas da SEFA/PR e do contribuinte (sócio).
- Nesse serviço, o contribuinte (sócio) pode solicitar, revogar e consultar o CSC da sua empresa (CNPJ base, 8 dígitos).
- A empresa pode ter até 2 CSC válidos no Estado, que podem ser usados por todos os estabelecimentos paranaenses (CNPJ de 14 dígitos).
- Se a empresa precisar de um terceiro CSC, terá de indicar antes qual dos dois CSC válidos quer revogar.
- Ambiente de Produção: emissão de NFC-e com validade jurídica. Ambiente de Homologação: testes de emissão de NFC-e.
- No ambiente de Produção, o CSC é fornecido após a autorização de uso para o sistema emissor de documento fiscal modelo 65 (NFC-e), conforme previsto na NPF 101/2014.

> **Critério de conclusão:** o CSC e o Id Token gerados estão informados no sistema emissor de nota.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · dados reais tarjados no PDF · POP do Fiscal que já estava no Notion
