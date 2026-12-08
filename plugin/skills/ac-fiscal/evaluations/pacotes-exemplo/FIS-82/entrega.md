---
pop: FIS-82
pop_conferido_por: pendente
skill: ac-fiscal
cliente: "Comércio Fictício de Utilidades Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:23+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/servico.md"
    sha256: "45a39a51bc3a09c02c4ecb17a1971297a2d9e1935e6fe5758abca2d617f4558e"
    documento: "código do serviço na LC 116/2003 ou descrição do serviço da nota; se o serviço é prestado ou tomado"
produzidos: [ficha-retencao.md]
fontes:
  - id: "fiscal:FIS-KB-006"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-009"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-038"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-053"
    verificado_em: "2026-11-30"
  - id: "contabil:ctb-149"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "Tela da Econet a conferir na primeira execução"
bloqueios: []
---
# FIS-82 Consulta de serviço com retenção na Econet · Comércio Fictício de Utilidades Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; ficha pronta; decisão da contadora)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| código do serviço na LC 116/2003 ou descrição do serviço da nota; se o serviço é prestado ou tomado | `entradas/servico.md` |

## O que foi produzido

- `ficha-retencao.md`: preparado pela IA a partir do meio do POP (`portais/econet-retencao.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| Código do serviço | 7.10 | lista da LC 116 | OK |

## Fontes

- `fiscal:FIS-KB-006`: LC 116/2003: lista de serviços do ISS e local de incidência.
- `fiscal:FIS-KB-009`: lista de serviços da LC 116 em 6 dígitos (código de tributação nacional) para identificar o serviço.
- `fiscal:FIS-KB-038`: Soluções de Consulta Cosit e Pareceres Normativos para dúvida de retenção ou de enquadramento.
- `fiscal:FIS-KB-053`: manuais e orientações do ISS de Curitiba (retenção e emissão).
- `contabil:ctb-149`: Econet Editora: ferramenta paga que a contadora consulta logada; só referência, sem copiar o texto.

## Pendências e lacunas

- condições de retenção a ler na tela.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Decidir reter ou não.

## Estado final

COM RESSALVA: a ficha do FIS-82 está pendente de conferência da Day; ficha pronta; decisão da contadora. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
