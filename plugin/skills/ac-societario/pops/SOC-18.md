---
codigo: SOC-18
titulo: "POP | Autorização de acesso do escritório na Receita Federal (antiga procuração do e-CAC)"
departamento: Societário
skill_executora: ac-societario
nivel: E1
onda: 3
fonte_notion: 2345eecf-f008-82c6-9d82-019844a8dbfc
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "Na entrada do cliente, quando o escritório precisa da autorização de acesso aos serviços digitais da Receita Federal (antiga procuração eletrônica do e-CAC)"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "CNPJ e razão social do cliente"
      origem: escritorio
      formato: "cadastro do cliente (cliente.json) e cartão CNPJ"
      obrigatorio: true
      muda_resultado: false
    - documento: "titular que vai conceder a autorização (sócio administrador ou representante legal) e o nível da conta gov.br dele"
      origem: cliente
      formato: "nome, CPF e nível prata ou ouro"
      obrigatorio: true
      muda_resultado: true
    - documento: "CPF ou CNPJ do representante digital que vai receber a autorização (contadora ou escritório)"
      origem: escritorio
      formato: texto
      obrigatorio: true
      muda_resultado: false
    - documento: "serviços e prazo da autorização, definidos pela contadora"
      origem: contadora
      formato: "lista de serviços e data final (até 5 anos)"
      obrigatorio: true
      muda_resultado: true
    - documento: "contrato de prestação de serviços assinado"
      origem: escritorio
      formato: pdf
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "o titular (sócio administrador) concede pelo gov.br dele e quem do escritório valida?"
    - "o cliente tem gov.br com nível suficiente ou certificado digital?"
    - "é primeira autorização, renovação ou troca de contador?"
    - "quais serviços e por quanto tempo?"
  pare_se:
    - "alguém pede para a IA cadastrar, validar, alterar ou cancelar autorização no Portal de Serviços ou no e-CAC (IN RFB 2.320/2026, art. 13: a IA só orienta)"
    - "cliente sem gov.br prata ou ouro e sem decisão da contadora sobre a procuração digital (art. 7º, II, e arts. 8º e 9º)"
    - "CNPJ do cliente em situação que impede o uso da autorização (art. 14)"
    - "pedido de substabelecer a autorização (vedado, art. 8º, § 3º)"
    - "serviços ou prazo não definidos pela contadora"
  fontes:
    - id: "comum:RFB-28"
      sustenta: "autorização de acesso no Portal de Serviços (art. 6º, parágrafo único), serviços exatos e prazo de até 5 anos (art. 7º, § 1º), validação pelo representante em 30 dias (art. 7º, § 2º), procuração digital para quem não tem prata ou ouro (arts. 7º, II, 8º e 9º), emissão e cancelamento só pela internet (art. 12), automação vedada (art. 13) e situações do CNPJ que impedem o uso (art. 14)"
      vigencia: "IN RFB 2.320/2026, DOU 09/04/2026"
    - id: "comum:RFB-29"
      sustenta: "Guia do Usuário das Autorizações de Acesso: troca do nome procuração eletrônica por autorização de acesso e caminho da procuração digital"
      vigencia: "serviço gov.br modificado em 12/11/2026"
      observacao: "CC BY-ND: citado por id e link, sem copiar o texto"
    - id: "softwares:ECAC-06"
      sustenta: "Termo de Uso da RFB, itens 7.2.2 e 7.2.3: sem robô e sem contornar a autenticação ou a procuração digital"
      vigencia: "atualizado em 11/06/2026"
      observacao: "CC BY-ND: citado por id e link"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: checklist
    caminho: "checklists/SOC-18.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar o checklist, a orientação ao cliente e o comprovante da autorização em Clientes/<cliente>/<AAAA-MM>/SOC-18/"
    - item: cadastro_cliente
      para: "saber CNPJ, razão social e quem é o sócio administrador"
    - item: dado
      para: "autorização a pedir: titular, nível da conta gov.br dele, representante, serviços e prazo definidos pela contadora"
      modelo: "modelos/autorizacao-acesso.exemplo.csv"
  entrega: "checklist preenchido e mensagem pronta ao cliente com o representante, os serviços e o prazo para ele conceder a autorização de acesso no Portal de Serviços pela conta gov.br dele, mais o lembrete para a contadora validar em até 30 dias; quem clica é o cliente e a contadora, e o envio da mensagem só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "comprovante da autorização ativa, com serviços e vigência, salvo pela contadora na pasta do cliente"
    - "mensagem aprovada, data do envio e data da validação pela contadora, no pacote"
  reverificar_em: "2027-05-31"
  casos_de_borda:
    - "cliente MEI sem certificado digital (concede pelo gov.br prata ou ouro)"
    - "autorização antiga ainda vigente de outro contador (o cliente cancela, art. 12)"
    - "cliente pessoa física"
    - "representante legal diferente do sócio"
    - "autorização vencida"
    - "titular sem gov.br prata ou ouro (procuração digital com documentos e entrega em 30 dias)"
  caso_teste: "evaluations/casos/SOC-18.md"
  passa_para: "SOC-19 (Acessórias) e, na transferência, SOC-24 (fluxo de entrada) e a rotina da ac-fiscal"
  executora: ac-societario
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, meio, preparo, entrega, evidencia, reverificar_em, casos_de_borda, caso_teste, passa_para, executora]
---

