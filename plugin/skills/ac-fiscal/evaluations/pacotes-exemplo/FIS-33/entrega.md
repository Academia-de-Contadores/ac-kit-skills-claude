---
pop: FIS-33
pop_conferido_por: pendente
skill: ac-integra-contador
cliente: "Comércio Fictício de Utilidades Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:22+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/nfs-0045.md"
    sha256: ba88a9de03ec11708aeb789e7eda91b45ff68967a06927212749c31e2c44fa0e
    documento: "nota fiscal de serviço (PDF ou XML) com número, data e valor"
  - arquivo: "entradas/darf-notas.csv"
    sha256: "4ee5a34ea69654c7566baaccf834cbd3cfdcbd2eada34294ccfc01ae4825123c"
    documento: "CNPJ do contribuinte; tributo a gerar (PIS, COFINS, CSLL, IRPJ ou contribuições sociais de PJ a PJ); período de apuração e valor principal já calculado"
  - arquivo: "entradas/conferencia-valor.csv"
    sha256: e0a418e5155dfb78ff8a16e6dee1d78732c7f76639ee2e7c9a0d292d1d5caeb6
    documento: "valor destacado na nota x valor principal do DARF"
produzidos: [conferencia-valor.json, tabela-conferencia.md]
fontes:
  - id: "fiscal:FIS-KB-011"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-012"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-013"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-019"
    verificado_em: "2026-11-30"
  - id: "softwares:IC-01"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-28"
    verificado_em: "2026-11-30"
  - id: "softwares:ECAC-06"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "Código de receita a conferir (o POP marca 1708-06 como A VALIDAR)"
bloqueios: []
---
# FIS-33 Geração de guias de PIS, COFINS, CSLL, IRPJ e contribuições sociais de PJ a PJ · Comércio Fictício de Utilidades Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; tabela conferida; DARF a gerar pela contadora)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| nota fiscal de serviço (PDF ou XML) com número, data e valor | `entradas/nfs-0045.md` |
| CNPJ do contribuinte; tributo a gerar (PIS, COFINS, CSLL, IRPJ ou contribuições sociais de PJ a PJ); período de apuração e valor principal já calculado | `entradas/darf-notas.csv` |
| valor destacado na nota x valor principal do DARF | `entradas/conferencia-valor.csv` |

## O que foi produzido

- `conferencia-valor.json`: saída do `conferir_valores.py` (skill ac-fiscal).
- `tabela-conferencia.md`: preparado pela IA a partir do meio do POP (`checklists/FIS-33.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| Valor da nota x DARF | R$ 930,00 | 930.00 (conferir_valores.py) | OK |
| Código de receita | não há | não usado o 1708-06 (A VALIDAR) | A CONFERIR |

## Fontes

- `fiscal:FIS-KB-011`: Agenda Tributária da RFB: vencimento de cada tributo federal no mês, conferido antes de marcar a data na guia.
- `fiscal:FIS-KB-012`: Manual da DCTFWeb: a DCTF mensal foi substituída pela DCTFWeb com o MIT para fatos geradores a partir de janeiro de 2025.
- `fiscal:FIS-KB-013`: Perguntão PJ 2026: interpretação oficial do IRPJ, CSLL, PIS e Cofins.
- `fiscal:FIS-KB-019`: documentação do Integra Contador por serviço (PGMEI, PGDASD, PARCSN, PARCMEI, SICALC, DCTFWEB, MIT), para a troca do checklist pela API quando a AC contratar.
- `softwares:IC-01`: catálogo de serviços do Integra Contador (idSistema e idServico) para conferir qual serviço da API substitui este checklist.
- `comum:RFB-28`: IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação.
- `softwares:ECAC-06`: Termo de Uso da RFB, item 7.2: condutas vedadas, entre elas robôs e contornar procuração; por isso a IA prepara e a contadora clica no sistema da Receita.

## Pendências e lacunas

- código de receita e vencimento a conferir pela contadora.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Confirmar o código de receita e gerar o DARF no Sicalc.

## Estado final

COM RESSALVA: a ficha do FIS-33 está pendente de conferência da Day; tabela conferida; DARF a gerar pela contadora. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
