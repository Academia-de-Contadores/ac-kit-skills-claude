---
codigo: FIS-30
titulo: "POP | Conferência do ICMS-ST da GNRE no simulador da Econet"
departamento: Fiscal
skill_executora: ac-fiscal
nivel: E3
onda: 3
fonte_notion: 1865eecff00883eeb13f01953ec6eb01
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "ao conferir o valor de uma guia GNRE de ICMS por substituição tributária"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: []
    condicoes: [contribuinte_icms]
  entradas:
    - documento: "cópia da GNRE (PDF) com o Total a Recolher"
      origem: cliente
      formato: PDF
      obrigatorio: true
      muda_resultado: true
    - documento: "nota fiscal da operação (XML ou DANFE) com NCM e CEST dos produtos, valor dos produtos e frete"
      origem: cliente
      formato: "XML da NF-e"
      obrigatorio: true
      muda_resultado: true
    - documento: "estado de destino da mercadoria"
      origem: cliente
      formato: "texto ou XML da nota"
      obrigatorio: true
      muda_resultado: true
    - documento: "alíquota do ICMS da operação e MVA, quando o cliente já tiver"
      origem: portal
      formato: "valores lidos na Econet"
      obrigatorio: true
      muda_resultado: true
    - documento: "contadora logada na Econet"
      origem: contadora
      formato: "sessão aberta pela contadora"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "qual o estado de destino da mercadoria?"
    - "a nota tem mais de um produto ou NCM?"
    - "o frete entra na base?"
    - "o fornecedor ou o cliente tem protocolo ou convênio de ST com o estado?"
  pare_se:
    - "o NCM não aparece na lista de ST do estado"
    - "MVA ou alíquota divergem entre a Econet e a nota"
    - "o valor calculado não bate com a GNRE"
    - "a classificação do produto (NCM, CEST) está em dúvida (a classificação final fica com a contadora)"
    - "a Econet pedir captcha ou login (a contadora entra)"
    - "a tela do simulador da Econet não é a descrita na receita (conferir na primeira execução)"
  fontes:
    - id: "fiscal:FIS-KB-044"
      sustenta: "LC 87/1996, art. 8º, II e § 5º: base de cálculo do ICMS-ST com MVA e dedução do ICMS próprio, a conta do icms_st.py"
      vigencia: "compilada, em vigor"
    - id: "fiscal:FIS-KB-039"
      sustenta: "Ajustes SINIEF, Atos Cotepe e protocolos do CONFAZ que regulam a ST entre estados"
    - id: "fiscal:FIS-KB-040"
      sustenta: "Convênios ICMS do CONFAZ (ST e DIFAL entre estados)"
    - id: "fiscal:FIS-KB-048"
      sustenta: "RICMS do Paraná: regras do ICMS e da ST para cliente ou destino no PR"
    - id: "fiscal:FIS-KB-066"
      sustenta: "Convênio ICMS 142/2018, Anexos II a XXVI: CEST e segmentos sujeitos à ST"
    - id: "contabil:ctb-149"
      sustenta: "Econet Editora: ferramenta paga que a contadora consulta logada; só referência, sem copiar o texto"
      observacao: "fonte paga: entra só por id e link"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/icms_st.py"
    dados: []
    descricao: "conta paralela do ICMS-ST por item (base própria, ICMS próprio, base ST com MVA e ICMS-ST) e comparação com o Total a Recolher da GNRE; MVA e alíquotas lidas na Econet e conferidas pela contadora"
  meio:
    tipo: receita_portal
    caminho: "portais/econet-icms-st.md"
  preparo:
    - item: navegador
      para: "abrir o simulador de ICMS-ST da Econet e preencher os itens da nota no navegador da contadora"
    - item: login_portal
      para: "entrar na Econet com o usuário do escritório e deixar o simulador aberto"
    - item: pasta_escritorio
      para: "guardar a planilha de conferência e o texto da tela em Clientes/<cliente>/<AAAA-MM>/FIS-30/"
    - item: cadastro_cliente
      para: "saber a UF do cliente e se ele é contribuinte do ICMS"
    - item: dado
      para: "GNRE em PDF com o Total a Recolher"
      como_obter: "o cliente ou quem pagou a guia manda o PDF"
    - item: dado
      para: "nota fiscal da operação"
      como_obter: "XML da NF-e no Domínio ou enviado pelo cliente"
    - item: dado
      para: "itens para a conta paralela (NCM, valores, MVA e alíquotas lidas)"
      modelo: "modelos/FIS-30-conferencia-st.exemplo.json"
  entrega: "planilha de conferência pronta, uma linha por item: NCM, estado, MVA original, alíquota interna, base, ICMS-ST calculado, Total a Recolher da GNRE e diferença, com a conclusão bate ou não bate e o motivo provável; o ajuste ou reemissão da guia só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora confere a conta paralela e decide ajustar, pagar ou pedir a reemissão da guia; a IA não paga nem emite guia"
  evidencia:
    - "planilha de conferência salva com os valores do simulador e da GNRE, print da tela da Econet com a base legal e conclusão registrada na pasta do cliente"
  reverificar_em: null
  casos_de_borda:
    - "NCM com mais de uma regra de ST ou MVA ajustada (4% ou 12%)"
    - "mercadoria sem ST no estado"
    - "frete de outro valor"
    - "produto importado"
    - "GNRE de competência ou estado diferente da nota"
  caso_teste: "evaluations/casos/FIS-30.md"
  passa_para: "apuração do mês do cliente na ac-fiscal (a guia conferida segue para o pagamento) e, se houver divergência, retorno à contadora"
  executora: ac-fiscal
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, gate_humano, evidencia, casos_de_borda, caso_teste, passa_para]
---

