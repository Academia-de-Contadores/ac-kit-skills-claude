---
pop: FIS-49
pop_conferido_por: pendente
skill: ac-fiscal
cliente: "Comércio Fictício de Utilidades Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:22+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/fruicao.csv"
    sha256: ab3a30d1f36c13806b5e98eea8a539bca246b98e18713596d6e73afb357cc4bd
    documento: "competência (mês e ano); benefício usufruído pela empresa (código na lista da DIRBI, por exemplo CPRB); memória de cálculo: imposto que seria devido sem o benefício e imposto efetivamente recolhido; regime da empresa (Presumido ou Real) e comprovação de que não é MEI nem Simples"
produzidos: [memoria-dirbi.json, quadro-preenchimento.md]
fontes:
  - id: "fiscal:FIS-KB-064"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-011"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-28"
    verificado_em: "2026-11-30"
  - id: "softwares:ECAC-06"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "Prazo da DIRBI: LACUNA DE FONTE OFICIAL"
bloqueios: []
---
# FIS-49 Entrega da DIRBI · Comércio Fictício de Utilidades Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; memória pronta; lançamento da contadora)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| competência (mês e ano); benefício usufruído pela empresa (código na lista da DIRBI, por exemplo CPRB); memória de cálculo: imposto que seria devido sem o benefício e imposto efetivamente recolhido; regime da empresa (Presumido ou Real) e comprovação de que não é MEI nem Simples | `entradas/fruicao.csv` |

## O que foi produzido

- `memoria-dirbi.json`: saída do `dirbi_fruicao.py` (skill ac-fiscal).
- `quadro-preenchimento.md`: preparado pela IA a partir do meio do POP (`checklists/FIS-49.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| Valor do benefício CPRB | 10.000,00 - 2.000,00 | 8000.00 (dirbi_fruicao.py) | OK |

## Fontes

- `fiscal:FIS-KB-064`: página oficial da DIRBI: quem entrega, lista de benefícios e a IN RFB 2.198/2024 que criou a declaração.
- `fiscal:FIS-KB-011`: Agenda Tributária da RFB: vencimento de cada tributo federal no mês, conferido antes de marcar a data na guia.
- `comum:RFB-28`: IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação.
- `softwares:ECAC-06`: Termo de Uso da RFB, item 7.2: condutas vedadas, entre elas robôs e contornar procuração; por isso a IA prepara e a contadora clica no sistema da Receita.

## Pendências e lacunas

- prazo de entrega: LACUNA DE FONTE OFICIAL (IN RFB 2.294/2025 fora da base).

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Conferir o código e o prazo e lançar no e-CAC.

## Estado final

COM RESSALVA: a ficha do FIS-49 está pendente de conferência da Day; memória pronta; lançamento da contadora. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
