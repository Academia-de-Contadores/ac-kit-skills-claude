---
codigo: FIS-32
titulo: "POP | Fechamento fiscal do Simples Nacional com Fator R"
departamento: Fiscal
skill_executora: ac-fiscal
nivel: E1
onda: 1
fonte_notion: a535eecff00882e2963281dfcc9a2763
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "no fechamento fiscal do mês de empresa do Simples Nacional sujeita ao Fator R, depois de importar as notas"
  aplica_a:
    periodicidade: mensal
    meses: []
    dia_limite: null
    regimes: [simples]
    condicoes: [fator_r]
  entradas:
    - documento: "notas fiscais do período importadas no Domínio (XML de entrada e saída)"
      origem: sistema
      formato: "relatório do Domínio ou XML importados"
      obrigatorio: true
      muda_resultado: true
    - documento: "folha dos últimos 12 meses com INSS/CPP, informada pelo DP"
      origem: sistema
      formato: "relatório do Domínio"
      obrigatorio: true
      muda_resultado: true
    - documento: "competência do fechamento"
      origem: contadora
      formato: AAAA-MM
      obrigatorio: true
      muda_resultado: true
    - documento: "relatório do Simples Nacional do Domínio (RPA, RBT12, valor da folha 12 meses e Fator r)"
      origem: sistema
      formato: "números do relatório (JSON)"
      obrigatorio: true
      muda_resultado: true
  entrevista:
    - "qual a competência do fechamento?"
    - "as notas do mês já foram todas importadas?"
    - "o DP já fechou a folha da competência anterior?"
    - "a empresa está no Anexo III ou V pelo Fator R?"
  pare_se:
    - "as notas do período não foram importadas"
    - "a folha da competência anterior não está fechada"
    - "o Fator r ficou abaixo de 28% (avisar a contadora e o DP antes de apurar)"
    - "a receita do relatório não bate com as notas"
    - "mudança de anexo no meio do ano (a contadora decide)"
  fontes:
    - id: "fiscal:FIS-KB-001"
      sustenta: "LC 123/2006: regras do Simples Nacional e do MEI que este POP aplica"
      vigencia: "compilada, em vigor"
    - id: "fiscal:FIS-KB-002"
      sustenta: "Resolução CGSN 140/2018: regulamento do Simples Nacional (apuração, declaração, parcelamento)"
      vigencia: multivigente
    - id: "fiscal:FIS-KB-004"
      sustenta: "Perguntão do Simples Nacional e do MEI: interpretação oficial das regras do regime"
      observacao: "o Perguntão do MEI está desatualizado frente à LC 238/2026"
    - id: "fiscal:FIS-KB-151"
      sustenta: "Res. CGSN 196/2026: Anexos I a V reescritos para 2027, com o Anexo III para Fator r igual ou superior a 28% e o Anexo V abaixo de 28%"
      vigencia: "efeitos em 01/01/2027"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/fator_r.py"
    dados:
      - "dados/simples-fator-r-2026.json"
      - "dados/simples-fator-r-2027.json"
    descricao: "Fator r = folha dos 12 meses / RBT12, anexo III ou V, conferência com o Fator r do Domínio e com as notas, e folha mínima ao DP = receita do mês x 28%; o DAS não é calculado (tabelas dos Anexos fora da base)"
  meio:
    tipo: script
    caminho: "scripts/fator_r.py"
  preparo:
    - item: pasta_escritorio
      para: "guardar o relatório, a conferência do Fator r e a mensagem ao DP em Clientes/<cliente>/<AAAA-MM>/FIS-32/"
    - item: cadastro_cliente
      para: "confirmar que o cliente tem Fator r e quais anexos usa"
    - item: dominio_aberto
      para: "gerar o relatório do Simples Nacional da competência no Domínio depois de importar as notas"
    - item: dado
      para: "números do relatório do Simples: RPA, RBT12, folha de 12 meses e Fator r do Domínio"
      modelo: "modelos/FIS-32-fechamento.exemplo.json"
    - item: dado
      para: "valores das notas do mês para conferir a RPA"
      como_obter: "relatório de notas do Domínio ou XML importados"
      obrigatorio: false
  entrega: "planilha do fechamento pronta para conferir: competência, RPA, RBT12, valor da folha 12 meses, Fator r calculado, anexo resultante, valor a recolher e a folha mínima a informar ao DP (valor faturado x 28%, conforme o POP), mais a mensagem pronta ao DP; a gravação e a apuração no Domínio ficam com a contadora ou conforme o ok dela"
  ato_externo: true
  gate_humano: "a contadora confere o Fator r e a folha mínima antes de gravar e apurar no Domínio e antes de mandar a mensagem ao DP"
  evidencia:
    - "relatório do Simples Nacional do Domínio em PDF com Fator r, planilha de cálculo salva e confirmação do DP de que recebeu o valor da folha"
  reverificar_em: null
  casos_de_borda:
    - "empresa que acabou de abrir (menos de 12 meses de folha)"
    - "sócio com pró-labore zerado"
    - "folha com rescisões ou férias que alteram o mês"
    - "receita com atividade de anexos diferentes"
    - "Fator r muito perto de 28%"
  caso_teste: "evaluations/casos/FIS-32.md"
  passa_para: "DP (informar o valor da folha mínima) e depois a apuração e emissão do DAS do mês (FIS-36 se houver movimento)"
  executora: ac-fiscal
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, gate_humano, evidencia, casos_de_borda, caso_teste, passa_para]
---

