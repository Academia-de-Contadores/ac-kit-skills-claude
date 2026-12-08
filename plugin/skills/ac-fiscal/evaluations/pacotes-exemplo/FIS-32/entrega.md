---
pop: FIS-32
pop_conferido_por: pendente
skill: ac-fiscal
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:22+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/fechamento-2026-11.json"
    sha256: "171fdcd3375cf278c4081d8766232e9d077912905c5c2add5df93c69ae2ccbd8"
    documento: "notas fiscais do período importadas no Domínio (XML de entrada e saída); folha dos últimos 12 meses com INSS/CPP, informada pelo DP; competência do fechamento; relatório do Simples Nacional do Domínio (RPA, RBT12, valor da folha 12 meses e Fator r)"
produzidos: [conferencia-fator-r.json, mensagem-dp.md]
fontes:
  - id: "fiscal:FIS-KB-001"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-002"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-004"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "Valor do DAS: LACUNA DE FONTE OFICIAL (tabelas dos Anexos); vem do Domínio"
bloqueios: []
---
# FIS-32 Fechamento fiscal do Simples Nacional com Fator R · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; Fator r e folha mínima conferidos por script; DAS fora do script)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| notas fiscais do período importadas no Domínio (XML de entrada e saída); folha dos últimos 12 meses com INSS/CPP, informada pelo DP; competência do fechamento; relatório do Simples Nacional do Domínio (RPA, RBT12, valor da folha 12 meses e Fator r) | `entradas/fechamento-2026-11.json` |

## O que foi produzido

- `conferencia-fator-r.json`: saída do `fator_r.py` (skill ac-fiscal).
- `mensagem-dp.md`: preparado pela IA a partir do meio do POP (`scripts/fator_r.py`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| Fator r do Domínio (%) | 29,00 | 29.00 (fator_r.py) | OK |
| RPA x soma das notas | R$ 17.710,00 | 17710.00 (fator_r.py) | OK |
| Folha mínima ao DP | não há | 4958.80 (fator_r.py) | OK |

## Fontes

- `fiscal:FIS-KB-001`: LC 123/2006: regras do Simples Nacional e do MEI que este POP aplica.
- `fiscal:FIS-KB-002`: Resolução CGSN 140/2018: regulamento do Simples Nacional (apuração, declaração, parcelamento).
- `fiscal:FIS-KB-004`: Perguntão do Simples Nacional e do MEI: interpretação oficial das regras do regime.

## Pendências e lacunas

- DAS não calculado: tabelas dos Anexos fora da base (LACUNA DE FONTE OFICIAL); o valor vem do Domínio ou do PGDAS-D.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Conferir o relatório e liberar a mensagem ao DP.
3. Gravar e apurar no Domínio.

## Estado final

COM RESSALVA: a ficha do FIS-32 está pendente de conferência da Day; Fator r e folha mínima conferidos por script; DAS fora do script. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
