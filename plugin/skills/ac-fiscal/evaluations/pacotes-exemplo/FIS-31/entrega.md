---
pop: FIS-31
pop_conferido_por: pendente
skill: ac-integra-contador
cliente: "Maria Fictícia Serviços de Beleza"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:22+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/pedido-das-2026-11.csv"
    sha256: "4c345657140ae8abb9fba30c821752b7599db4f671385827e03ac299cec3d877"
    documento: "CNPJ completo do MEI; mês de apuração e data prevista para pagamento; situação do MEI: se há DAS atrasados anteriores ou débito antigo (para checar remissão)"
produzidos: [limite-mei-2026-11.json, checklist-preenchido.md, mensagem-cliente.md]
fontes:
  - id: "fiscal:FIS-KB-001"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-002"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-003"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-005"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-24"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-011"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-019"
    verificado_em: "2026-11-30"
  - id: "softwares:IC-01"
    verificado_em: "2026-11-30"
  - id: "softwares:IC-02"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-28"
    verificado_em: "2026-11-30"
  - id: "softwares:ECAC-06"
    verificado_em: "2026-11-30"
reverificar_em: "2027-01-04"
ressalvas:
  - "DAS ainda não gerado (ato da contadora no PGMEI)"
bloqueios: []
---
# FIS-31 Emissão da guia mensal do MEI · Maria Fictícia Serviços de Beleza · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; pedido conferido; DAS a gerar pela contadora)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| CNPJ completo do MEI; mês de apuração e data prevista para pagamento; situação do MEI: se há DAS atrasados anteriores ou débito antigo (para checar remissão) | `entradas/pedido-das-2026-11.csv` |

## O que foi produzido

- `limite-mei-2026-11.json`: saída do `limite_mei.py` (skill ac-fiscal).
- `checklist-preenchido.md`: preparado pela IA a partir do meio do POP (`checklists/FIS-31.md`).
- `mensagem-cliente.md`: preparado pela IA a partir do meio do POP (`checklists/FIS-31.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| Percentual do limite até nov/2026 | não há | 62.04% (limite_mei.py) | OK |

## Fontes

- `fiscal:FIS-KB-001`: LC 123/2006: regras do Simples Nacional e do MEI que este POP aplica.
- `fiscal:FIS-KB-002`: Resolução CGSN 140/2018: regulamento do Simples Nacional (apuração, declaração, parcelamento).
- `fiscal:FIS-KB-003`: manuais oficiais do PGDAS-D, do PGMEI e dos parcelamentos do Simples, que descrevem as telas que a contadora usa.
- `fiscal:FIS-KB-005`: LC 238/2026: limites de receita do MEI de 2027 (R$ 110.000,00) e 2028 (R$ 140.000,00) e remissão de dívidas do MEI.
- `comum:RFB-24`: LC 238/2026: novo teto do MEI e remissão de dívidas; em 2026 o limite continua R$ 81.000,00.
- `fiscal:FIS-KB-011`: Agenda Tributária da RFB: vencimento de cada tributo federal no mês, conferido antes de marcar a data na guia.
- `fiscal:FIS-KB-019`: documentação do Integra Contador por serviço (PGMEI, PGDASD, PARCSN, PARCMEI, SICALC, DCTFWEB, MIT), para a troca do checklist pela API quando a AC contratar.
- `softwares:IC-01`: catálogo de serviços do Integra Contador (idSistema e idServico) para conferir qual serviço da API substitui este checklist.
- `softwares:IC-02`: procuração do e-CAC exigida por serviço do Integra Contador, condição para usar a API no lugar do checklist.
- `comum:RFB-28`: IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação.
- `softwares:ECAC-06`: Termo de Uso da RFB, item 7.2: condutas vedadas, entre elas robôs e contornar procuração; por isso a IA prepara e a contadora clica no sistema da Receita.

## Pendências e lacunas

- DAS a gerar pela contadora no PGMEI.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Gerar o DAS e aprovar a mensagem.

## Estado final

COM RESSALVA: a ficha do FIS-31 está pendente de conferência da Day; pedido conferido; DAS a gerar pela contadora. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