# SOC-18 · POP | Autorização de acesso do escritório na Receita Federal (antiga procuração do e-CAC)

> **Atualização de legislação (30/11/2026, texto revisto em 10/12/2026):** A IN RFB 2.320/2026 (`comum:RFB-28`) trocou a procuração do e-CAC pela **autorização de acesso**, concedida pelo cliente no Portal de Serviços da Receita e validada pela contadora em até 30 dias, com os serviços escolhidos (não "todos") e prazo de até 5 anos. O art. 13 proíbe automatizar essa autorização. O passo a passo abaixo foi ajustado a essa regra.

> **Como a IA ajuda neste POP:** prepara o checklist `checklists/SOC-18.md` e a mensagem ao cliente com o representante, os serviços e o prazo da autorização de acesso. Não abre o Portal de Serviços nem o e-CAC: a IN RFB 2.320/2026, art. 13, proíbe automação de navegador nas autorizações de acesso. Quem concede é o cliente, pela conta gov.br dele; quem valida em até 30 dias é a contadora, no navegador dela. Por isso o POP passou de E3 para E1 (30/11/2026).

## Passo a passo (texto do POP da Day)

> **Objetivo:** fazer o cliente conceder ao escritório a autorização de acesso no Portal de Serviços da Receita Federal, com os serviços e o prazo (até 5 anos) definidos pela contadora, e a contadora validar a autorização.

**Processo:** Autorização de acesso na Receita Federal (antiga procuração do e-CAC)
**Departamento:** Legalização
**Tipo:** POP (passo a passo) · **Recorrência:** Entrada de cliente
**Quando usar:** na entrada do cliente, quando o escritório precisa da autorização de acesso aos serviços da Receita Federal
**Sistemas e portais:** Portal de Serviços da Receita Federal (https://servicos.receitafederal.gov.br) e [Gov.br](http://Gov.br) prata ou ouro
**Fonte:** PDF - POP PROCURAÇÃO.pdf · Contabilidade Estruturada, Aula 10 (Societário); cópia na Aula 16 (Legalização e mapeamento)

---

### Passo a passo

1. Mandar ao cliente (titular ou sócio administrador) a mensagem do checklist com o CPF ou CNPJ do escritório, os serviços e o prazo definidos pela contadora.
2. O cliente entra no Portal de Serviços da Receita (https://servicos.receitafederal.gov.br) com a conta gov.br dele, nível prata ou ouro.
3. O cliente concede a autorização de acesso para o escritório (representante digital).
   - Pessoa Física ou Pessoa Jurídica e o CPF ou o CNPJ de quem recebe.
   - Marcar os serviços que a contadora definiu (a autorização precisa dizer com exatidão os serviços, IN RFB 2.320/2026, art. 7º, § 1º, I).
   - Data final: até 5 anos (art. 7º, § 1º, IV).
4. O cliente avisa o escritório que concedeu.
5. A contadora entra no Portal de Serviços com o gov.br dela e valida a autorização em até 30 dias da concessão (art. 7º, § 2º).
6. Cliente sem gov.br prata ou ouro: procuração digital, pelo caminho da seção 3 do checklist (art. 7º, II, e arts. 8º e 9º).
7. Consultar a autorização ativa e salvar o comprovante na pasta do cliente.

---

### Pontos de atenção

- Marcar só os serviços que a contadora definiu; a opção "todos os serviços" da procuração antiga não existe mais na autorização de acesso.
- Ninguém pede nem manda senha ou código. Nada de robô: quem clica é o cliente e a contadora (art. 13).

> **Critério de conclusão:** autorização de acesso concedida pelo cliente, validada pela contadora e com o comprovante salvo na pasta do cliente.

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · Aula 10 (Societário); cópia na Aula 16 (Legalização e mapeamento)
