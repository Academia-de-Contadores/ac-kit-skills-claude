---
pop: FIS-71
pop_conferido_por: pendente
skill: ac-integra-contador
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:23+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/parcela.csv"
    sha256: c57f5b09f7a53ad6e0169c4685b19e0bf71cf833a891f1179e7b1bec08fdeb28
    documento: "CNPJ da empresa do Simples; número do parcelamento; mês da parcela a emitir; comprovantes das parcelas anteriores"
produzidos: [checklist-preenchido.md, controle-parcelas.csv]
fontes:
  - id: "fiscal:FIS-KB-002"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-003"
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
reverificar_em: null
ressalvas:
  - "Pasta de destino A VALIDAR"
bloqueios: []
---
# FIS-71 Emissão da guia de parcelamento do Simples Nacional · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; checklist pronto; emissão da contadora)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| CNPJ da empresa do Simples; número do parcelamento; mês da parcela a emitir; comprovantes das parcelas anteriores | `entradas/parcela.csv` |

## O que foi produzido

- `checklist-preenchido.md`: preparado pela IA a partir do meio do POP (`checklists/FIS-71.md`).
- `controle-parcelas.csv`: preparado pela IA a partir do meio do POP (`checklists/FIS-71.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| Parcelas anteriores | pagas | não há | OK |

## Fontes

- `fiscal:FIS-KB-002`: Resolução CGSN 140/2018: regulamento do Simples Nacional (apuração, declaração, parcelamento).
- `fiscal:FIS-KB-003`: manuais oficiais do PGDAS-D, do PGMEI e dos parcelamentos do Simples, que descrevem as telas que a contadora usa.
- `fiscal:FIS-KB-019`: documentação do Integra Contador por serviço (PGMEI, PGDASD, PARCSN, PARCMEI, SICALC, DCTFWEB, MIT), para a troca do checklist pela API quando a AC contratar.
- `softwares:IC-01`: catálogo de serviços do Integra Contador (idSistema e idServico) para conferir qual serviço da API substitui este checklist.
- `softwares:IC-02`: procuração do e-CAC exigida por serviço do Integra Contador, condição para usar a API no lugar do checklist.
- `comum:RFB-28`: IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação.
- `softwares:ECAC-06`: Termo de Uso da RFB, item 7.2: condutas vedadas, entre elas robôs e contornar procuração; por isso a IA prepara e a contadora clica no sistema da Receita.

## Pendências e lacunas

- pasta de destino marcada A VALIDAR no POP.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Emitir o DAS da parcela e confirmar a pasta.

## Estado final

COM RESSALVA: a ficha do FIS-71 está pendente de conferência da Day; checklist pronto; emissão da contadora. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
