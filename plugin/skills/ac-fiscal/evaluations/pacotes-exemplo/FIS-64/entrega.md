---
pop: FIS-64
pop_conferido_por: pendente
skill: ac-dominio-operador
cliente: "Comércio Fictício de Utilidades Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T16:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/Cancelamento-NFe-202.xml"
    sha256: "8dea8c7d73f492869503a9c61d35de12e891f2887ae1c5be491f8b1962bd8a70"
    documento: "arquivos XML das NF-e do período (entrada e saída), exportados do emissor ou do sistema do cliente, em pasta com o nome da competência (arquivo Cancelamento-NFe-202.xml)"
  - arquivo: "entradas/NFe-entrada-9001.xml"
    sha256: "4e8c0aa22d43c6f87675dede2a152bbbcfc15a0472e85a9d738f1c786ad84af1"
    documento: "arquivos XML das NF-e do período (entrada e saída), exportados do emissor ou do sistema do cliente, em pasta com o nome da competência (arquivo NFe-entrada-9001.xml)"
  - arquivo: "entradas/NFe-saida-201.xml"
    sha256: "672e98e012a6598a0b82a08dd2e16ec8bacc1efca7546c1276f388a313b3cc93"
    documento: "arquivos XML das NF-e do período (entrada e saída), exportados do emissor ou do sistema do cliente, em pasta com o nome da competência (arquivo NFe-saida-201.xml)"
  - arquivo: "entradas/NFe-saida-202.xml"
    sha256: c414dcb03057d1fe1aae53eaec40f1a3cdc16037dbe5f07b370f7676712dd621
    documento: "arquivos XML das NF-e do período (entrada e saída), exportados do emissor ou do sistema do cliente, em pasta com o nome da competência (arquivo NFe-saida-202.xml)"
  - arquivo: "entradas/notas-esperadas.csv"
    sha256: c1021635500fb860d1b054725d217120f47cc2b6f02deb93873662421442c1ca
    documento: "relação das notas esperadas para conferir a quantidade"
produzidos:
  - "lote/canceladas/NFe-saida-202.xml"
  - "lote/canceladas/evento-Cancelamento-NFe-202.xml"
  - "lote/entrada/NFe-entrada-9001.xml"
  - "lote/resumo.csv"
  - "lote/resumo.json"
  - "lote/saida/NFe-saida-201.xml"
  - conferencia-esperadas.json
fontes:
  - id: "fiscal:FIS-KB-057"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-058"
    verificado_em: "2026-11-30"
  - id: "softwares:DOM-15"
    verificado_em: "2026-11-30"
  - id: "softwares:DOM-34"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "relatório de importação do Domínio fica para depois que a contadora importar o zip"
bloqueios: []
---
# FIS-64 Importação das NF-e no Domínio · Comércio Fictício de Utilidades Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; relatório de importação depois do ato da contadora)

> Exemplo fictício. Nenhum dado real (CNPJ e CPF com dígito verificador inválido de
> propósito). Gerado com os scripts da skill.

## Entradas

| Documento da ficha | Arquivo | sha256 (início) |
|---|---|---|
| arquivos XML das NF-e do período (entrada e saída), exportados do... | `entradas/Cancelamento-NFe-202.xml` | `8dea8c7d73f4` |
| arquivos XML das NF-e do período (entrada e saída), exportados do... | `entradas/NFe-entrada-9001.xml` | `4e8c0aa22d43` |
| arquivos XML das NF-e do período (entrada e saída), exportados do... | `entradas/NFe-saida-201.xml` | `672e98e012a6` |
| arquivos XML das NF-e do período (entrada e saída), exportados do... | `entradas/NFe-saida-202.xml` | `c414dcb03057` |
| relação das notas esperadas para conferir a quantidade | `entradas/notas-esperadas.csv` | `c1021635500f` |

## O que foi produzido

- `lote/` (`organizar_xml.py organizar` da ac-dominio-operador): `entrada/`, `saida/`, `canceladas/`, `resumo.json` e `resumo.csv`. O zip `importacao-2026-11.zip` (4 arquivos, sha256 no `resumo.json`) fica na pasta do escritório; no exemplo ele não entra (o `.gitignore` da skill exclui `*.zip`).
- `conferencia-esperadas.json`: quantidade do lote contra a relação esperada.
- O caminho do zip no `resumo.json` foi trocado por um caminho relativo à pasta do pacote.

## Conferências

| Item | Documento | Script | Situação |
|---|---|---|---|
| CNPJ do lote | 22.333.444/0001-00 | 0 notas de outro CNPJ | OK |
| Entrada | NF-e 9001 do fornecedor | 1 nota, R$ 3000.00 | OK |
| Saída autorizada | NF-e 201 | 1 nota, R$ 1200.00 | OK |
| Cancelada | NF-e 202 com evento | 1, fora dos totais | OK |
| Relação esperada | 3 notas (201, 202 e 9001) | 2 a importar, cancelada 202, faltam nenhuma | OK |

## Fontes

- `fiscal:FIS-KB-057`: Portal NF-e: esquemas XML (XSD) que o organizar_xml.py lê
- `fiscal:FIS-KB-058`: Portal NF-e: manual de orientação (MOC) e notas técnicas, inclusive o evento de cancelamento
- `softwares:DOM-15`: Central de Soluções 2095: formas de importação de notas na Escrita Fiscal
- `softwares:DOM-34`: Central de Soluções 1195: configuração da importação NF-e Arquivo XML (título visto no índice; página não aberta no levantamento: o menu do leiaute vem do POP da Day)

## Pendências e lacunas

- CFOP, NCM e CST das notas importadas ficam com a contadora.
- O relatório de importação do Domínio entra no pacote depois que a contadora importar.

## Para a contadora decidir

1. Importar o zip do lote em Utilitários > Importação > Importação Padrão > NF-e Arquivo XML (quadro Importar: Todos).
2. Conferir o relatório de importação e a classificação fiscal.

## Estado final

COM RESSALVA: POP ainda não conferido pela Day; relatório de importação depois do ato da contadora.
