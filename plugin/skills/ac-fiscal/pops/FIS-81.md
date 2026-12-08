---
codigo: FIS-81
titulo: "POP | Consulta de CNAE no Econet"
departamento: Fiscal
skill_executora: ac-fiscal
nivel: E3
onda: 3
fonte_notion: 35f5eecff008820ea7cd01ec753af9f4
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "sempre que precisar conferir a tributação de um CNAE no Simples Nacional e se ele é sujeito ao Fator R"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: [simples]
    condicoes: []
  entradas:
    - documento: "código CNAE ou descrição da atividade do cliente"
      origem: escritorio
      formato: "cadastro do cliente (JSON)"
      obrigatorio: true
      muda_resultado: true
    - documento: "regime do cliente (Simples)"
      origem: escritorio
      formato: "cadastro do cliente (JSON)"
      obrigatorio: true
      muda_resultado: false
    - documento: "contrato social para conferir se o CNAE consta"
      origem: cliente
      formato: PDF
      obrigatorio: false
      muda_resultado: true
    - documento: "contadora logada na Econet com o acesso do escritório"
      origem: contadora
      formato: "sessão aberta pela contadora"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "o CNAE consta no contrato social e no cartão CNPJ?"
    - "a atividade é de prestação de serviço ou de comércio?"
    - "o cliente tem mais de um CNAE?"
  pare_se:
    - "o CNAE não aparece no simulador"
    - "o resultado depende de condição que a contadora precisa confirmar (anexo ou Fator R, na dúvida de enquadramento)"
    - "a Econet pedir captcha ou login (a contadora entra)"
    - "o CNAE é impeditivo do Simples"
    - "a tela da consulta da Econet não é a descrita na receita (conferir na primeira execução)"
  fontes:
    - id: "fiscal:FIS-KB-001"
      sustenta: "LC 123/2006: regras do Simples Nacional e do MEI que este POP aplica"
      vigencia: "compilada, em vigor"
    - id: "fiscal:FIS-KB-002"
      sustenta: "Resolução CGSN 140/2018: regulamento do Simples Nacional (apuração, declaração, parcelamento)"
      vigencia: multivigente
    - id: "fiscal:FIS-KB-015"
      sustenta: "CNAE oficial do IBGE (seções, classes e subclasses) para conferir o código e a descrição"
    - id: "fiscal:FIS-KB-023"
      sustenta: "Resolução CGSN 140/2018, Anexos VI e VII: CNAE impeditivos e ambíguos no Simples"
    - id: "contabil:ctb-149"
      sustenta: "Econet Editora: ferramenta paga que a contadora consulta logada; só referência, sem copiar o texto"
      observacao: "fonte paga: entra só por id e link"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica (consulta; o Fator r do cliente é calculado no FIS-32 com o fator_r.py)"
  meio:
    tipo: receita_portal
    caminho: "portais/econet-cnae.md"
  preparo:
    - item: navegador
      para: "abrir a consulta de CNAE do Simples na Econet no navegador da contadora"
    - item: login_portal
      para: "entrar na Econet com o usuário do escritório e deixar a consulta aberta"
    - item: pasta_escritorio
      para: "guardar a ficha de consulta do CNAE em Clientes/<cliente>/<AAAA-MM>/FIS-81/"
    - item: cadastro_cliente
      para: "ler os CNAE do cliente (principal e secundários) e os anexos"
    - item: dado
      para: "contrato social para conferir se o CNAE consta"
      como_obter: "pasta do cliente ou a última alteração registrada na Junta"
      obrigatorio: false
  entrega: "ficha de consulta do CNAE pronta para a contadora: CNAE, descrição, anexo, se é sujeito ao Fator R, fundamento legal e a regra do Fator R (28% ou mais para o Anexo III), conferida; a decisão de enquadramento fica com a contadora"
  ato_externo: false
  gate_humano: "a contadora confere a ficha de consulta; a decisão de enquadramento é dela"
  evidencia:
    - "print ou texto da tela da Econet salvo na pasta do cliente com o CNAE e a data da consulta"
  reverificar_em: null
  casos_de_borda:
    - "CNAE com tributação em mais de um anexo"
    - "atividade que pode ser Anexo III ou V pelo Fator R"
    - "CNAE impeditivo do Simples"
    - "empresa com várias atividades"
    - "mudança de CNAE no cadastro"
  caso_teste: "evaluations/casos/FIS-81.md"
  passa_para: "FIS-32 (fechamento com Fator R) e FIS-36 (apuração do Simples com movimento)"
  executora: ac-fiscal
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, gate_humano, evidencia, casos_de_borda, caso_teste, passa_para]
---

# FIS-81 · POP | Consulta de CNAE no Econet

> **Como a IA ajuda neste POP:** a IA lê os CNAE do cadastro, consulta cada um na Econet pelo navegador da contadora depois do login dela, confere no IBGE e nos Anexos VI e VII se o CNAE é impeditivo e preenche a ficha com anexo, Fator r e fundamento. Para em captcha ou login; a Econet é fonte paga, só consulta; o enquadramento é decisão da contadora.

## Passo a passo (texto do POP da Day)

> **Objetivo:** consultar no simulador do Simples Nacional da Econet como um CNAE é tributado e se a atividade é sujeita ao Fator R.

### Informações do processo

- **Processo:** consulta de CNAE no Econet
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Por demanda
- **Quando usar:** sempre que precisar conferir a tributação de um CNAE no Simples Nacional e se ele é sujeito ao Fator R
- **Sistemas e portais:** Econet Editora (acesso com código e senha do escritório)
- **Fonte:** PDF - POP MANUAL CONSULTAR CNAE NO ECONET.pdf · Contabilidade Estruturada, Aula 13 (Fiscal parte 2)

---

### Passo a passo

1. Acessar o link [http://www.econeteditora.com.br/](http://www.econeteditora.com.br/)
2. Colocar os seus dados de acesso.
   - No quadro **Autenticação**, preencher **Código** e **Senha**, marcar **Não sou um robô** e clicar em **LOGIN**.
3. Clicar em **Federal** → **Simples Nacional**.
   - **Federal** fica no menu **Em destaque**, à esquerda; **Simples Nacional** aparece na lista que abre ao lado.
4. Clicar em **Simulador de Cálculos**.
   - O botão fica na página **Simples Nacional - Âmbito Federal e Conceitos Gerais**.
5. Colocar o CNAE que deseja consultar.
   - Na tela **Simples Nacional - Simulador de apuração**, digitar no campo "Indique o CNAE ou a atividade de sua empresa" e escolher a atividade na lista (colunas CNAE e Descrição).
6. Verificar se a atividade é sujeita ao Fator R.
   - No exemplo do print, o resultado diz: "Prestação de Serviço - A tributação será determinada pelo Anexo V, sujeito ao Fator 'r'. A atividade será tributada pelo Anexo III quando o Fator 'r' for igual ou superior a 28%", com a tabela Anexo (V) e Fundamento Legal (§ 5º-I e § 5º-J do artigo 18 da Lei Complementar nº 123/2006).

> **Critério de conclusão:** o CNAE foi consultado e ficou verificado se a atividade é sujeita ao Fator R.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · Aula 13 (Fiscal parte 2)
