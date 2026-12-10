---
codigo: FIS-82
titulo: "POP | Consulta de serviço com retenção na Econet"
departamento: Fiscal
skill_executora: ac-fiscal
nivel: E3
onda: 3
fonte_notion: 41e5eecff008837d9e0981dd91b6b97f
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "quando for preciso saber se um serviço prestado ou tomado tem retenção"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "código do serviço na LC 116/2003 ou descrição do serviço da nota"
      origem: cliente
      formato: "nota ou contrato"
      obrigatorio: true
      muda_resultado: true
    - documento: "se o serviço é prestado ou tomado"
      origem: contadora
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: "contrato de prestação de serviços e descrição da nota, para conferir o enquadramento"
      origem: cliente
      formato: PDF
      obrigatorio: false
      muda_resultado: true
    - documento: "contadora logada na Econet"
      origem: contadora
      formato: "sessão aberta pela contadora"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "o serviço é prestado ou tomado?"
    - "qual o código ou a descrição exata na nota?"
    - "há contrato?"
    - "o serviço envolve cessão de mão de obra ou empreitada?"
  pare_se:
    - "a descrição da nota não deixa claro o serviço (a retenção de INSS depende do que está descrito)"
    - "o código aparece em mais de uma condição"
    - "a Econet mostra condições que exigem análise do contrato"
    - "a Econet pedir captcha ou login (a contadora entra)"
    - "a tela da consulta da Econet não é a descrita na receita (conferir na primeira execução)"
    - "pagamento a partir de 01/01/2027 e a consulta mostra retenção de PIS e Cofins (4,65%): desde 01/01/2027 só a CSLL de 1% é retida, além do IRRF; a contadora confere antes de preencher a ficha"
  fontes:
    - id: "fiscal:FIS-KB-006"
      sustenta: "LC 116/2003: lista de serviços do ISS e local de incidência"
      vigencia: "compilada, em vigor"
    - id: "fiscal:FIS-KB-009"
      sustenta: "lista de serviços da LC 116 em 6 dígitos (código de tributação nacional) para identificar o serviço"
    - id: "fiscal:FIS-KB-038"
      sustenta: "Soluções de Consulta Cosit e Pareceres Normativos para dúvida de retenção ou de enquadramento"
    - id: "fiscal:FIS-KB-053"
      sustenta: "manuais e orientações do ISS de Curitiba (retenção e emissão)"
    - id: "contabil:ctb-149"
      sustenta: "Econet Editora: ferramenta paga que a contadora consulta logada; só referência, sem copiar o texto"
      observacao: "fonte paga: entra só por id e link"
    - id: "fiscal:FIS-KB-112"
      sustenta: "LC 214/2025, art. 509 (efeitos em 01/01/2027): a retenção de PJ a PJ dos arts. 30 e 31 da Lei 10.833/2003 fica só com a CSLL de 1%; PIS e Cofins deixam de ser retidos nos pagamentos a partir de 01/01/2027"
      vigencia: "01/01/2027"
    - id: "fiscal:FIS-KB-046"
      sustenta: "Lei 10.833/2003, arts. 30 e 31: retenção na fonte nos pagamentos de PJ a PJ por serviços"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica (consulta)"
  meio:
    tipo: receita_portal
    caminho: "portais/econet-retencao.md"
  preparo:
    - item: navegador
      para: "abrir a consulta de retenções da Econet no navegador da contadora"
    - item: login_portal
      para: "entrar na Econet com o usuário do escritório e deixar a consulta aberta"
    - item: pasta_escritorio
      para: "guardar a ficha de consulta da retenção em Clientes/<cliente>/<AAAA-MM>/FIS-82/"
    - item: cadastro_cliente
      para: "ler regime, município e se o cliente retém ou sofre retenção"
    - item: dado
      para: "código do serviço ou descrição da nota e do contrato"
      como_obter: "a nota fiscal ou o contrato do serviço prestado ou tomado"
  entrega: "ficha de consulta pronta para a contadora conferir: código do serviço, retenções aplicáveis (IRRF, contribuições sociais, INSS, ISS, outras), alíquota, código de receita e vencimento, com a condição citada pela Econet; a decisão de reter ou não fica com a contadora"
  ato_externo: false
  gate_humano: "a contadora confere a ficha de consulta; a decisão de reter ou não é dela"
  evidencia:
    - "tela da Econet com a condição de retenção salva na pasta do cliente, com o código e a data da consulta"
  reverificar_em: "2027-01-31"
  casos_de_borda:
    - "serviço com várias retenções ao mesmo tempo"
    - "prestador do Simples"
    - "serviço sem retenção de INSS mas com retenção de IRRF"
    - "nota com descrição genérica"
    - "serviço tomado de pessoa física"
  caso_teste: "evaluations/casos/FIS-82.md"
  passa_para: "FIS-35 (guia do INSS do tomador) e FIS-33 (guias de PIS, Cofins e CSLL)"
  executora: ac-fiscal
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, gate_humano, evidencia, casos_de_borda, caso_teste, passa_para]
---

