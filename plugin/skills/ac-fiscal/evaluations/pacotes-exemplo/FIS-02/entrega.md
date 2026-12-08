---
pop: FIS-02
pop_conferido_por: pendente
skill: ac-entrada-clientes
cliente: "Maria Fictícia Serviços de Beleza"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:22+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/diagnostico-mei.csv"
    sha256: "7f21fc52ba9d790c79451141adad7ca7832b9fed73c1545c84bbf5da05a39dbc"
    documento: "dados do diagnóstico (atividade, faturamento no ano, forma de recebimento, tipo de emissão, empregados, pendências)"
  - arquivo: "entradas/proposta-aceita.md"
    sha256: "9992e5ab0a3e65e7f8eda5cdaeddd4972f03c82c4bd0ad3d778c9a877c669301"
    documento: "proposta aceita e primeira mensalidade"
produzidos: [limite-mei-2026.json, onboarding-preenchido.md]
fontes:
  - id: "fiscal:FIS-KB-005"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-24"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-015"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-023"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-026"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "Contrato ainda não assinado: boas-vindas só depois da assinatura"
  - "DAS de 2025-08 em aberto, remissão a conferir"
bloqueios: []
---
# FIS-02 MEI Lucrativo: do sim ao início (onboarding do cliente MEI) · Maria Fictícia Serviços de Beleza · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; onboarding preparado; contrato a assinar e DAS antigo a conferir)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| dados do diagnóstico (atividade, faturamento no ano, forma de recebimento, tipo de emissão, empregados, pendências) | `entradas/diagnostico-mei.csv` |
| proposta aceita e primeira mensalidade | `entradas/proposta-aceita.md` |

## O que foi produzido

- `limite-mei-2026.json`: saída do `limite_mei.py` (skill ac-fiscal).
- `onboarding-preenchido.md`: preparado pela IA a partir do meio do POP (`modelos/FIS-02-onboarding-mei.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| Acumulado jan a out/2026 | R$ 38.500,00 (diagnóstico) | 38500.00 (limite_mei.py) | OK |
| Percentual do limite de 2026 | não há | 47.53% (limite_mei.py) | OK: abaixo do alerta de 80% |

## Fontes

- `fiscal:FIS-KB-005`: LC 238/2026: limites de receita do MEI de 2027 (R$ 110.000,00) e 2028 (R$ 140.000,00) e remissão de dívidas do MEI.
- `comum:RFB-24`: LC 238/2026: novo teto do MEI e remissão de dívidas; em 2026 o limite continua R$ 81.000,00.
- `fiscal:FIS-KB-015`: CNAE oficial do IBGE (seções, classes e subclasses) para conferir o código e a descrição.
- `fiscal:FIS-KB-023`: Resolução CGSN 140/2018, Anexos VI e VII: CNAE impeditivos e ambíguos no Simples.
- `fiscal:FIS-KB-026`: Anexo XI da Resolução CGSN 140/2018: ocupações permitidas ao MEI com o CNAE de cada uma.

## Pendências e lacunas

- DAS de 2025-08 em aberto: conferir a remissão da LC 238/2026 (FIS-31).
- contrato ainda não assinado.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Aprovar a minuta do contrato e a mensagem de boas-vindas.
3. Decidir o que fazer com o DAS de 2025-08 depois de conferir a remissão.

## Estado final

COM RESSALVA: a ficha do FIS-02 está pendente de conferência da Day; onboarding preparado; contrato a assinar e DAS antigo a conferir. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
