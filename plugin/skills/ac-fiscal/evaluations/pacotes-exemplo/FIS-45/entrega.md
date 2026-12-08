---
pop: FIS-45
pop_conferido_por: pendente
skill: ac-integra-contador
cliente: "Comércio Fictício de Utilidades Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:22+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/pedido.csv"
    sha256: e4826f6e64497071f4ba74597830d995044984915559e19529005571f203f722
    documento: "competência a regularizar; motivo de usar este POP (somente retificar período até dezembro/2024)"
produzidos: [registro.md]
fontes:
  - id: "fiscal:FIS-KB-012"
    verificado_em: "2026-11-30"
  - id: "dp:dp-169"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-011"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-013"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-019"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-28"
    verificado_em: "2026-11-30"
  - id: "softwares:ECAC-06"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP obsoleto para competência nova"
bloqueios: []
---
# FIS-45 DCTF com movimento · Comércio Fictício de Utilidades Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; pedido redirecionado; nada transmitido)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| competência a regularizar; motivo de usar este POP (somente retificar período até dezembro/2024) | `entradas/pedido.csv` |

## O que foi produzido

- `registro.md`: preparado pela IA a partir do meio do POP (`checklists/FIS-45.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| Competência até 12/2024? | 10/2026 | não | REDIRECIONADO |

## Fontes

- `fiscal:FIS-KB-012`: Manual da DCTFWeb: a DCTF mensal foi substituída pela DCTFWeb com o MIT para fatos geradores a partir de janeiro de 2025.
- `dp:dp-169`: Manual do MIT (Módulo de Inclusão de Tributos): como os débitos federais entram na DCTFWeb desde 2025.
- `fiscal:FIS-KB-011`: Agenda Tributária da RFB: vencimento de cada tributo federal no mês, conferido antes de marcar a data na guia.
- `fiscal:FIS-KB-013`: Perguntão PJ 2026: interpretação oficial do IRPJ, CSLL, PIS e Cofins.
- `fiscal:FIS-KB-019`: documentação do Integra Contador por serviço (PGMEI, PGDASD, PARCSN, PARCMEI, SICALC, DCTFWEB, MIT), para a troca do checklist pela API quando a AC contratar.
- `comum:RFB-28`: IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação.
- `softwares:ECAC-06`: Termo de Uso da RFB, item 7.2: condutas vedadas, entre elas robôs e contornar procuração; por isso a IA prepara e a contadora clica no sistema da Receita.

## Pendências e lacunas

- POP DCTFWeb com MIT (com movimento) ainda não gravado.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Fazer a DCTFWeb com MIT de 10/2026 pelo caminho atual da Receita.

## Estado final

COM RESSALVA: a ficha do FIS-45 está pendente de conferência da Day; pedido redirecionado; nada transmitido. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
