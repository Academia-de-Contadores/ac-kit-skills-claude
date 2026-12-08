---
pop: FIS-56
pop_conferido_por: pendente
skill: ac-notas-fiscais
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T16:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/pedido-xml.csv"
    sha256: "3b8f77db07f0c66e9daafc938378cc3cc9cbd90b0e97ff07077d27a277f51d68"
    documento: "exercício e mês das notas pedidas, anteriores à migração"
produzidos:
  - "xml/NFSe-ISS-Curitiba-2025-10.xml"
  - inventario.json
fontes:
  - id: "fiscal:FIS-KB-024"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-23"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-010"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "LACUNA DE FONTE OFICIAL: leiaute do XML do portal do ISS de Curitiba não está na base; arquivo só inventariado, valores conferidos pela contadora no relatório do portal"
bloqueios: []
---
# FIS-56 Download do XML das notas de serviço em Curitiba · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; leiaute municipal sem fonte na base)

> Exemplo fictício. Nenhum dado real (CNPJ e CPF com dígito verificador inválido de
> propósito). Gerado com os scripts da skill.

## Entradas

| Documento da ficha | Arquivo | sha256 (início) |
|---|---|---|
| exercício e mês das notas pedidas, anteriores à migração | `entradas/pedido-xml.csv` | `3b8f77db07f0` |

## O que foi produzido

- `xml/NFSe-ISS-Curitiba-2025-10.xml`: arquivo baixado pela contadora no portal do ISS de Curitiba (modo guiado: ela fez o login e clicou; a IA guiou pela receita).
- `inventario.json` (`inventario_xml.py`): sha256 do arquivo, 3 elementos de nota, CNPJ do cliente encontrado.

## Conferências

| Item | Documento | Script | Situação |
|---|---|---|---|
| Competência pedida | 2025-10, anterior à migração | receita | OK: portal antigo é o caminho |
| Tela seguida | **NFS-e** > **Pesquisar NFS-e emitidas/Cancelar NFS-e** > Exercício 2025, Mês 10 > **Gerar Arquivo XML** | receita | OK |
| Quantidade de notas | cliente: 3 | XML: 3 | OK |
| CNPJ do cliente no arquivo | 11222333000100 | encontrado | OK |
| Soma dos valores (leitura manual do exemplo) | R$ 7500.00 | não lido pelo script | sem leiaute oficial |

## Fontes

- `fiscal:FIS-KB-024`: município aderente ao Emissor Nacional (notas novas saem por ele).
- `comum:RFB-23`: Res. CGSN 191/2026 (Simples só pelo Emissor Nacional desde 01/11/2026); texto da 191 não lido na base.
- `fiscal:FIS-KB-010`: índice da legislação tributária de Curitiba, com as portarias da NFS-e Nacional.

## Pendências e lacunas

- LACUNA DE FONTE OFICIAL: leiaute do XML do portal municipal (fiscal:FIS-KB-053 (manuais do ISS de Curitiba, não abertos)). O arquivo foi só inventariado; nenhum campo de nota foi lido pelo script.
- Uso do portal em modo guiado até a Day confirmar (aviso do POP).

## Para a contadora decidir

1. Conferir os valores das notas no relatório do portal antes de usar o XML na retificação.
2. Confirmar se o escritório ainda usa este portal para notas antigas (decide o modo navegador).

## Estado final

COM RESSALVA: a ficha está pendente de conferência da Day e o leiaute municipal não tem fonte na base. Arquivo baixado, com sha256 e quantidade conferida.
