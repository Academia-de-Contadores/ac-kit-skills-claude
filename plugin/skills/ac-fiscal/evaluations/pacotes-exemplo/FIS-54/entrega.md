---
pop: FIS-54
pop_conferido_por: pendente
skill: ac-integra-contador
cliente: "Cliente PF Fictício 1"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:23+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/pedido-quota.csv"
    sha256: "1b7ae58b8c43b063ae488e3eb861db9566f81d7c1a60e70edf906228e4969a55"
    documento: "CPF do cliente; ano da declaração (por exemplo, IRPF 2023); número da quota e data em que o cliente pretende pagar"
produzidos: [checklist-preenchido.md, mensagem-cliente.md]
fontes:
  - id: "fiscal:FIS-KB-022"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-011"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-28"
    verificado_em: "2026-11-30"
  - id: "softwares:ECAC-06"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-019"
    verificado_em: "2026-11-30"
  - id: "softwares:IC-01"
    verificado_em: "2026-11-30"
reverificar_em: "2027-02-01"
ressalvas:
  - "DARF ainda não gerado: depende da contadora no e-CAC"
bloqueios: []
---
# FIS-54 DARF das quotas do IRPF · Cliente PF Fictício 1 · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; pedido conferido; DARF a gerar pela contadora)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| CPF do cliente; ano da declaração (por exemplo, IRPF 2023); número da quota e data em que o cliente pretende pagar | `entradas/pedido-quota.csv` |

## O que foi produzido

- `checklist-preenchido.md`: preparado pela IA a partir do meio do POP (`checklists/FIS-54.md`).
- `mensagem-cliente.md`: preparado pela IA a partir do meio do POP (`checklists/FIS-54.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| Quota vencida? | pagamento em 30/12/2026 | vencimento a conferir no e-CAC | A CONFERIR |

## Fontes

- `fiscal:FIS-KB-022`: Lei 9.250/1995 (IRPF): rendimentos, deduções e declaração da pessoa física; Lei 9.249/1995 (IRPJ e CSLL).
- `fiscal:FIS-KB-011`: Agenda Tributária da RFB: vencimento de cada tributo federal no mês, conferido antes de marcar a data na guia.
- `comum:RFB-28`: IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação.
- `softwares:ECAC-06`: Termo de Uso da RFB, item 7.2: condutas vedadas, entre elas robôs e contornar procuração; por isso a IA prepara e a contadora clica no sistema da Receita.
- `fiscal:FIS-KB-019`: documentação do Integra Contador por serviço (PGMEI, PGDASD, PARCSN, PARCMEI, SICALC, DCTFWEB, MIT), para a troca do checklist pela API quando a AC contratar.
- `softwares:IC-01`: catálogo de serviços do Integra Contador (idSistema e idServico) para conferir qual serviço da API substitui este checklist.

## Pendências e lacunas

- valor e vencimento vêm do DARF gerado pela contadora.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Gerar o DARF no e-CAC e conferir se a quota está em dia.

## Estado final

COM RESSALVA: a ficha do FIS-54 está pendente de conferência da Day; pedido conferido; DARF a gerar pela contadora. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
