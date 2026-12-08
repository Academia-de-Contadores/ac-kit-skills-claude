---
codigo: FIS-42
titulo: "POP | Cadastro na Receita Estadual do PR"
departamento: Fiscal
skill_executora: ac-portais-governo
nivel: E3
onda: 3
fonte_notion: ecb5eecff00882a4b994012421915509
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "quando for preciso ter acesso ao sistema Receita/PR para a empresa (sócio ou contadora como usuário)"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: []
    condicoes: [contribuinte_icms]
  entradas:
    - documento: "solicitação de acesso (CNPJ, nome, CPF e e-mail do solicitante, se tem e-CPF)"
      origem: contadora
      formato: "CSV no modelo modelos/FIS-42-solicitacao-acesso.exemplo.csv"
      obrigatorio: true
      muda_resultado: true
    - documento: "CNPJ, inscrição estadual e sócios do cliente"
      origem: escritorio
      formato: "cadastro do cliente (cliente.json)"
      obrigatorio: true
      muda_resultado: true
    - documento: "e-CPF do solicitante instalado no computador, se houver"
      origem: cliente
      formato: "certificado usado por ele na hora (nunca enviar arquivo ou senha)"
      obrigatorio: false
      muda_resultado: true
  entrevista:
    - "o solicitante tem e-CPF?"
    - "quem vai ser o usuário no Receita/PR (sócio ou contadora)?"
    - "já existe cadastro anterior?"
  pare_se:
    - "o solicitante não tem e-CPF (fluxo de papel: firma reconhecida e postagem em até 30 dias; avisar a contadora)"
    - "os dados do formulário não batem com o cadastro"
    - "o sócio que precisa assinar não está disponível"
    - "a tela pedir senha, captcha ou estiver diferente da receita"
  fontes:
    - id: "societario:PR-35"
      sustenta: "Receita Estadual do PR: cadastro de contribuintes do ICMS e cadastro eletrônico (a empresa que o acesso vincula)"
    - id: "fiscal:FIS-KB-048"
      sustenta: "RICMS/PR (Decreto 7.871/2017): regras do cadastro de contribuintes do ICMS no Paraná"
      observacao: "LACUNA DE FONTE OFICIAL: o termo de adesão ao Receita/PR, o prazo de 30 dias e o endereço de envio não estão na base; vêm do POP e da tela"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica: sem conta; a IA confere o formulário com o cadastro"
  meio:
    tipo: receita_portal
    caminho: "portais/fis-42-cadastro-receita-pr.md"
  preparo:
    - item: navegador
      para: "preencher o formulário de solicitação do Receita/PR no navegador da contadora"
    - item: certificado_login
      para: "o solicitante assina o termo de adesão com o e-CPF dele, selecionado e com a senha digitada por ele"
    - item: pasta_escritorio
      para: "guardar o termo e a homologação em Clientes/<cliente>/FIS-42/"
    - item: pasta_downloads
      para: "pegar o PDF do termo de adesão"
    - item: cadastro_cliente
      para: "conferir CNPJ, inscrição estadual e se o solicitante é sócio"
    - item: dado
      para: "dados do solicitante e se ele tem e-CPF"
      modelo: "modelos/FIS-42-solicitacao-acesso.exemplo.csv"
  entrega: "formulário de solicitação preenchido e conferido, termo de adesão pronto para assinar e, sem e-CPF, lista de passos para o envio (firma, postagem em até 30 dias); a assinatura e o envio só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora confere o formulário antes de enviar e decide quem assina o termo"
  evidencia:
    - "termo de adesão e tela ou e-mail de homologação salvos na pasta do cliente com a data"
  reverificar_em: null
  casos_de_borda:
    - "e-CPF vencido"
    - "termo enviado fora do prazo de 30 dias"
    - "sócio que mora fora de Curitiba"
    - "troca de responsável pelo acesso"
    - "empresa com mais de um estabelecimento"
  caso_teste: "evaluations/casos/FIS-42.md"
  passa_para: "FIS-44 (CSC da NFC-e) e demais POPs que usam o Receita/PR"
  executora: ac-portais-governo
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, meio, preparo, entrega, ato_externo, evidencia, casos_de_borda, passa_para]
---

# FIS-42 · POP | Cadastro na Receita Estadual do PR

> **Como a IA ajuda neste POP:** a IA monta a solicitação de acesso a partir do modelo e guia a contadora no portal da Receita Estadual do PR pela receita `portais/fis-42-cadastro-receita-pr.md` da ac-portais-governo, com o certificado e o login dela. Nada é enviado sem o ok da contadora.

## Passo a passo (texto do POP da Day)

> **Objetivo:** solicitar o cadastro de acesso ao sistema Receita/PR e homologá-lo com o Termo de Adesão, assinado digitalmente com o e-CPF ou com firma reconhecida em cartório.

### Informações do processo

- **Processo:** Cadastro de usuário no sistema Receita/PR (Receita Estadual do PR)
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Entrada de cliente
- **Quando usar:** quando for preciso ter acesso ao sistema Receita/PR
- **Sistemas e portais:** Receita/PR (Receita Estadual do PR) e certificado digital e-CPF, quando houver
- **Fonte:** POP\_CADASTRO\_RECEITA\_PR.pdf · POP do Fiscal que já estava no Notion (Time → POPs → Fiscal)

---

### Passo a passo

1. Acessar o link para preencher o formulário: [https://www.receita.pr.gov.br/receitapr/solicitacao\_cadastros](https://www.receita.pr.gov.br/receitapr/solicitacao_cadastros)
2. Confirmar os dados. O sistema fornece o **Termo de Adesão** aos serviços do sistema Receita/PR, que precisa ser assinado.
3. Assinar com assinatura digital, pelo e-CPF: neste caso a homologação é automática, não é preciso encaminhar o Termo de Adesão para a Receita Estadual e o acesso ao sistema fica liberado imediatamente.
4. No fim da página do termo de adesão, clicar em **Assinar Digitalmente** (a tela também tem os botões **Imprimir Termo** e **Cancelar Solicitação**).
5. Assinando digitalmente, a homologação ao sistema já é efetivada.
6. Caso não possua certificado digital e-CPF, seguir para o próximo passo.
7. Imprimir o termo (botão **Imprimir Termo**), assinar e reconhecer firma em cartório.
8. Enviar o termo para o local indicado no item 4 do termo em até 30 dias da data da solicitação. O custo de envio da documentação é pago pelo solicitante, que escolhe a forma de postagem.
9. Aguardar o comunicado por e-mail: a inclusão do usuário no Receita/PR fica condicionada à homologação pela Coordenação da Receita do Estado.
10. Enviar para: 1ª DRR – Delegacia Regional da Receita / IRA – Inspetoria Regional de Arrecadação / Rua Lourenço Pinto, 50 / 80010-160 – Curitiba – PR.

---

### Pontos de atenção

- Sem e-CPF, o termo com firma reconhecida tem de ser enviado em até 30 dias da data da solicitação; o custo do envio é do solicitante.
- Sem e-CPF, o acesso só é liberado depois da homologação pela Coordenação da Receita do Estado, com aviso por e-mail.

> **Critério de conclusão:** o cadastro está concluído quando a homologação é efetivada: na hora, com a assinatura digital pelo e-CPF, ou depois do comunicado por e-mail da Receita, no caso do termo impresso e enviado.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · POP do Fiscal que já estava no Notion
