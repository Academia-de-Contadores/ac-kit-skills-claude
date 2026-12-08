---
pop: FIS-48
pop_conferido_por: pendente
skill: ac-fiscal
cliente: "Comércio Fictício de Utilidades Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:22+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/reinf-obras.csv"
    sha256: a4eda5f5f91c2704878018f400034bc7f245bf675df65eee09ea2c2ef69d27a6
    documento: "competência (mês e ano); notas de serviço de construção civil com INSS retido, escrituradas no Domínio; número do CNO da obra; valor do INSS retido e base de cálculo de cada nota"
produzidos: [conferencia-retido.json, tabela-obra.md]
fontes:
  - id: "fiscal:FIS-KB-055"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-065"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-011"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-28"
    verificado_em: "2026-11-30"
  - id: "softwares:ECAC-06"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "Envio pendente (ato da contadora)"
bloqueios: []
---
# FIS-48 EFD-Reinf do prestador de serviço (INSS retido na construção civil) · Comércio Fictício de Utilidades Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; tabela conferida; envio da contadora)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| competência (mês e ano); notas de serviço de construção civil com INSS retido, escrituradas no Domínio; número do CNO da obra; valor do INSS retido e base de cálculo de cada nota | `entradas/reinf-obras.csv` |

## O que foi produzido

- `conferencia-retido.json`: saída do `conferir_valores.py` (skill ac-fiscal).
- `tabela-obra.md`: preparado pela IA a partir do meio do POP (`checklists/FIS-48.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| INSS retido nota x Domínio | R$ 1.100,00 | BATE (conferir_valores.py) | OK |

## Fontes

- `fiscal:FIS-KB-055`: página dos manuais da EFD-Contribuições e da EFD-Reinf.
- `fiscal:FIS-KB-065`: portal do SPED com os programas e os leiautes da EFD-Reinf.
- `fiscal:FIS-KB-011`: Agenda Tributária da RFB: vencimento de cada tributo federal no mês, conferido antes de marcar a data na guia.
- `comum:RFB-28`: IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação.
- `softwares:ECAC-06`: Termo de Uso da RFB, item 7.2: condutas vedadas, entre elas robôs e contornar procuração; por isso a IA prepara e a contadora clica no sistema da Receita.

## Pendências e lacunas

- manuais da Reinf só por link na base (fiscal:FIS-KB-055).

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Enviar os eventos da competência.

## Estado final

COM RESSALVA: a ficha do FIS-48 está pendente de conferência da Day; tabela conferida; envio da contadora. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
