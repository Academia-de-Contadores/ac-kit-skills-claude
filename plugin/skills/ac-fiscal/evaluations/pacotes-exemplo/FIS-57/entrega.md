---
pop: FIS-57
pop_conferido_por: pendente
skill: ac-notas-fiscais
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T16:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/pedido-xml.csv"
    sha256: "3554a73d77bf725595d08c7f97b596cbc5b6767eb542c7cd897f96a0dfc00733"
    documento: "exercício e mês das notas pedidas, anteriores à adesão ao Emissor Nacional"
produzidos:
  - "xml/NFSe-ISS-Online-SJP-2025-10.xml"
  - inventario.json
fontes:
  - id: "fiscal:FIS-KB-024"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-23"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "LACUNA DE FONTE OFICIAL: leiaute do XML do ISS Online de São José dos Pinhais não está na base; arquivo só inventariado, valores conferidos pela contadora no relatório do portal"
bloqueios: []
---
# FIS-57 Download do XML das notas de serviço em São José dos Pinhais · Comércio Fictício Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; leiaute municipal sem fonte na base)

> Exemplo fictício. Nenhum dado real (CNPJ e CPF com dígito verificador inválido de
> propósito). Gerado com os scripts da skill.

## Entradas

| Documento da ficha | Arquivo | sha256 (início) |
|---|---|---|
| exercício e mês das notas pedidas, anteriores à adesão ao Emissor Nacional | `entradas/pedido-xml.csv` | `3554a73d77bf` |

## O que foi produzido

- `xml/NFSe-ISS-Online-SJP-2025-10.xml`: arquivo baixado pela contadora no ISS Online de São José dos Pinhais (modo guiado: ela fez o login e clicou; a IA guiou pela receita).
- `inventario.json` (`inventario_xml.py`): sha256 do arquivo, 2 elementos de nota, CNPJ do cliente encontrado.

## Conferências

| Item | Documento | Script | Situação |
|---|---|---|---|
| Competência pedida | 2025-10, anterior à migração | receita | OK: portal antigo é o caminho |
| Tela seguida | **Competência atual** 10/2025 > **Alterar** > **Web Service** > **Exportar RPS/XML** > **Buscar Notas/XML** > ícone XML | receita | OK |
| Quantidade de notas | cliente: 2 | XML: 2 | OK |
| CNPJ do cliente no arquivo | 22333444000100 | encontrado | OK |
| Soma dos valores (leitura manual do exemplo) | R$ 1250.00 | não lido pelo script | sem leiaute oficial |

## Fontes

- `fiscal:FIS-KB-024`: município aderente ao Emissor Nacional (notas novas saem por ele).
- `comum:RFB-23`: Res. CGSN 191/2026 (Simples só pelo Emissor Nacional desde 01/11/2026); texto da 191 não lido na base.

## Pendências e lacunas

- LACUNA DE FONTE OFICIAL: leiaute do XML do portal municipal (fiscal:FIS-KB-049 (legislação e manual do ISS de São José dos Pinhais, não abertos)). O arquivo foi só inventariado; nenhum campo de nota foi lido pelo script.
- Uso do portal em modo guiado até a Day confirmar (aviso do POP).

## Para a contadora decidir

1. Conferir os valores das notas no relatório do portal antes de usar o XML na retificação.
2. Confirmar se o escritório ainda usa este portal para notas antigas (decide o modo navegador).

## Estado final

COM RESSALVA: a ficha está pendente de conferência da Day e o leiaute municipal não tem fonte na base. Arquivo baixado, com sha256 e quantidade conferida.
