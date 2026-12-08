---
codigo: FIS-58
titulo: "POP | Download do XML no Bling"
departamento: Fiscal
skill_executora: ac-notas-fiscais
nivel: E3
onda: 1
fonte_notion: ec85eecff00882ffb06c81700af9c8d4
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "quando precisar do XML das notas (NFC-e e NF-e) emitidas pelo cliente no Bling, por competência"
  aplica_a:
    periodicidade: mensal
    meses: []
    dia_limite: null
    regimes: []
    condicoes: [emite_nfce]
  entradas:
    - documento: "competência e loja"
      origem: contadora
      formato: "AAAA-MM e nome da loja no Bling"
      obrigatorio: true
      muda_resultado: true
    - documento: "CNPJ do cliente e sistema de emissão (Bling)"
      origem: escritorio
      formato: "cadastro do cliente (cliente.json)"
      obrigatorio: true
      muda_resultado: false
    - documento: "contadora logada no Bling (usuário do cliente ou do escritório; quem digita é ela) ou ZIP enviado pelo Espaço Meu Contador"
      origem: contadora
      formato: "sessão no navegador da contadora ou ZIP"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "qual a competência e a loja?"
    - "o cliente emite só NFC-e ou também NF-e?"
    - "houve nota cancelada ou numeração inutilizada no mês?"
  pare_se:
    - "o Bling pedir login, código de verificação ou captcha (a contadora entra)"
    - "tela diferente da receita (conferir na primeira execução)"
    - "ler_nfe.py devolver pendência: emitente de outro CNPJ, nota fora da competência, nota sem protocolo, chave repetida"
    - "faltam números na sequência que não vieram como inutilização"
    - "o ZIP vier vazio numa competência em que o cliente vendeu"
  fontes:
    - id: "fiscal:FIS-KB-057"
      sustenta: "esquemas XSD da NF-e e NFC-e: tags lidas por ler_nfe.py (ide, emit, total/ICMSTot/vNF, protNFe, procEventoNFe, procInutNFe)"
    - id: "fiscal:FIS-KB-058"
      sustenta: "MOC da NF-e: cStat 100 e 150 = uso autorizado; evento 110111 = cancelamento; inutilização de numeração"
      vigencia: "MOC 7.0 vigente em 30/11/2026"
    - id: "softwares:BLI-13"
      sustenta: "Bling: Exportar XML por loja e período, com notas canceladas e cartas de correção no ZIP"
      vigencia: "artigo vigente em 30/11/2026"
    - id: "softwares:BLI-12"
      sustenta: "Bling: Espaço Meu Contador, caminho para o cliente mandar os arquivos sem acesso da contadora"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/ler_nfe.py"
    dados: []
    descricao: "ler_nfe.py lê o ZIP ou a pasta de XML e confere emitente, competência, autorização, cancelamento, chave repetida, buracos na numeração (descontando a inutilização) e o total das autorizadas sem as canceladas"
  meio:
    tipo: receita_portal
    caminho: "portais/bling-xml.md"
  preparo:
    - item: navegador
      para: "exportar o XML no Bling pelo navegador da contadora"
    - item: login_portal
      para: "entrar no Bling do cliente com o usuário do escritório ou do cliente e deixar a sessão aberta"
    - item: cadastro_cliente
      para: "pegar o CNPJ do cliente e confirmar que ele emite pelo Bling"
    - item: pasta_escritorio
      para: "guardar o ZIP e a conferência em Clientes/<cliente>/<AAAA-MM>/FIS-58/"
    - item: pasta_downloads
      para: "pegar o ZIP baixado pelo botão Download do Bling"
    - item: dado
      para: "competência, loja e modelo das notas (NFC-e ou NF-e)"
      modelo: "modelos/pedido-xml.exemplo.csv"
  entrega: "ZIP dos XML da competência salvo na pasta do cliente e conferência (quantidade, canceladas, inutilizadas, buracos e total das autorizadas), pronta para a importação no Domínio e a apuração"
  ato_externo: false
  gate_humano: "a contadora autoriza a IA a entrar no Bling do cliente; a IA só exporta XML e não usa importar, inutilizar ou cancelar"
  evidencia:
    - "ZIP dos XML com sha256 no pacote"
    - "conferencia-xml.json do ler_nfe.py sem pendência ou com a pendência explicada"
  reverificar_em: null
  casos_de_borda:
    - "mais de uma loja"
    - "notas canceladas"
    - "numeração inutilizada"
    - "nota emitida em ambiente de homologação"
    - "competência com muitas notas (dividir o download)"
    - "cliente que também emite NF-e modelo 55 no Bling"
  caso_teste: "evaluations/casos/FIS-58.md"
  passa_para: "FIS-64 (importação dos XML no Domínio) e a apuração do mês conforme o regime"
  executora: ac-notas-fiscais
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, meio, preparo, entrega, ato_externo, evidencia, casos_de_borda, passa_para]
---

# FIS-58 · POP | Download do XML no Bling

> **Como a IA ajuda neste POP:** depois do ok da contadora, a IA exporta o XML no Bling pelo navegador dela (receita `portais/bling-xml.md`) e confere o ZIP com `ler_nfe.py`: emitente, competência, canceladas, inutilizadas, buracos na numeração e total.

## Passo a passo (texto do POP da Day)

> **Objetivo:** baixar no Bling o XML das notas da competência desejada.

### Informações do processo

- **Processo:** Download do XML das notas emitidas no Bling
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Mensal
- **Quando usar:** quando precisar do XML das notas (NFC-e) emitidas pelo cliente no Bling, por competência
- **Sistemas e portais:** Bling
- **Fonte:** PDF - POP MANUAL DE BAIXAR XML BLING.pdf · Contabilidade Estruturada, Aula 12 (Fiscal parte 1); POP\_BAIXAR\_XML\_BLING.pdf · POP do Fiscal que já estava no Notion

---

### Passo a passo

1. Acessar o link [https://www.bling.com.br/dashboard](https://www.bling.com.br/dashboard).
2. Preencher o acesso: **Usuário ou e-mail** e **Senha**.
3. Ir em **Vendas** → **Nota Fiscal de Consumidor Eletrônica (NFC-e)**.
4. Do lado direito da tela, clicar em **Exportar XML**.
   - O mesmo menu também traz **Importar XML** e **Inutilizar numeração**.
5. Selecionar a competência desejada (**Data Inicial** e **Data Final**) e, por fim, clicar em **Download**.
   - Na janela de exportação também aparecem o campo **Loja** e as opções **Exportar NFes Canceladas** e **Exportar Cartas de Correção**.

---

> **Critério de conclusão:** o XML da competência selecionada foi baixado pelo botão Download.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · Aula 12 (Fiscal parte 1)
