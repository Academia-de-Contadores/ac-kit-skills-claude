---
pop: FIS-69
pop_conferido_por: pendente
skill: ac-portais-governo
cliente: "Comércio Fictício de Utilidades Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T16:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/parcelas.csv"
    sha256: "192773296383f57be125cc99a9730d1411d4bb76b9a93a3f9ce8aa85a65cf42f"
    documento: "tabela de controle das parcelas (negociação, modalidade, situação da conta, parcela, vencimento, valor, pagamento)"
  - arquivo: "entradas/pedido-parcela.md"
    sha256: "3890011fd2b752d61e54d74b5c467f22e30765185669e776291573bf29da0a7c"
    documento: "mês da parcela a emitir: 2026-11"
produzidos: [conferencia-parcelas.json, parcelas-atualizadas.csv, roteiro.md, roteiro.json, mensagem-cliente.md]
fontes:
  - id: "comum:RFB-28"
    verificado_em: "2026-11-30"
  - id: "softwares:ECAC-06"
    verificado_em: "2026-11-30"
  - id: "softwares:ECAC-04"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "LACUNA DE FONTE OFICIAL: a norma do parcelamento e da transação na PGFN e as regras de rescisão não estão na base; vencimento e situação vêm da tela"
bloqueios: []
---
# FIS-69 Parcela do parcelamento da dívida ativa · Comércio Fictício de Utilidades Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; regras da PGFN sem fonte na base)

> Exemplo fictício. Nenhum dado real (CNPJ e CPF com dígito verificador inválido de
> propósito). Gerado com os scripts da skill.

## Entradas

| Documento da ficha | Arquivo | sha256 (início) |
|---|---|---|
| tabela de controle das parcelas (negociação, modalidade, situação... | `entradas/parcelas.csv` | `192773296383` |
| mês da parcela a emitir: 2026-11 | `entradas/pedido-parcela.md` | `3890011fd2b7` |

## O que foi produzido

- `conferencia-parcelas.json` (`controle_parcelas.py conferir`): conta deferida, parcelas 1 a 3 pagas, próxima parcela 4.
- `roteiro.md` e `roteiro.json` (receita `portais/fis-69-parcelamento-divida-ativa.md`, modo guiado): estado `aguardando_ok`.
- `parcelas-atualizadas.csv` (`controle_parcelas.py registrar`): parcela 4, vencimento 30/11/2026, R$ 412,90 lidos da guia.
- `mensagem-cliente.md`: rascunho.

## Conferências

| Item | Documento | Script | Situação |
|---|---|---|---|
| Negociação 9990001 | Deferida | conta deferida | OK |
| Parcelas anteriores | 1 a 3 pagas | sem atraso | OK |
| Parcela do mês | 4 | próxima parcela 4 | OK |
| Guia emitida pela contadora | R$ 412,90, vence 30/11/2026 | registrada | OK |

## Fontes

- `comum:RFB-28`: IN RFB 2.320/2026, art. 13: vedada automação no e-CAC, porta de entrada do sistema da PGFN; modo guiado
- `softwares:ECAC-06`: Termo de Uso da RFB, item 7.2.2: bots e scrapers vedados
- `softwares:ECAC-04`: lista de serviços do e-CAC: dívida ativa da União, pagamento e parcelamento (LACUNA DE FONTE OFICIAL: a norma do parcelamento e da transação na PGFN e as regras de rescisão não estão na base; vencimento e situação vêm da tela)

## Pendências e lacunas

- Juros e valor da parcela vêm da tela (o script não calcula).
- Pagamento depois do ok da contadora e do cliente.

## Para a contadora decidir

1. Emitir a guia no e-CAC pela receita (modo guiado).
2. Dar o ok para a mensagem ao cliente.

## Estado final

COM RESSALVA: POP ainda não conferido pela Day; regras da PGFN sem fonte na base.
