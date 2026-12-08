---
pop: FIS-60
pop_conferido_por: pendente
skill: ac-notas-fiscais
cliente: "Maria Fictícia Serviços de Beleza"
competencia: "2026-11"
gerado_em: "2026-11-30T16:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/pedido-venda.csv"
    sha256: f43cd597ddcd98e807dd18b36c2b718a5972e625133742b3f6e547038c82bc2a
    documento: "pedido da venda: destinatário (documento, nome, endereço), produto, quantidade, valor unitário, pagamento e frete"
  - arquivo: "entradas/decisao-contadora.md"
    sha256: f0da1ad363df1e21636fcb0af9851d004a4fd73035f436107e8b18aced38d1e1
    documento: "decisão da contadora: CFOP, NCM, indicador da IE do destinatário e consumidor final"
  - arquivo: "entradas/cliente.json"
    sha256: e545752980715b6ba280d954f49e1f94f5a8907e2ab923f0ee9025399ce6264d
    documento: "cadastro do emitente: CNPJ, razão social e endereço"
produzidos:
  - rascunho-nfa-e.md
  - "notas/NFAe-12.xml"
  - conferencia-xml.json
fontes:
  - id: "fiscal:FIS-KB-057"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-058"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "cadastro da cliente sem atividade de comércio: a contadora confirmou a venda e decide se atualiza o cadastro"
  - "DANFE não faz parte deste exemplo fictício"
bloqueios: []
---
# FIS-60 Emissão de nota fiscal (NFA-e) na Receita Estadual do PR · Maria Fictícia Serviços de Beleza · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; cadastro sem atividade de comércio)

> Exemplo fictício. Nenhum dado real (CNPJ e CPF com dígito verificador inválido de
> propósito). Gerado com os scripts da skill.

## Entradas

| Documento da ficha | Arquivo | sha256 (início) |
|---|---|---|
| pedido da venda | `entradas/pedido-venda.csv` | `f43cd597ddcd` |
| decisão da contadora | `entradas/decisao-contadora.md` | `f0da1ad363df` |
| cadastro do emitente: CNPJ, razão social e endereço | `entradas/cliente.json` | `e54575298071` |

## O que foi produzido

- `rascunho-nfa-e.md`: o modelo `modelos/FIS-60-rascunho-nfa-e.md` preenchido com o pedido e a decisão da contadora, com o ok dela.
- `notas/NFAe-12.xml`: XML da NFA-e (fictício, homologação) baixado depois que a IA preencheu as abas no portal pelo navegador da contadora, conferiu o resumo e clicou em Emitir.
- `conferencia-xml.json` (`ler_nfe.py conferir --modelo 55`).

## Conferências

| Item | Documento | Script ou rascunho | Situação |
|---|---|---|---|
| Resumo da tela | 10 x R$ 45,00, CFOP 5102, total R$ 450,00 | rascunho aprovado | OK, emitida |
| XML: emitente e autorização | 33.444.555/0001-00, cStat 100 | `ler_nfe.py` | OK |
| XML: total | R$ 450,00 | rascunho R$ 450,00 | OK |

## Fontes

- `fiscal:FIS-KB-057`: esquemas XSD da NF-e modelo 55 (tags lidas por `ler_nfe.py`).
- `fiscal:FIS-KB-058`: MOC da NF-e (códigos dos campos: indicador da IE 9, presença 0, frete 9, pagamento 90).

## Pendências e lacunas

- O cadastro da cliente não tem atividade de comércio (`perfil.comercio: false`).
- A tela depois de Emitir (download do XML e do DANFE) não está no POP: conferida nesta execução fictícia, a Day confirma.
- DANFE não faz parte deste exemplo fictício.

## Para a contadora decidir

1. Atualizar o cadastro da cliente (`comercio: true`) se as vendas de produtos forem se repetir, e conferir a ocupação do MEI.
2. Salvar o DANFE ao lado do XML na carteira real.

## Estado final

COM RESSALVA: a ficha do FIS-60 ainda está pendente de conferência da Day e o cadastro da cliente não tem atividade de comércio. NFA-e emitida depois do ok e conferida.
