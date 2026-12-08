---
pop: FIS-36
pop_conferido_por: pendente
skill: ac-integra-contador
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:22+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/notas-iss-2026-11.csv"
    sha256: "255d3c1c796eeb3eeda358962941ef8da013b6ffce409c6c95ac4b875d81f9a3"
    documento: "competência (mês e ano); XML das notas de serviço do mês exportado do ISS (São José dos Pinhais ou Curitiba) em Exportar RPS/XML"
  - arquivo: "entradas/confirmacao-receitas.md"
    sha256: b9612207a97b11db5f45f9617da26dfbd5cca00a80fd7ff132e10acb0f199cc7
    documento: "confirmação do cliente de que não há notas de mercadoria ou outras receitas no mês"
  - arquivo: "entradas/fechamento-2026-11.json"
    sha256: "75c71628632700a631eeada43459fc6f92fd739ec3aa9acc189e3a2da04cb46d"
    documento: "relatório de Fator R, folha dos últimos 12 meses (saída do FIS-32)"
  - arquivo: "entradas/xml-x-dominio.csv"
    sha256: "0c9f7455eb8c064855ba5377d3f0016a510b157f38daf7e1826c383f7fa140aa"
    documento: "receita do XML comparada com a apuração do Domínio"
produzidos: [fator-r.json, conferencia-receita.json, apuracao-mes.md]
fontes:
  - id: "fiscal:FIS-KB-001"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-002"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-003"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-004"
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
reverificar_em: null
ressalvas:
  - "DAS: LACUNA DE FONTE OFICIAL nas tabelas dos Anexos; valor do PGDAS-D"
bloqueios: []
---
# FIS-36 Simples Nacional com movimento · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; apuração conferida; transmissão da contadora)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| competência (mês e ano); XML das notas de serviço do mês exportado do ISS (São José dos Pinhais ou Curitiba) em Exportar RPS/XML | `entradas/notas-iss-2026-11.csv` |
| confirmação do cliente de que não há notas de mercadoria ou outras receitas no mês | `entradas/confirmacao-receitas.md` |
| relatório de Fator R, folha dos últimos 12 meses (saída do FIS-32) | `entradas/fechamento-2026-11.json` |
| receita do XML comparada com a apuração do Domínio | `entradas/xml-x-dominio.csv` |

## O que foi produzido

- `fator-r.json`: saída do `fator_r.py` (skill ac-fiscal).
- `conferencia-receita.json`: saída do `conferir_valores.py` (skill ac-fiscal).
- `apuracao-mes.md`: preparado pela IA a partir do meio do POP (`checklists/FIS-36.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| Receita XML x Domínio | R$ 17.710,00 | 17710.00 (conferir_valores.py) | OK |
| Fator r | 29,00% no Domínio | 29.00 (fator_r.py) | OK |

## Fontes

- `fiscal:FIS-KB-001`: LC 123/2006: regras do Simples Nacional e do MEI que este POP aplica.
- `fiscal:FIS-KB-002`: Resolução CGSN 140/2018: regulamento do Simples Nacional (apuração, declaração, parcelamento).
- `fiscal:FIS-KB-003`: manuais oficiais do PGDAS-D, do PGMEI e dos parcelamentos do Simples, que descrevem as telas que a contadora usa.
- `fiscal:FIS-KB-004`: Perguntão do Simples Nacional e do MEI: interpretação oficial das regras do regime.
- `fiscal:FIS-KB-011`: Agenda Tributária da RFB: vencimento de cada tributo federal no mês, conferido antes de marcar a data na guia.
- `fiscal:FIS-KB-019`: documentação do Integra Contador por serviço (PGMEI, PGDASD, PARCSN, PARCMEI, SICALC, DCTFWEB, MIT), para a troca do checklist pela API quando a AC contratar.
- `softwares:IC-01`: catálogo de serviços do Integra Contador (idSistema e idServico) para conferir qual serviço da API substitui este checklist.
- `softwares:IC-02`: procuração do e-CAC exigida por serviço do Integra Contador, condição para usar a API no lugar do checklist.
- `comum:RFB-28`: IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação.
- `softwares:ECAC-06`: Termo de Uso da RFB, item 7.2: condutas vedadas, entre elas robôs e contornar procuração; por isso a IA prepara e a contadora clica no sistema da Receita.

## Pendências e lacunas

- valor do DAS vem do PGDAS-D (tabelas dos Anexos: LACUNA DE FONTE OFICIAL).

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Transmitir no PGDAS-D e aprovar a mensagem com a guia.

## Estado final

COM RESSALVA: a ficha do FIS-36 está pendente de conferência da Day; apuração conferida; transmissão da contadora. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
