---
pop: FIS-50
pop_conferido_por: pendente
skill: ac-fiscal
cliente: "Comércio Fictício de Utilidades Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:22+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/conferencia-efd.csv"
    sha256: "3babd0c98d26afaa572d294f8402cf34c4d6173be7193b5ae48bb25ddd785782"
    documento: "competência (período inicial e final); notas de entrada e saída do mês escrituradas no Domínio; tipo de escrituração do mês: EFD Contribuições, EFD ICMS IPI ou as duas"
produzidos: [conferencia-efd.json, validacao-pva.md]
fontes:
  - id: "fiscal:FIS-KB-054"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-055"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-046"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-28"
    verificado_em: "2026-11-30"
  - id: "softwares:ECAC-06"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "Transmissão pendente (ato da contadora)"
bloqueios: []
---
# FIS-50 Manual do Lucro Presumido (EFD Contribuições e EFD ICMS IPI) · Comércio Fictício de Utilidades Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; EFD conferida; transmissão da contadora)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| competência (período inicial e final); notas de entrada e saída do mês escrituradas no Domínio; tipo de escrituração do mês: EFD Contribuições, EFD ICMS IPI ou as duas | `entradas/conferencia-efd.csv` |

## O que foi produzido

- `conferencia-efd.json`: saída do `conferir_valores.py` (skill ac-fiscal).
- `validacao-pva.md`: preparado pela IA a partir do meio do POP (`checklists/FIS-50.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| PIS Domínio x guia x EFD | R$ 650,00 | BATE (conferir_valores.py) | OK |
| COFINS Domínio x guia x EFD | R$ 3.000,00 | BATE (conferir_valores.py) | OK |

## Fontes

- `fiscal:FIS-KB-054`: Guia Prático da EFD ICMS/IPI: blocos, registros e validação do arquivo.
- `fiscal:FIS-KB-055`: página dos manuais da EFD-Contribuições e da EFD-Reinf.
- `fiscal:FIS-KB-046`: Leis 9.718/1998, 10.637/2002 e 10.833/2003: PIS e Cofins cumulativos e não cumulativos.
- `comum:RFB-28`: IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação.
- `softwares:ECAC-06`: Termo de Uso da RFB, item 7.2: condutas vedadas, entre elas robôs e contornar procuração; por isso a IA prepara e a contadora clica no sistema da Receita.

## Pendências e lacunas

- assinatura e transmissão.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Assinar e transmitir.

## Estado final

COM RESSALVA: a ficha do FIS-50 está pendente de conferência da Day; EFD conferida; transmissão da contadora. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
