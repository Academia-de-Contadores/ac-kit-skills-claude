---
arquivo:
  formato: xml
  extensao: xml
  encoding: utf-8
importacao:
  menu: "Utilitários > Importação > Importação Padrão > NF-e Arquivo XML (quadro Importar: Todos)"
---

# Leiaute: lote de XML de NF-e para a Importação Padrão (POP FIS-64)

O arquivo é o próprio XML da NF-e modelo 55 (leiaute 4.00 da SEFAZ,
`fiscal:FIS-KB-057`; manual `fiscal:FIS-KB-058`), um por nota, mais os eventos
de cancelamento. O lote é montado por `scripts/organizar_xml.py` desta
executora (pastas `entrada/`, `saida/` e `canceladas/` e zip). Importação
Padrão do Domínio: `softwares:DOM-15` e `softwares:DOM-34` (não abertas na
base); o caminho do menu e as opções do quadro Importar vêm do POP.

Campos que a conferência lê em cada XML (não se digita nada):

| Ordem | Campo | Tipo | Tamanho | Obrigatório | Formato | De onde vem |
|---|---|---|---|---|---|---|
| 1 | infNFe/@Id (chave de acesso) | texto | 47 | sim | | entrada.xml |
| 2 | ide/mod (55) | numero | 2 | sim | | entrada.xml |
| 3 | ide/serie | numero | 3 | sim | | entrada.xml |
| 4 | ide/nNF | numero | 9 | sim | | entrada.xml |
| 5 | ide/dhEmi | data | 25 | sim | aaaa-mm-dd | entrada.xml |
| 6 | emit/CNPJ | numero | 14 | sim | | entrada.xml |
| 7 | dest/CNPJ ou dest/CPF | numero | 14 | não | | entrada.xml |
| 8 | total/ICMSTot/vNF | valor | 15,2 | sim | ponto | entrada.xml |
| 9 | protNFe/infProt/cStat (100 ou 150) | numero | 3 | sim | | entrada.xml |
| 10 | procEventoNFe: tpEvento 110111 (cancelamento) | numero | 6 | não | | entrada.xml |

Entrada e saída: pelo CNPJ do cliente (`cliente.cnpj`) no emitente ou no
destinatário. NFC-e (modelo 65) e CT-e ficam fora deste lote.
