---
pop: FIS-65
pop_conferido_por: pendente
skill: ac-dominio-operador
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T16:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/NFSe-42.xml"
    sha256: "90b0fcce43cc83ee229e0239a7850cf37dcb01de500d3de966418b21b3aa02a7"
    documento: "arquivo XML das NFS-e de serviço prestado da competência, baixado do ISS ou do Emissor Nacional (FIS-56, FIS-57 ou FIS-63) (arquivo NFSe-42.xml)"
  - arquivo: "entradas/NFSe-43.xml"
    sha256: "272789b64ebf6436f45500310692d9dc312cc335a109d0ae3f855e9887438bfa"
    documento: "arquivo XML das NFS-e de serviço prestado da competência, baixado do ISS ou do Emissor Nacional (FIS-56, FIS-57 ou FIS-63) (arquivo NFSe-43.xml)"
  - arquivo: "entradas/NFSe-44.xml"
    sha256: "589635fa20aa3705ad0c4b2f77e01a6bfb8c7b0a2172f287ff6ee93fa88a5a07"
    documento: "arquivo XML das NFS-e de serviço prestado da competência, baixado do ISS ou do Emissor Nacional (FIS-56, FIS-57 ou FIS-63) (arquivo NFSe-44.xml)"
  - arquivo: "entradas/notas-esperadas.csv"
    sha256: "5bad8add33bdb8f49ee4e9880cbea129ab0ed4ddd564ec9a7b9b25eba7a19c7f"
    documento: "relação das notas esperadas"
produzidos:
  - "lote/resumo.csv"
  - "lote/resumo.json"
  - "lote/saida/NFSe-42.xml"
  - "lote/saida/NFSe-43.xml"
  - "lote/saida/NFSe-44.xml"
  - conferencia-esperadas.json
fontes:
  - id: "fiscal:FIS-KB-007"
    verificado_em: "2026-11-30"
  - id: "softwares:DOM-130"
    verificado_em: "2026-11-30"
  - id: "softwares:DOM-101"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "XML no padrão nacional, não ABRASF: a contadora usa a opção do padrão nacional na importação"
bloqueios: []
---
# FIS-65 Importação das NFS-e no Domínio · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; XML no padrão nacional)

> Exemplo fictício. Nenhum dado real (CNPJ e CPF com dígito verificador inválido de
> propósito). Gerado com os scripts da skill.

## Entradas

| Documento da ficha | Arquivo | sha256 (início) |
|---|---|---|
| arquivo XML das NFS-e de serviço prestado da competência, baixado... | `entradas/NFSe-42.xml` | `90b0fcce43cc` |
| arquivo XML das NFS-e de serviço prestado da competência, baixado... | `entradas/NFSe-43.xml` | `272789b64ebf` |
| arquivo XML das NFS-e de serviço prestado da competência, baixado... | `entradas/NFSe-44.xml` | `589635fa20aa` |
| relação das notas esperadas | `entradas/notas-esperadas.csv` | `5bad8add33bd` |

## O que foi produzido

- `lote/` (`organizar_xml.py organizar` da ac-dominio-operador): NFS-e separadas, `resumo.json` e `resumo.csv`. O zip `importacao-2026-11.zip` (sha256 no `resumo.json`) fica na pasta do escritório; no exemplo ele não entra (o `.gitignore` da skill exclui `*.zip`).
- `conferencia-esperadas.json`: quantidade do lote contra a relação esperada.
- O caminho do zip no `resumo.json` foi trocado por um caminho relativo à pasta do pacote.

## Conferências

| Item | Documento | Script | Situação |
|---|---|---|---|
| CNPJ do prestador | 11.222.333/0001-00 | todas as notas | OK |
| Notas de serviço prestado | 42, 43 e 44 | 3 notas | OK |
| Total de serviços | R$ 6.700,00 | R$ 6700.00 | OK |
| Relação esperada | 3 notas | faltam nenhuma | OK |
| Leiaute | padrão nacional | lido pelo script | a contadora usa a opção do padrão nacional |

## Fontes

- `fiscal:FIS-KB-007`: NFS-e Nacional: documentação atual (leiaute do XML que o organizar_xml.py lê)
- `softwares:DOM-130`: Central de Soluções 9176: como importar as NFS-e no Domínio (título visto em resultado de busca; página não aberta no levantamento: o menu do leiaute vem do POP da Day)
- `softwares:DOM-101`: Central de Soluções 13120: erro de relação de acumulador na importação da NFS-e padrão nacional

## Pendências e lacunas

- XML no padrão nacional, não ABRASF: a contadora usa a importação do padrão nacional no Domínio.
- Se o Domínio acusar falta de relação de acumulador para a tributação do ISS, a contadora cadastra (softwares:DOM-101).

## Para a contadora decidir

1. Importar o lote na tela de NFS-e do leiaute.
2. Conferir o relatório de importação com o total de R$ 6.700,00.

## Estado final

COM RESSALVA: POP ainda não conferido pela Day; XML no padrão nacional.
