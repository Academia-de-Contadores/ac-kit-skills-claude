---
arquivo:
  formato: xml
  extensao: xml
  encoding: utf-8
importacao:
  menu: "Utilitários > Importação > Importação Padrão > NFS-e (opção do padrão nacional; NFS-e Arquivo XML - ABRASF para XML municipal no leiaute ABRASF)"
---

# Leiaute: lote de XML de NFS-e para a Importação Padrão (POP FIS-65)

O arquivo é o XML da NFS-e do padrão nacional (leiaute 1.01, namespace do
SPED, `fiscal:FIS-KB-007`), um por nota, baixado do Emissor Nacional (FIS-63)
ou do portal municipal (FIS-56, FIS-57). O lote é montado por
`scripts/organizar_xml.py` desta executora. Importação de NFS-e no Domínio:
`softwares:DOM-130`; erro de relação de acumulador no padrão nacional:
`softwares:DOM-101` (não abertas na base). O POP da Day usa a opção ABRASF; o
XML municipal no leiaute ABRASF não é lido pelo script e a contadora confere a
quantidade pelo relatório do portal.

| Ordem | Campo | Tipo | Tamanho | Obrigatório | Formato | De onde vem |
|---|---|---|---|---|---|---|
| 1 | infNFSe/nNFSe | numero | 13 | sim | | entrada.xml |
| 2 | infDPS/dCompet | data | 10 | sim | aaaa-mm-dd | entrada.xml |
| 3 | emit/CNPJ (prestador) | numero | 14 | sim | | entrada.xml |
| 4 | toma/CNPJ ou toma/CPF | numero | 14 | não | | entrada.xml |
| 5 | serv/cServ/cTribNac | numero | 6 | sim | | entrada.xml |
| 6 | valores/vServPrest/vServ | valor | 15,2 | sim | ponto | entrada.xml |

Serviço prestado: o prestador é o cliente (`cliente.cnpj`). XML com outro
prestador é serviço tomado ou de outra empresa e fica fora do lote.
