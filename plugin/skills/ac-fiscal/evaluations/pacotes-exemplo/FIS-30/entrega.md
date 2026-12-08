---
pop: FIS-30
pop_conferido_por: pendente
skill: ac-fiscal
cliente: "Comércio Fictício de Utilidades Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:22+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/gnre-2026-11.md"
    sha256: f5d82d31a334a3c6da38998e6b114b00d1dba55eb6895556a46158729ea59d29
    documento: "cópia da GNRE (PDF) com o Total a Recolher"
  - arquivo: "entradas/nfe-0789.md"
    sha256: "57477e2ed987d0c28be725c50a4a646962b25a2f4020b9b26c59ca7f267923ad"
    documento: "nota fiscal da operação (XML ou DANFE) com NCM e CEST dos produtos, valor dos produtos e frete; estado de destino da mercadoria"
  - arquivo: "entradas/conferencia-st.json"
    sha256: e7d6c93076cb92cc8e6f80a25b1e839b348503cdec979477268d59d9be8233c7
    documento: "alíquota do ICMS da operação e MVA, quando o cliente já tiver"
produzidos: [conta-paralela-st.json, tela-econet.md]
fontes:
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
  - id: "contabil:ctb-149"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "MVA e alíquotas lidas na Econet precisam do visto da contadora"
bloqueios: []
---
# FIS-30 Conferência do ICMS-ST da GNRE no simulador da Econet · Comércio Fictício de Utilidades Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; conta paralela bate com a GNRE; falta o visto nas taxas)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| cópia da GNRE (PDF) com o Total a Recolher | `entradas/gnre-2026-11.md` |
| nota fiscal da operação (XML ou DANFE) com NCM e CEST dos produtos, valor dos produtos e frete; estado de destino da mercadoria | `entradas/nfe-0789.md` |
| alíquota do ICMS da operação e MVA, quando o cliente já tiver | `entradas/conferencia-st.json` |

## O que foi produzido

- `conta-paralela-st.json`: saída do `icms_st.py` (skill ac-fiscal).
- `tela-econet.md`: preparado pela IA a partir do meio do POP (`portais/econet-icms-st.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| ICMS-ST do item | GNRE R$ 160,65 | 160.65 (icms_st.py) | BATE |

## Fontes

- `fiscal:FIS-KB-044`: LC 87/1996, art. 8º, II e § 5º: base de cálculo do ICMS-ST com MVA e dedução do ICMS próprio, a conta do icms_st.py.
- `fiscal:FIS-KB-039`: Ajustes SINIEF, Atos Cotepe e protocolos do CONFAZ que regulam a ST entre estados.
- `fiscal:FIS-KB-040`: Convênios ICMS do CONFAZ (ST e DIFAL entre estados).
- `fiscal:FIS-KB-048`: RICMS do Paraná: regras do ICMS e da ST para cliente ou destino no PR.
- `fiscal:FIS-KB-066`: Convênio ICMS 142/2018, Anexos II a XXVI: CEST e segmentos sujeitos à ST.
- `contabil:ctb-149`: Econet Editora: ferramenta paga que a contadora consulta logada; só referência, sem copiar o texto.

## Pendências e lacunas

- MVA e alíquota interna fictícias neste exemplo; na execução real vêm da Econet e da contadora.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Liberar o pagamento da GNRE conferida.

## Estado final

COM RESSALVA: a ficha do FIS-30 está pendente de conferência da Day; conta paralela bate com a GNRE; falta o visto nas taxas. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
