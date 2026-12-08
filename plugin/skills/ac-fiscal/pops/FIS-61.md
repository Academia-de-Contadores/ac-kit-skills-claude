---
codigo: FIS-61
titulo: "POP | Emissão de notas fiscais de serviço em Curitiba"
departamento: Fiscal
skill_executora: ac-notas-fiscais
nivel: E3
onda: 1
fonte_notion: 2735eecff0088379960c8104388eeda8
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "pedido de nota de serviço no sistema antigo da Prefeitura de Curitiba (histórico: a emissão nova é pelo Emissor Nacional)"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: [presumido, real, imune_isenta]
    condicoes: [emite_nfse]
  entradas:
    - documento: "pedido da nota: tomador, serviço, valor e competência"
      origem: cliente
      formato: "planilha (FIS-55), WhatsApp ou e-mail"
      obrigatorio: true
      muda_resultado: true
    - documento: "regime e município do cliente"
      origem: escritorio
      formato: "cliente.json"
      obrigatorio: true
      muda_resultado: true
    - documento: "confirmação escrita da contadora de que o caso exige o sistema municipal"
      origem: contadora
      formato: "texto"
      obrigatorio: false
      muda_resultado: true
  entrevista:
    - "o cliente é do Simples ou MEI? (se sim, Emissor Nacional)"
    - "por que o caso não vai pelo Emissor Nacional?"
  pare_se:
    - "cliente do Simples ou MEI: emissão só pelo Emissor Nacional (FIS-63 ou FIS-59)"
    - "não automatizar: a tela tem 'Não sou um robô' e o POP manda não automatizar"
    - "sem confirmação escrita da contadora de que o caso exige o sistema municipal: redirecionar ao FIS-63"
    - "o portal recusar a emissão ou mostrar aviso de migração"
  fontes:
    - id: "fiscal:FIS-KB-024"
      sustenta: "Curitiba aderente ao Emissor Nacional com convênio ativo (início de vigência 30/08/2023)"
      vigencia: "planilha de 24/11/2026"
    - id: "comum:RFB-23"
      sustenta: "Res. CGSN 191/2026: o Simples emite NFS-e só pelo Emissor Nacional desde 01/11/2026"
      observacao: "a base registra o ato, mas o texto da 191 não foi lido; a Day confere o artigo no DOU"
    - id: "fiscal:FIS-KB-010"
      sustenta: "índice da legislação tributária de Curitiba, com as portarias da NFS-e Nacional (05 e 06/2026)"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não há conta: a skill redireciona ao FIS-63; no caso de exceção confirmado pela contadora, monta o quadro da receita com os dados do pedido"
  meio:
    tipo: receita_portal
    caminho: "portais/curitiba-iss-emissao.md"
  preparo:
    - item: cadastro_cliente
      para: "conferir regime e município: Simples e MEI emitem pelo Emissor Nacional"
    - item: pasta_escritorio
      para: "guardar o registro do redirecionamento e o pedido do FIS-63 em Clientes/<cliente>/<AAAA-MM>/FIS-61/"
    - item: dado
      para: "pedido da nota: tomador, serviço, valor e competência"
      modelo: "modelos/pedido-notas-do-mes.exemplo.csv"
    - item: login_portal
      para: "só no caso de exceção confirmado: a contadora entra no sistema antigo de Curitiba e emite sozinha"
      obrigatorio: false
  entrega: "na regra, o pedido redirecionado ao FIS-63 com o motivo; no caso de exceção confirmado pela contadora, o quadro campo a campo para ela emitir sozinha no sistema municipal"
  ato_externo: true
  gate_humano: "a IA não emite neste sistema; só a contadora emite, e só depois de confirmar por escrito que o caso exige o sistema municipal"
  evidencia:
    - "registro do redirecionamento ao FIS-63 no pacote, ou XML da nota emitida pela contadora no caso de exceção"
  reverificar_em: null
  casos_de_borda:
    - "nota de competência antiga, anterior à migração"
    - "cliente do Simples que pede o sistema antigo por costume"
    - "tomador não identificado"
  caso_teste: "evaluations/casos/FIS-61.md"
  passa_para: "FIS-63 (emissão no Emissor Nacional)"
  executora: ac-notas-fiscais
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, meio, preparo, entrega, evidencia, casos_de_borda, passa_para]
---