# FIS-82 · POP | Consulta de serviço com retenção na Econet

> **Atualização de legislação (10/12/2026)**
>
> - **Retenção de PIS, Cofins e CSLL:** nos pagamentos a partir de **01/01/2027** acaba a retenção de PIS e Cofins e fica só a CSLL de 1%; o IRRF, o INSS e o ISS seguem as regras próprias. Vale a data do pagamento: nota de 2026 paga em 2027 só retém CSLL (LC 214/2025, art. 509; `fiscal:FIS-KB-112`). Se a consulta ainda mostrar 4,65% para pagamento de 2027, a contadora confere antes de usar.
>
> Base: `references/legislacao-vigente.md` desta skill.

> **Como a IA ajuda neste POP:** a IA identifica o código do serviço na lista da LC 116, consulta as retenções na Econet pelo navegador da contadora depois do login dela, aba por aba, e preenche a ficha com IRRF, contribuições, INSS e ISS e a condição citada. Para em captcha, login ou condição que dependa do contrato; a decisão de reter é da contadora.

## Passo a passo (texto do POP da Day)

> **Objetivo:** consultar na Econet, pela ferramenta RETENSERV, se um serviço tem retenção, a partir do código do serviço.

### Informações do processo

- **Processo:** Consulta de retenção sobre serviços na Econet (RETENSERV)
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Por demanda
- **Quando usar:** quando for preciso saber se um serviço prestado ou tomado tem retenção
- **Sistemas e portais:** Econet (RETENSERV)
- **Fonte:** POP\_CONSULTAR\_SERVICO\_C\_RET.pdf · POP do Fiscal que já estava no Notion (Time → POPs → Fiscal)

---

### Passo a passo

1. Acessar a Econet: [http://www.econeteditora.com.br/index.asp?url=inicial.php](http://www.econeteditora.com.br/index.asp?url=inicial.php)
2. No canto esquerdo, em **GERAL**, clicar na opção **RETENSERV**.
3. Clicar em **AVANÇAR**.
   - A tela traz uma tabela de **Exemplos**, com código, serviço e botão **Abrir**.
4. Preencher o código que deseja consultar e abrir:
   - Em **Tipo**, marcar **Código do Serviço (LC nº 116/2003)** (ou **Descrição do serviço**).
   - Em **Busca**, digitar o código (no print, 702) e clicar em **Buscar**.
   - No resultado, clicar em **Abrir**.
5. Caso tenha retenção, a tela mostra a alíquota, o código de receita da DCTFWeb e o vencimento, e em **Condições** aparece o texto “haverá a retenção previdenciária” (no print, aba **INSS** do código 7.02).
   - O resultado tem abas por tipo de retenção: **IRRF**, **Contribuições Sociais**, **INSS**, **Órgãos Federais**, **Órgãos Estaduais / Municipais / Distrital**, **ISS** e **Cálculo**.
6. Caso não tenha, em **Condições** aparece “não há retenção previdenciária”.

---

### Pontos de atenção

Notas da própria Econet que aparecem nas telas:

- As informações da ferramenta têm finalidade consultiva; cabe ao contribuinte a responsabilidade pelo devido enquadramento.
- A retenção de INSS decorre da efetiva descrição do serviço prestado na nota fiscal, fatura ou recibo. Cabe verificar o enquadramento nos artigos 111 e 112 da IN RFB nº 2.110/2022 e, preventivamente, analisar o contrato de prestação de serviços, se houver.

> **Critério de conclusão:** a consulta termina quando a tela de Condições mostra se há ou não retenção para o código do serviço.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · POP do Fiscal que já estava no Notion
