---
pop: FIS-58
pop_conferido_por: pendente
skill: ac-notas-fiscais
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T16:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/pedido-xml.csv"
    sha256: e7e46034b4c4b630dd31b4f7a143b6061950bda126f9716a603f796f0ef72638
    documento: "competência e loja"
produzidos:
  - "xml/Cancelamento-NFCe-103.xml"
  - "xml/Inutilizacao-105.xml"
  - "xml/NFCe-101.xml"
  - "xml/NFCe-102.xml"
  - "xml/NFCe-103.xml"
  - "xml/NFCe-104.xml"
  - "xml/NFCe-106.xml"
  - conferencia-xml.json
fontes:
  - id: "fiscal:FIS-KB-057"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-058"
    verificado_em: "2026-11-30"
  - id: "softwares:BLI-13"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas: []
bloqueios: []
---
# FIS-58 Download do XML no Bling · Comércio Fictício Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day)

> Exemplo fictício. Nenhum dado real (CNPJ e CPF com dígito verificador inválido de
> propósito). Gerado com os scripts da skill.

## Entradas

| Documento da ficha | Arquivo | sha256 (início) |
|---|---|---|
| competência e loja | `entradas/pedido-xml.csv` | `e7e46034b4c4` |

## O que foi produzido

- `xml/`: 5 NFC-e, o evento de cancelamento da 103 e a inutilização da 105, exportados do Bling pela IA no navegador da contadora (Vendas > NFC-e > Exportar XML, 01/11 a 30/11/2026, com canceladas e cartas de correção). No exemplo os arquivos estão soltos; na carteira real fica o ZIP.
- `conferencia-xml.json` (`ler_nfe.py conferir --modelo 65`).

## Conferências

| Item | Documento | Script | Situação |
|---|---|---|---|
| Emitente | Comércio Fictício 22.333.444/0001-00 | todas as notas | OK |
| Competência | 11/2026 | datas de 03/11 a 28/11 | OK |
| Numeração série 1 | 101 a 106 | 105 inutilizada, sem buraco | OK |
| Canceladas | 103 (evento 110111, cStat 135) | 1 | OK, fora do total |
| Total das autorizadas | 4 notas | R$ 500,00 | OK |

## Fontes

- `fiscal:FIS-KB-057`: esquemas XSD da NF-e e NFC-e (tags lidas por `ler_nfe.py`).
- `fiscal:FIS-KB-058`: MOC da NF-e (cStat 100 autorizada, evento 110111 cancelamento, inutilização).
- `softwares:BLI-13`: exportar XML no Bling por loja e período, com canceladas e cartas de correção.

## Pendências e lacunas

- A tela de exportação da NF-e modelo 55 no Bling não está no POP: conferir na primeira execução.

## Para a contadora decidir

1. Liberar o ZIP para a importação no Domínio (FIS-64).

## Estado final

COM RESSALVA: a ficha do FIS-58 ainda está pendente de conferência da Day. XML conferido sem pendência.