# FIS-61 · POP | Emissão de notas fiscais de serviço em Curitiba

> **Atualização de legislação (30/11/2026)**
>
> Curitiba migrou a emissão de NFS-e para o **Emissor Nacional** (escalonado de out/2025 a 01/01/2026), e o Simples emite só pelo Emissor Nacional desde 01/11/2026 (Res. CGSN 191/2026). **Emissão nova deve seguir o FIS-63.** Este POP fica como histórico. **Não automatizar.**
>
> Base: `references/legislacao-vigente.md` desta skill.

> **Como a IA ajuda neste POP:** a IA não emite neste sistema (o POP manda não automatizar): redireciona o pedido ao FIS-63. Se a contadora confirmar por escrito um caso que exige o sistema municipal, a IA monta o quadro de `portais/curitiba-iss-emissao.md` e ela emite sozinha.

## Passo a passo (texto do POP da Day)

> **Objetivo:** emitir a nota fiscal de serviço (NFS-e) de um cliente no sistema de ISS da Prefeitura de Curitiba.

### Informações do processo

- **Processo:** emissão de notas fiscais de serviço (ISS) em Curitiba
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Por demanda
- **Quando usar:** sempre que um cliente de Curitiba precisar emitir nota fiscal de serviço
- **Sistemas e portais:** sistema de NFS-e da Prefeitura de Curitiba (acesso com usuário e senha do ISS)
- **Fonte:** PDF - POP EMISSÃO DE NOTAS CURITBA.pdf · Contabilidade Estruturada, Aula 13 (Fiscal parte 2); POP\_EMISSO\_DE\_NOTAS\_CURITIBA.pdf · POP do Fiscal que já estava no Notion (Time → POPs → Fiscal)

---

### Passo a passo

1. Acessar o link [https://www.curitiba.pr.gov.br](https://www.curitiba.pr.gov.br) e preencher o acesso do ISS.
   - No quadro **Acesso ao Sistema**, preencher **Usuário** e **Senha**, digitar os caracteres de validação mostrados ao lado e clicar em **Entrar**. A tela também tem os botões **Esqueci Usuário e/ou Senha** e **Novo Usuário**.
2. Ir em **NFS-e** (aba ao lado de "Dedução", logo abaixo da inscrição municipal da empresa).
3. Clicar em **Emitir NFS-e** (em "Nota Fiscal de Serviços Eletrônica"; as outras opções são Pesquisar NFS-e emitidas/Cancelar NFS-e e Pesquisar NFS-e Recebidas).
4. Definir o tomador.
   - Em **Definir Tomador**, marcar **Tomador Identificado** ou **Tomador Não Identificado**. Caso não haja tomador, clicar na opção **Tomador Não Identificado** → **Próximo**.
5. Escolher o tomador ou adicionar um novo tomador (se houver).
   - A lista **Dados Reservado de Tomador** mostra nome, tipo, CPF/CNPJ e outro documento, com o campo **Pesquisar**.
6. Preencher a alíquota e a descrição do serviço prestado e selecionar o serviço prestado.
   - A tela traz a opção **Emitir NFS-e por CNAE**, a **Natureza da Operação** (no exemplo, "ISS devido em Curitiba"), os campos **Alíquota** e **Discriminação do Serviço** e o botão **Alterar Atividade**.
7. Preencher o valor da nota.
   - Em **Definir Valores e Impostos**, preencher **Valor do Serviço**. A tela também tem **Desconto Incondicionado** e a opção **Impostos Federais Retidos na Fonte**.
8. Por fim, clicar em **Não sou um robô** e em **Emitir NFS-e**.

> **Critério de conclusão:** a NFS-e foi emitida.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · Aula 13 (Fiscal parte 2)
