---
pop: FIS-47
pop_conferido_por: pendente
skill: ac-fiscal
cliente: "Comércio Fictício de Utilidades Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:22+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/conferencia-icms.csv"
    sha256: bce750d4ca9334cb60c84dda4d60a14063edff91de0caf3c60b5a3dcdb59f5d4
    documento: "competência (mês inteiro, data inicial e final); notas de entrada e saída do mês escrituradas no Domínio, com impostos apurados; inventário (bloco H) quando a competência exigir"
produzidos: [conferencia-icms.json, validacao-pva.md]
fontes:
  - id: "fiscal:FIS-KB-054"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-044"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-039"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-040"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-048"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-066"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-28"
    verificado_em: "2026-11-30"
  - id: "softwares:ECAC-06"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "Aviso de validação a conferir"
bloqueios: []
---
# FIS-47 EFD ICMS/IPI no Lucro Presumido · Comércio Fictício de Utilidades Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; EFD conferida; assinatura e transmissão da contadora)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| competência (mês inteiro, data inicial e final); notas de entrada e saída do mês escrituradas no Domínio, com impostos apurados; inventário (bloco H) quando a competência exigir | `entradas/conferencia-icms.csv` |

## O que foi produzido

- `conferencia-icms.json`: saída do `conferir_valores.py` (skill ac-fiscal).
- `validacao-pva.md`: preparado pela IA a partir do meio do POP (`checklists/FIS-47.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| ICMS próprio Domínio x guia x EFD | R$ 3.480,00 | BATE (conferir_valores.py) | OK |
| ICMS-ST Domínio x guia x EFD | R$ 620,50 | BATE (conferir_valores.py) | OK |

## Fontes

- `fiscal:FIS-KB-054`: Guia Prático da EFD ICMS/IPI: blocos, registros e validação do arquivo.
- `fiscal:FIS-KB-044`: LC 87/1996, art. 8º, II e § 5º: base de cálculo do ICMS-ST com MVA e dedução do ICMS próprio, a conta do icms_st.py.
- `fiscal:FIS-KB-039`: Ajustes SINIEF, Atos Cotepe e protocolos do CONFAZ que regulam a ST entre estados.
- `fiscal:FIS-KB-040`: Convênios ICMS do CONFAZ (ST e DIFAL entre estados).
- `fiscal:FIS-KB-048`: RICMS do Paraná: regras do ICMS e da ST para cliente ou destino no PR.
- `fiscal:FIS-KB-066`: Convênio ICMS 142/2018, Anexos II a XXVI: CEST e segmentos sujeitos à ST.
- `comum:RFB-28`: IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação.
- `softwares:ECAC-06`: Termo de Uso da RFB, item 7.2: condutas vedadas, entre elas robôs e contornar procuração; por isso a IA prepara e a contadora clica no sistema da Receita.

## Pendências e lacunas

- aviso de item sem CEST.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Conferir o aviso, assinar e transmitir.

## Estado final

COM RESSALVA: a ficha do FIS-47 está pendente de conferência da Day; EFD conferida; assinatura e transmissão da contadora. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