# FIS-32 · POP | Fechamento fiscal do Simples Nacional com Fator R

> **Atualização de legislação (30/11/2026)**
>
> A regra é Fator R **igual ou superior a 28%** (0,28) para ficar no Anexo III; abaixo disso, Anexo V (LC 123/2006, art. 18, §5º-J e §5º-M). Os passos 7 e 8 abaixo foram ajustados para essa redação.
>
> Em 2027 os Anexos foram reescritos pela Res. CGSN 196/2026 (`fiscal:FIS-KB-151`), com o mesmo limiar de 28%; o fator_r.py usa a tabela do ano da competência (`dados/simples-fator-r-2027.json`). Atualizado em 10/12/2026.
>
> Base: `references/legislacao-vigente.md` desta skill.

> **Como a IA ajuda neste POP:** a IA lê os números do relatório do Simples do Domínio, roda o fator_r.py (Fator r, anexo III ou V, folha mínima ao DP e conferência com o Fator r do Domínio e com as notas) e escreve a mensagem ao DP. Para se o Fator r ficar abaixo de 28% ou a menos de 1 ponto dele. O DAS não é calculado: o valor vem do Domínio ou do PGDAS-D, e gravar e apurar no Domínio fica com a contadora.

## Passo a passo (texto do POP da Day)

> **Objetivo:** fazer o fechamento fiscal do Simples Nacional com Fator R no Domínio e calcular o valor da folha que precisa ser informado ao DP para o Fator R ficar sempre igual ou acima de 28%.

### Informações do processo

- **Processo:** Fechamento fiscal do Simples Nacional com Fator R, no Domínio
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Mensal
- **Quando usar:** no fechamento fiscal do mês de empresa do Simples Nacional sujeita ao Fator R, depois de importar as notas
- **Sistemas e portais:** Domínio (módulo Fiscal)
- **Fonte:** POP\_SIMPLES\_FATOR\_R.pdf · POP do Fiscal que já estava no Notion (Time → POPs → Fiscal)

---

### Passo a passo

1. Importar as notas do período no sistema **Domínio**. O fechamento com Fator R começa depois da importação.
2. Clicar em **Movimentos** → **Outros** → **Simples Nacional** → **Valor da Folha**.
3. Na janela **Valor da Folha**, preencher o **Período** com a competência em que vai realizar o fechamento e clicar em **Importar**.
   - No print, em **Valor da Folha**, fica marcada a opção **Importar os valores calculados no período**.
   - A tabela mostra, mês a mês, **Valor da Folha**, **INSS/CPP**, **Total** e **Conferido**. O campo **Acumulado** traz a soma da folha dos 12 meses.
4. Quando aparecer a competência anterior, selecioná-la (marcar **Conferido** na linha dela) e clicar em **Gravar**.
5. Clicar em **Movimentos** → **Apuração**, preencher o período em que está fechando e clicar em **Apurar**. Depois de apurar, selecionar a opção **Sim** para ver os dados apurados.
   - Na tela **Consulta Apuração**, o Simples Nacional do mês aparece com o valor a recolher, ao lado da receita bruta acumulada dos últimos 12 meses e da receita bruta do mês.
6. Confirmar o valor faturado em notas: no relatório do Simples Nacional, conferir a **Receita Bruta do período de Apuração (RPA)**, destacada no print.
   - O mesmo relatório traz a receita bruta acumulada nos 12 meses anteriores (RBT12), a receita bruta do ano-calendário corrente e do anterior, o **Valor da Folha nos últimos 12 meses** e o **Fator r**.
7. Calcular o Fator R, que deverá **SEMPRE** estar igual ou acima de 28% (atualizado em 30/11/2026: a regra é "igual ou superior"). No relatório, ele aparece na linha **Fator r** (no print, 29,00).
8. Calcular o valor da folha que deverá ser informado para o DP: **valor faturado × 28%**.
   - Exemplo do documento: 17.710,00 × 28% = 4.958,80, valor que deverá ser informado ao DP.

---

### Pontos de atenção

- O Fator R deve ficar **SEMPRE** acima de 28% (destaque do próprio documento).

> **Critério de conclusão:** o fechamento está concluído quando o valor da folha calculado (valor faturado × 28%) foi informado ao DP.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · dados reais tarjados no PDF · POP do Fiscal que já estava no Notion
