---
codigo: FIS-62
titulo: "POP | Emissão de notas fiscais de serviço em São José dos Pinhais"
departamento: Fiscal
skill_executora: ac-notas-fiscais
nivel: E3
onda: 1
fonte_notion: d4f5eecff00883799386816baca645a4
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "pedido de nota de serviço no ISS Online da Prefeitura de São José dos Pinhais (histórico: a emissão nova é pelo Emissor Nacional)"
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
    - "não automatizar: o POP manda não automatizar"
    - "o cliente não tem serviço no cadastro (não há o que emitir)"
    - "sem confirmação escrita da contadora de que o caso exige o sistema municipal: redirecionar ao FIS-63"
    - "o portal recusar a emissão ou mostrar aviso de migração"
  fontes:
    - id: "fiscal:FIS-KB-024"
      sustenta: "São José dos Pinhais aderente ao Emissor Nacional com convênio ativo (início de vigência 31/12/2025)"
      vigencia: "planilha de 24/11/2026"
    - id: "comum:RFB-23"
      sustenta: "Res. CGSN 191/2026: o Simples emite NFS-e só pelo Emissor Nacional desde 01/11/2026"
      observacao: "a base registra o ato, mas o texto da 191 não foi lido; a Day confere o artigo no DOU"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não há conta: a skill redireciona ao FIS-63; no caso de exceção confirmado pela contadora, monta o quadro da receita com os dados do pedido"
  meio:
    tipo: receita_portal
    caminho: "portais/sjp-iss-emissao.md"
  preparo:
    - item: cadastro_cliente
      para: "conferir regime, município e se o cliente tem serviço cadastrado"
    - item: pasta_escritorio
      para: "guardar o registro do redirecionamento em Clientes/<cliente>/<AAAA-MM>/FIS-62/"
    - item: dado
      para: "pedido da nota: tomador, serviço, valor e competência"
      modelo: "modelos/pedido-notas-do-mes.exemplo.csv"
    - item: login_portal
      para: "só no caso de exceção confirmado: a contadora entra no ISS Online e emite sozinha"
      obrigatorio: false
  entrega: "na regra, o pedido redirecionado ao FIS-63 com o motivo; no caso de exceção confirmado pela contadora, o quadro campo a campo para ela emitir sozinha no sistema municipal"
  ato_externo: true
  gate_humano: "a IA não emite neste sistema; só a contadora emite, e só depois de confirmar por escrito que o caso exige o sistema municipal"
  evidencia:
    - "registro do redirecionamento ao FIS-63 no pacote, ou XML da nota emitida pela contadora no caso de exceção"
  reverificar_em: null
  casos_de_borda:
    - "nota de competência antiga, anterior à adesão ao Emissor Nacional"
    - "cliente do Simples que pede o sistema antigo por costume"
    - "tomador não identificado"
  caso_teste: "evaluations/casos/FIS-62.md"
  passa_para: "FIS-63 (emissão no Emissor Nacional)"
  executora: ac-notas-fiscais
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, meio, preparo, entrega, evidencia, casos_de_borda, passa_para]
---

# FIS-62 · POP | Emissão de notas fiscais de serviço em São José dos Pinhais

> **Atualização de legislação (30/11/2026)**
>
> São José dos Pinhais adotou a **NFS-e nacional**, e o Simples emite só pelo Emissor Nacional desde 01/11/2026 (Res. CGSN 191/2026). **Emissão nova deve seguir o FIS-63.** Este POP fica como histórico. **Não automatizar.**
>
> Base: `references/legislacao-vigente.md` desta skill.

> **Como a IA ajuda neste POP:** a IA não emite neste sistema (o POP manda não automatizar): redireciona o pedido ao FIS-63. Se a contadora confirmar por escrito um caso que exige o ISS Online, a IA monta o quadro de `portais/sjp-iss-emissao.md` e ela emite sozinha.

## Passo a passo (texto do POP da Day)

> **Objetivo:** emitir a nota fiscal de serviço (NFS-e) de um cliente no sistema de ISS da Prefeitura de São José dos Pinhais.

### Informações do processo

- **Processo:** emissão de notas fiscais de serviço (ISS) em São José dos Pinhais
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Por demanda
- **Quando usar:** sempre que um cliente de São José dos Pinhais precisar emitir nota fiscal de serviço
- **Sistemas e portais:** ISS Online da Prefeitura de São José dos Pinhais (acesso com a inscrição municipal do cliente)
- **Fonte:** PDF - POP MANUAL EMISSÃO DE NOTAS ISS SJP.pdf · Contabilidade Estruturada, Aula 13 (Fiscal parte 2); POP\_EMISSO\_DE\_NOTAS\_ISS\_SJP.pdf · POP do Fiscal que já estava no Notion (Time → POPs → Fiscal)

---

### Passo a passo

1. Acessar o link: [https://nfe.sjp.pr.gov.br/servicos/issOnline2/](https://nfe.sjp.pr.gov.br/servicos/issOnline2/)
2. Preencher o acesso do ISS.
   - Na tela de login, escolher o **Tipo de Acesso** (no exemplo, "Inscrição Municipal - IM"), preencher a **Inscrição Municipal** e a **Senha** e clicar em **Entrar**.
3. Ir em **Nota Fiscal**.
   - O menu do sistema fica no alto da tela: Início, Nota Fiscal, Prestador, Tomador, C Civil, Web Service, Administrativo e Sair.
4. Clicar em **Nota Fiscal** → **Emitir NFS-e**.
5. Selecionar o tipo de tomador do serviço (pessoa física, pessoa jurídica, inscrição municipal etc.).
   - No quadro **Selecione o Tomador de Serviços**, escolher o **Tipo**, informar o documento do tomador (no exemplo, o campo CNPJ) e clicar em **Buscar Tomador**.
6. Colocar os dados do tomador.
   - O quadro **Dados do Tomador Selecionado** traz razão social, CNPJ, inscrição estadual, inscrição municipal, endereço (tipo, logradouro, número, complemento, bairro, CEP, cidade e estado), telefone e e-mail. Há a opção **Salvar Tomador na Carteira de Clientes**.
7. Escolher a atividade do serviço prestado.
   - No quadro **Lista de Atividades da Empresa**, clicar no ícone ao lado da atividade (código e descrição do serviço).
8. Descrever o serviço realizado no campo **Discriminação da Prestação de Serviço**.
9. Colocar o valor e a alíquota.
   - Em **Valores da Nota**, preencher **Vlr Serviços R\$** (os outros campos são deduções permitidas, incondicionados, outras retenções e valor líquido).
   - Em **Totalizadores da Nota**, escolher a **Alíquota** na lista. O quadro mostra também a base de cálculo, o ISS retido e o valor do ISS; os impostos federais (PIS, Cofins, IR, INSS e CSLL) ficam no quadro **Impostos Federais**.
10. Por fim, clicar em **Confirmar a Nota Fiscal** para emitir.

> **Critério de conclusão:** a nota fiscal foi confirmada (emitida).

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · Aula 13 (Fiscal parte 2)
