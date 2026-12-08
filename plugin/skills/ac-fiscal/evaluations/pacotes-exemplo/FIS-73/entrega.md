---
pop: FIS-73
pop_conferido_por: pendente
skill: ac-fiscal
cliente: "Comércio Fictício de Utilidades Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T16:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/parcelas.csv"
    sha256: "2f982ef9d31bc8d24915614324517950972acaaed33f20200d958e1252e7fbdb"
    documento: "tabela de controle das parcelas (negociação, modalidade, situação da conta, parcela, vencimento, valor, pagamento)"
  - arquivo: "entradas/pedido-parcela.md"
    sha256: "3890011fd2b752d61e54d74b5c467f22e30765185669e776291573bf29da0a7c"
    documento: "mês da parcela: 2026-11"
  - arquivo: "entradas/demonstrativo-tela.md"
    sha256: df76f9817d450ef0b79ca6221d44a29dc7ba4923be2cdc1560c0f0c626c1390f
    documento: "valor do principal da parcela informado no demonstrativo"
produzidos: [conferencia-parcelas.json, parcelas-atualizadas.csv, checklist-preparado.json, mensagem-cliente.md]
fontes:
  - id: "softwares:ECAC-04"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-28"
    verificado_em: "2026-11-30"
  - id: "softwares:ECAC-06"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "LACUNA DE FONTE OFICIAL: a Lei 12.996/2014 e as regras de rescisão não estão na base; o aviso de rescisão e o valor vêm da tela"
bloqueios: []
---
# FIS-73 DARF do parcelamento da Lei 12.996/2014 · Comércio Fictício de Utilidades Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; Lei 12.996/2014 fora da base)

> Exemplo fictício. Nenhum dado real (CNPJ e CPF com dígito verificador inválido de
> propósito). Gerado com os scripts da skill.

## Entradas

| Documento da ficha | Arquivo | sha256 (início) |
|---|---|---|
| tabela de controle das parcelas (negociação, modalidade, situação... | `entradas/parcelas.csv` | `2f982ef9d31b` |
| mês da parcela: 2026-11 | `entradas/pedido-parcela.md` | `3890011fd2b7` |
| valor do principal da parcela informado no demonstrativo | `entradas/demonstrativo-tela.md` | `df76f9817d45` |

## O que foi produzido

- `conferencia-parcelas.json` (`controle_parcelas.py conferir`): conta deferida, parcelas 142 a 144 pagas, próxima 145.
- `checklist-preparado.json` (`preparar_checklist.py montar` com `checklists/FIS-73.md`): 9 passos; o único ato externo é da contadora.
- `parcelas-atualizadas.csv` (`controle_parcelas.py registrar`): parcela 145, R$ 455,60, vencimento 30/11/2026.
- `mensagem-cliente.md`: rascunho.

## Conferências

| Item | Documento | Script | Situação |
|---|---|---|---|
| Modalidade | Previdenciários (PGFN), Lei 12.996/2014 | tabela | OK |
| Parcelas anteriores | 142 a 144 pagas | sem atraso | OK |
| Parcela do mês | 145 | próxima 145 | OK |
| Principal lido na tela | R$ 380,00 | igual à leitura | OK |
| DARF emitido pela contadora | R$ 455,60, vence 30/11/2026 | registrado | OK |

## Fontes

- `softwares:ECAC-04`: lista de serviços do e-CAC: pagamentos e parcelamentos, onde fica o parcelamento especial da Lei 12.996/2014 (LACUNA DE FONTE OFICIAL: a Lei 12.996/2014 e as regras de rescisão não estão na base; o aviso de rescisão e o valor vêm da tela)
- `comum:RFB-28`: IN RFB 2.320/2026, art. 13: vedada automação nos serviços digitais da RFB; a contadora faz
- `softwares:ECAC-06`: Termo de Uso da RFB, item 7.2.2: bots e scrapers vedados

## Pendências e lacunas

- O valor corrigido vem da tela; o script não calcula juros.
- Antecipação de parcelas fica fora deste checklist.

## Para a contadora decidir

1. Emitir o DARF no e-CAC pelo checklist.
2. Dar o ok para a mensagem ao cliente.

## Estado final

COM RESSALVA: POP ainda não conferido pela Day; Lei 12.996/2014 fora da base.