# FIS-30 · POP | Conferência do ICMS-ST da GNRE no simulador da Econet

> **Como a IA ajuda neste POP:** a IA lê a nota e a GNRE, preenche o simulador da Econet no navegador da contadora depois do login dela, faz a conta paralela com o icms_st.py e compara com o Total a Recolher. Para em captcha, login ou NCM fora da lista; a classificação do produto e a decisão sobre a guia ficam com a contadora. A Econet é fonte paga: só consulta, sem copiar o texto.

## Passo a passo (texto do POP da Day)

> **Objetivo:** calcular o ICMS por substituição tributária no simulador de cálculos da Econet e verificar se o valor calculado bate com o valor da guia GNRE.

### Informações do processo

- **Processo:** Conferência do ICMS-ST da GNRE no simulador de cálculos da Econet
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Por demanda
- **Quando usar:** ao conferir o valor de uma guia GNRE de ICMS por substituição tributária
- **Sistemas e portais:** Econet (ICMS → Substituição Tributária)
- **Fonte:** POP\_GNRE.pdf · POP do Fiscal que já estava no Notion (Time → POPs → Fiscal)

---

### Passo a passo

1. Acessar o link: [http://www.econeteditora.com.br/index.asp?url=inicial.php#](http://www.econeteditora.com.br/index.asp?url=inicial.php#)
2. Preencher os dados solicitados para entrar: em **Autenticação**, informar **Código** e **Senha**, marcar **Não sou um robô** e clicar em **LOGIN**.
3. Em **EM DESTAQUE**, clicar em **ICMS** → **Substituição Tributária**.
4. Clicar em **Lista de Mercadorias Sujeitas à ST (Individual do Estado)**.
5. Escolher o estado desejado: na tela **Área Especial - ICMS Substituição Tributária**, clicar na bandeira do estado.
6. Clicar em **Lista de mercadorias sujeitas à substituição tributária**.
7. Colocar o código NCM e clicar em **Buscar**.
   - A tela avisa: digite somente os 4 primeiros dígitos da NCM da mercadoria (por exemplo, se a classificação fiscal do produto é 6506.10.00, digite 6506).
   - A busca também aceita **Código CEST** ou **Palavra-Chave**, e o formulário traz o campo **Informe o Estado de Destino**.
8. Quando o NCM aparecer em **Resultados da busca**, clicar em **Abrir**.
9. Ver os dados desejados: **MVA Original** e **Alíquota interna**, destacados no print.
   - A tela mostra também a base legal da substituição tributária, o segmento, a descrição do NCM e as colunas **MVA Ajustada 4%** e **MVA Ajustada 12%**.
10. Voltar ao início → **ICMS** → **Substituição Tributária** → **Lista de Mercadorias Sujeitas à ST (Individual do Estado)** e clicar em **Simulador de cálculos**.
11. Preencher os campos, nesta ordem: **Valor dos produtos** → **Valor do frete** → **Alíquota do ICMS** → **MVA** → **Alíquota do ICMS Substituição Tributária**.
    - No print, o **MVA** e a **Alíquota do ICMS Substituição Tributária** preenchidos são os valores vistos no passo 9 (MVA original e alíquota interna).
12. Depois de preencher esses dados, clicar em **Calcular**.
13. Por fim, verificar se o valor calculado e o valor da guia batem: comparar o **Valor do ICMS Substituição Tributária** (linha 18 do simulador) com o **Total a Recolher** da GNRE.

> **Critério de conclusão:** a conferência termina quando o Valor do ICMS Substituição Tributária calculado no simulador bate com o Total a Recolher da guia GNRE.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · dados reais tarjados no PDF · POP do Fiscal que já estava no Notion
