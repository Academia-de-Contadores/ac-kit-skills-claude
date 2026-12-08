---
pop: FIS-03
pop_conferido_por: pendente
skill: ac-fiscal
cliente: "Maria Fictícia Serviços de Beleza"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:22+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/faturamento-informado-2026-11.md"
    sha256: bdfdd861872c14d7be767b0482ca0dec17aaa87009d54b51dc8f92c54a59a9b6
    documento: "faturamento do mês informado pelo cliente"
  - arquivo: "entradas/controle-faturamento-2026.csv"
    sha256: dc87bd0381e92deafecd9ff47605c1010cf42fbf7e568d9f0ab44858a68d1475
    documento: "planilha de controle de faturamento do escritório"
  - arquivo: "entradas/notas-x-faturado-2026-11.csv"
    sha256: f410dda49541d6ab8b38d2e60fce433337dab953a9476b82a5c38eb7e7ee025e
    documento: "notas emitidas no mês, comparadas com o faturamento informado"
produzidos: [limite-mei-2026-11.json, resumo-dia-25.txt, conferencia-notas.json, mensagens-do-mes.md]
fontes:
  - id: "comum:RFB-24"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-005"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-001"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-004"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-026"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-28"
    verificado_em: "2026-11-30"
reverificar_em: "2027-01-04"
ressalvas:
  - "Faturamento informado não bate com as notas (R$ 200,00)"
bloqueios: []
---
# FIS-03 MEI Lucrativo: rotina mensal do acompanhamento (dias 5, 15 e 25) · Maria Fictícia Serviços de Beleza · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; resumo pronto; diferença entre faturado e notas para a contadora decidir)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| faturamento do mês informado pelo cliente | `entradas/faturamento-informado-2026-11.md` |
| planilha de controle de faturamento do escritório | `entradas/controle-faturamento-2026.csv` |
| notas emitidas no mês, comparadas com o faturamento informado | `entradas/notas-x-faturado-2026-11.csv` |

## O que foi produzido

- `limite-mei-2026-11.json`: saída do `limite_mei.py` (skill ac-fiscal).
- `resumo-dia-25.txt`: saída do `limite_mei.py` (skill ac-fiscal).
- `conferencia-notas.json`: saída do `conferir_valores.py` (skill ac-fiscal).
- `mensagens-do-mes.md`: preparado pela IA a partir do meio do POP (`checklists/FIS-03.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| Faturado x notas de nov/2026 | R$ 5.100,00 informados | R$ 4.900,00 em notas (conferir_valores.py: DIVERGE) | DIVERGE |
| Percentual do limite | não há | 62.04% (limite_mei.py) | OK: abaixo de 80% |

## Fontes

- `comum:RFB-24`: LC 238/2026: novo teto do MEI e remissão de dívidas; em 2026 o limite continua R$ 81.000,00.
- `fiscal:FIS-KB-005`: LC 238/2026: limites de receita do MEI de 2027 (R$ 110.000,00) e 2028 (R$ 140.000,00) e remissão de dívidas do MEI.
- `fiscal:FIS-KB-001`: LC 123/2006: regras do Simples Nacional e do MEI que este POP aplica.
- `fiscal:FIS-KB-004`: Perguntão do Simples Nacional e do MEI: interpretação oficial das regras do regime.
- `fiscal:FIS-KB-026`: Anexo XI da Resolução CGSN 140/2018: ocupações permitidas ao MEI com o CNAE de cada uma.
- `comum:RFB-28`: IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação.

## Pendências e lacunas

- R$ 200,00 faturados sem nota em novembro.
- comprovante do DAS de novembro ainda não chegou.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Orientar a cliente a emitir a nota dos R$ 200,00 ou registrar o motivo.
3. Aprovar as mensagens e o resumo antes do envio.

## Estado final

COM RESSALVA: a ficha do FIS-03 está pendente de conferência da Day; resumo pronto; diferença entre faturado e notas para a contadora decidir. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
