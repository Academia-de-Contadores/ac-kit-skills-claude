---
pop: FIS-70
pop_conferido_por: pendente
skill: ac-integra-contador
cliente: "Maria Fictícia Serviços de Beleza"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:23+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/parcela.csv"
    sha256: "28eba4d2672662920b6974892831631e259babdd684210a3a234b1517d3c47eb"
    documento: "CNPJ do MEI e CPF do responsável; número do parcelamento (ou confirmação de que existe pedido ativo); mês da parcela a emitir; situação das parcelas anteriores (comprovantes)"
produzidos: [checklist-preenchido.md, controle-parcelas.csv]
fontes:
  - id: "fiscal:FIS-KB-002"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-003"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-005"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-24"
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
  - "Efeito da remissão da LC 238/2026 no parcelamento a conferir"
bloqueios: []
---
# FIS-70 Emissão da guia de parcelamento do MEI · Maria Fictícia Serviços de Beleza · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; checklist pronto; remissão a conferir)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| CNPJ do MEI e CPF do responsável; número do parcelamento (ou confirmação de que existe pedido ativo); mês da parcela a emitir; situação das parcelas anteriores (comprovantes) | `entradas/parcela.csv` |

## O que foi produzido

- `checklist-preenchido.md`: preparado pela IA a partir do meio do POP (`checklists/FIS-70.md`).
- `controle-parcelas.csv`: preparado pela IA a partir do meio do POP (`checklists/FIS-70.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| Parcelas anteriores | pagas | não há | OK |
| Parcelamento após a remissão | não há | a conferir | A CONFERIR |

## Fontes

- `fiscal:FIS-KB-002`: Resolução CGSN 140/2018: regulamento do Simples Nacional (apuração, declaração, parcelamento).
- `fiscal:FIS-KB-003`: manuais oficiais do PGDAS-D, do PGMEI e dos parcelamentos do Simples, que descrevem as telas que a contadora usa.
- `fiscal:FIS-KB-005`: LC 238/2026: limites de receita do MEI de 2027 (R$ 110.000,00) e 2028 (R$ 140.000,00) e remissão de dívidas do MEI.
- `comum:RFB-24`: LC 238/2026: novo teto do MEI e remissão de dívidas; em 2026 o limite continua R$ 81.000,00.
- `fiscal:FIS-KB-019`: documentação do Integra Contador por serviço (PGMEI, PGDASD, PARCSN, PARCMEI, SICALC, DCTFWEB, MIT), para a troca do checklist pela API quando a AC contratar.
- `softwares:IC-01`: catálogo de serviços do Integra Contador (idSistema e idServico) para conferir qual serviço da API substitui este checklist.
- `softwares:IC-02`: procuração do e-CAC exigida por serviço do Integra Contador, condição para usar a API no lugar do checklist.
- `comum:RFB-28`: IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação.
- `softwares:ECAC-06`: Termo de Uso da RFB, item 7.2: condutas vedadas, entre elas robôs e contornar procuração; por isso a IA prepara e a contadora clica no sistema da Receita.

## Pendências e lacunas

- conferir se a remissão da LC 238/2026 extinguiu o parcelamento.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Conferir a remissão e, se a parcela existir, emitir o DAS.

## Estado final

COM RESSALVA: a ficha do FIS-70 está pendente de conferência da Day; checklist pronto; remissão a conferir. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
