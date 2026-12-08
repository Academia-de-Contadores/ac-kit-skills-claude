---
pop: FIS-46
pop_conferido_por: pendente
skill: ac-integra-contador
cliente: "Comércio Fictício de Utilidades Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:22+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/pedido.csv"
    sha256: "21607261bf4a583a074d0294248af2243cf428cc675a8d57ca7f1c5fa84adddf"
    documento: "competência a regularizar; motivo de usar este POP (somente retificar período até dezembro/2024)"
  - arquivo: "entradas/dctf-original.md"
    sha256: "1773e359403a25dd47d701aba3af0a3436154e350ce71555392adca03f558147"
    documento: "arquivo e recibo da DCTF original, se for retificação"
produzidos: [conferencia-retificacao.md]
fontes:
  - id: "fiscal:FIS-KB-012"
    verificado_em: "2026-11-30"
  - id: "dp:dp-169"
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
  - "Retificação a transmitir (ato da contadora)"
bloqueios: []
---
# FIS-46 DCTF sem movimento · Comércio Fictício de Utilidades Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; conferência pronta; transmissão da contadora)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| competência a regularizar; motivo de usar este POP (somente retificar período até dezembro/2024) | `entradas/pedido.csv` |
| arquivo e recibo da DCTF original, se for retificação | `entradas/dctf-original.md` |

## O que foi produzido

- `conferencia-retificacao.md`: preparado pela IA a partir do meio do POP (`checklists/FIS-46.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| Competência até 12/2024? | 10/2024 | sim | OK |

## Fontes

- `fiscal:FIS-KB-012`: Manual da DCTFWeb: a DCTF mensal foi substituída pela DCTFWeb com o MIT para fatos geradores a partir de janeiro de 2025.
- `dp:dp-169`: Manual do MIT (Módulo de Inclusão de Tributos): como os débitos federais entram na DCTFWeb desde 2025.
- `fiscal:FIS-KB-013`: Perguntão PJ 2026: interpretação oficial do IRPJ, CSLL, PIS e Cofins.
- `fiscal:FIS-KB-019`: documentação do Integra Contador por serviço (PGMEI, PGDASD, PARCSN, PARCMEI, SICALC, DCTFWEB, MIT), para a troca do checklist pela API quando a AC contratar.
- `comum:RFB-28`: IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação.
- `softwares:ECAC-06`: Termo de Uso da RFB, item 7.2: condutas vedadas, entre elas robôs e contornar procuração; por isso a IA prepara e a contadora clica no sistema da Receita.

## Pendências e lacunas

- transmissão da retificadora pela contadora.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Transmitir a retificadora.

## Estado final

COM RESSALVA: a ficha do FIS-46 está pendente de conferência da Day; conferência pronta; transmissão da contadora. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
