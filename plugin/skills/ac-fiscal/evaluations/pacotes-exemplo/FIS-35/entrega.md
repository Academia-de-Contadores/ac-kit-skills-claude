---
pop: FIS-35
pop_conferido_por: pendente
skill: ac-fiscal
cliente: "Comércio Fictício de Utilidades Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T16:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/notas-tomadas-2026-11.csv"
    sha256: "51f4675e7fcb67cfdc6909ccc66c3e82db6e9b1209708a9b208549eabcae7325"
    documento: "planilha das notas tomadas com retenção (prestador, série, número, data, valor bruto, base, retenção, obra, CPRB, Simples)"
  - arquivo: "entradas/pedido.md"
    sha256: a232cd7d806500d22e5d2cbe709bfd946e5c321bf8cc4de7332a627d0783c661
    documento: "competência: 2026-11"
  - arquivo: "entradas/cadastro-reinf.csv"
    sha256: "3ecee6260ad38742bafc7526b91edbb9af9a7b37eb6d02b01cd0942a11fecca1"
    documento: "dados do administrador do tomador para o cadastro na EFD-Reinf (CPF, nome, telefone, e-mail)"
produzidos: [quadro-reinf.json, checklist-preparado.json]
fontes:
  - id: "dp:dp-008"
    verificado_em: "2026-11-30"
  - id: "dp:dp-042"
    verificado_em: "2026-11-30"
  - id: "dp:dp-103"
    verificado_em: "2026-11-30"
  - id: "comum:dp-030"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-28"
    verificado_em: "2026-11-30"
  - id: "softwares:ECAC-06"
    verificado_em: "2026-11-30"
reverificar_em: "2027-01-04"
ressalvas:
  - "LACUNA DE FONTE OFICIAL: a tabela do tipo de serviço da EFD-Reinf não está na base; a contadora escolhe no programa"
bloqueios: []
---
# FIS-35 Guia do INSS do tomador (Reinf e DCTFWeb) · Comércio Fictício de Utilidades Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; tipo de serviço da Reinf sem fonte na base)

> Exemplo fictício. Nenhum dado real (CNPJ e CPF com dígito verificador inválido de
> propósito). Gerado com os scripts da skill.

## Entradas

| Documento da ficha | Arquivo | sha256 (início) |
|---|---|---|
| planilha das notas tomadas com retenção (prestador, série, número,... | `entradas/notas-tomadas-2026-11.csv` | `51f4675e7fcb` |
| competência: 2026-11 | `entradas/pedido.md` | `a232cd7d8065` |
| dados do administrador do tomador para o cadastro na EFD-Reinf... | `entradas/cadastro-reinf.csv` | `3ecee6260ad3` |

## O que foi produzido

- `quadro-reinf.json` (`conferir_retencao_inss.py`): prestador, nota, base e retenção do evento do mês.
- `checklist-preparado.json` (`preparar_checklist.py montar` com `checklists/FIS-35.md`): 14 passos, 0 pendência(s); os passos de ato externo são da contadora.

## Conferências

| Item | Documento | Script | Situação |
|---|---|---|---|
| Nota 128 da Limpeza Fictícia (44.555.666/0001-00) | base R$ 5.000,00, retenção R$ 550,00 | 11% = R$ 550,00 | OK |
| Obra de construção civil | não | não | OK |
| Prestador na CPRB ou no Simples | não | não | OK |
| Competência | 11/2026 | data 10/11/2026 | OK |
| Total da retenção (valor da guia esperada) | R$ 550,00 | R$ 550,00 | OK |

## Fontes

- `dp:dp-008`: Lei 8.212/1991, art. 31: retenção de 11% do valor bruto da nota na cessão de mão de obra (a página do Planalto não abriu deste ambiente; percentual na tabela datada dados/retencao-inss-2026.json)
- `dp:dp-042`: IN RFB 2.110/2022: serviços sujeitos à retenção, base, deduções e dispensas (não lida nesta frente; deduções e dispensas ficam com a contadora)
- `dp:dp-103`: EFD-Reinf: manual do usuário (cadastro do contribuinte, evento de serviços tomados, fechamento)
- `comum:dp-030`: DCTFWeb: manual de orientação (vinculação dos débitos e emissão do DARF)
- `comum:RFB-28`: IN RFB 2.320/2026, art. 13: vedada automação no e-CAC; a contadora faz
- `softwares:ECAC-06`: Termo de Uso da RFB, item 7.2.2: bots e scrapers vedados nos serviços digitais da RFB

## Pendências e lacunas

- O tipo de serviço da Reinf é escolhido pela contadora na tabela do programa (sem fonte na base).
- O DARF fica para depois que a contadora transmitir; a IA confere o valor com o quadro.

## Para a contadora decidir

1. Lançar o evento, assinar e enviar no e-CAC pelo checklist.
2. Fechar a Reinf e transmitir a DCTFWeb.
3. Emitir o DARF e mandar o PDF para a conferência.

## Estado final

COM RESSALVA: POP ainda não conferido pela Day; tipo de serviço da Reinf sem fonte na base.
