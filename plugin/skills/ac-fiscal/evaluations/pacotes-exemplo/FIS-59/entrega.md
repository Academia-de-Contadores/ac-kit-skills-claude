---
pop: FIS-59
pop_conferido_por: pendente
skill: ac-notas-fiscais
cliente: "Maria Fictícia Serviços de Beleza"
competencia: "2026-11"
gerado_em: "2026-11-30T16:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/pedido-mei-2026-11.csv"
    sha256: f8f6e387cd4d171e2fc427a85ad2cb9fcca5f789dd3dddf5968f6e5800415baa
    documento: "pedido da nota: tomador (CPF ou CNPJ e nome), serviço, descrição, valor, data e local da prestação"
  - arquivo: "entradas/cliente.json"
    sha256: e545752980715b6ba280d954f49e1f94f5a8907e2ab923f0ee9025399ce6264d
    documento: "cadastro do MEI: CNPJ, município, razão social e serviços com código de tributação nacional e NBS"
  - arquivo: "entradas/faturamento-mei-2026.csv"
    sha256: "560c452837ac4b210fbe470d106d3eeb01e5388acf6c77a509bef49cb0a506c1"
    documento: "faturamento do ano até a nota, por mês"
produzidos:
  - rascunho.json
  - "notas/NFSe-7-M1.xml"
  - conferencia-xml.json
fontes:
  - id: "fiscal:FIS-KB-001"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-005"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-007"
    verificado_em: "2026-11-30"
  - id: "softwares:ECAC-06"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-150"
    verificado_em: "2026-11-30"
reverificar_em: "2026-12-07"
ressalvas:
  - "DANFS-e não faz parte deste exemplo fictício; na carteira real, salvar o PDF ao lado do XML"
bloqueios: []
---
# FIS-59 Emissão de NFS-e do MEI · Maria Fictícia Serviços de Beleza · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day)

> Exemplo fictício. Nenhum dado real (CNPJ e CPF com dígito verificador inválido de
> propósito). Gerado com os scripts da skill.

## Entradas

| Documento da ficha | Arquivo | sha256 (início) |
|---|---|---|
| pedido da nota | `entradas/pedido-mei-2026-11.csv` | `f8f6e387cd4d` |
| cadastro do MEI | `entradas/cliente.json` | `e54575298071` |
| faturamento do ano até a nota, por mês | `entradas/faturamento-mei-2026.csv` | `560c452837ac` |

## O que foi produzido

- `rascunho.json` (`nota_mei.py rascunho` e `aprovar`): nota M1 `pronta`, limite do ano e o ok da Contadora Fictícia em 20/11/2026 17:40. A execução registra número e chave lidos do XML.
- `notas/NFSe-7-M1.xml`: XML baixado do Emissor Nacional (fictício, homologação), depois de a IA emitir no navegador da contadora e conferir o resumo da tela.
- `conferencia-xml.json` (`ler_nfse_nacional.py conferir`).

## Conferências

| Item | Documento | Script | Situação |
|---|---|---|---|
| Teto do MEI 2026 | `dados/teto-mei-2026.json` | R$ 81000.00 | fonte `fiscal:FIS-KB-001` |
| Faturamento jan a out + nota | R$ 60000.00 + R$ 1500.00 | R$ 61500.00 (75.9%) | dentro |
| Resumo da tela | tomador 00.000.000/0004-00, 060101, R$ 1.500,00 | rascunho | OK |
| XML da NFS-e 7 | tomador, código, NBS, descrição, valor, data | rascunho aprovado | OK |

## Fontes

- `fiscal:FIS-KB-001`: LC 123, art. 18-A: teto do MEI de 2026 (R$ 81.000,00).
- `fiscal:FIS-KB-005`: LC 238/2026: tetos de 2027 e 2028.
- `fiscal:FIS-KB-007`: XSD da NFS-e (tags lidas na conferência).
- `softwares:ECAC-06` e `fiscal:FIS-KB-150`: Termo de Uso da RFB, item 7.2.2; automação no Emissor Nacional por decisão da AC de 30/11/2026.

## Pendências e lacunas

- DANFS-e não faz parte deste exemplo fictício; na carteira real, salvar o PDF ao lado do XML.
- O leiaute muda com a NT 009 em 07/12/2026: refazer o roteiro de telas antes da primeira emissão depois dessa data.

## Para a contadora decidir

1. Lançar R$ 1.500,00 no faturamento de 11/2026 da cliente (FIS-03).

## Estado final

COM RESSALVA: a ficha do FIS-59 ainda está pendente de conferência da Day. Nota emitida depois do ok, resumo e XML conferidos com o rascunho.
