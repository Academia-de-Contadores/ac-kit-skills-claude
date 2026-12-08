---
pop: FIS-37
pop_conferido_por: pendente
skill: ac-integra-contador
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:22+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/confirmacao-sem-movimento.md"
    sha256: "25abb1b1c271e1b461e70938f0c16e3ac73696b50cd288654512966cc68b5921"
    documento: "competência (MM/AAAA); confirmação escrita do cliente de que não houve receita, nota nem movimento no mês"
  - arquivo: "entradas/consulta-notas.md"
    sha256: aa4f11e62a84bef592659d119f035db1ac068c4bb4247c645ffe6559deb9defa
    documento: "consulta ao ISS e ao Domínio mostrando que não há notas na competência"
produzidos: [tabela-cnpj.md, mensagem-cliente.md]
fontes:
  - id: "fiscal:FIS-KB-001"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-002"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-003"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-004"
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
  - "Transmissão pendente (ato da contadora)"
bloqueios: []
---
# FIS-37 Simples Nacional sem movimento · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; conferido; transmissão da contadora)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| competência (MM/AAAA); confirmação escrita do cliente de que não houve receita, nota nem movimento no mês | `entradas/confirmacao-sem-movimento.md` |
| consulta ao ISS e ao Domínio mostrando que não há notas na competência | `entradas/consulta-notas.md` |

## O que foi produzido

- `tabela-cnpj.md`: preparado pela IA a partir do meio do POP (`checklists/FIS-37.md`).
- `mensagem-cliente.md`: preparado pela IA a partir do meio do POP (`checklists/FIS-37.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| Confirmação x consulta de notas | sem movimento | nenhuma nota | OK |

## Fontes

- `fiscal:FIS-KB-001`: LC 123/2006: regras do Simples Nacional e do MEI que este POP aplica.
- `fiscal:FIS-KB-002`: Resolução CGSN 140/2018: regulamento do Simples Nacional (apuração, declaração, parcelamento).
- `fiscal:FIS-KB-003`: manuais oficiais do PGDAS-D, do PGMEI e dos parcelamentos do Simples, que descrevem as telas que a contadora usa.
- `fiscal:FIS-KB-004`: Perguntão do Simples Nacional e do MEI: interpretação oficial das regras do regime.
- `fiscal:FIS-KB-019`: documentação do Integra Contador por serviço (PGMEI, PGDASD, PARCSN, PARCMEI, SICALC, DCTFWEB, MIT), para a troca do checklist pela API quando a AC contratar.
- `softwares:IC-01`: catálogo de serviços do Integra Contador (idSistema e idServico) para conferir qual serviço da API substitui este checklist.
- `softwares:IC-02`: procuração do e-CAC exigida por serviço do Integra Contador, condição para usar a API no lugar do checklist.
- `comum:RFB-28`: IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação.
- `softwares:ECAC-06`: Termo de Uso da RFB, item 7.2: condutas vedadas, entre elas robôs e contornar procuração; por isso a IA prepara e a contadora clica no sistema da Receita.

## Pendências e lacunas

- transmissão no PGDAS-D pela contadora.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Transmitir a declaração zerada.

## Estado final

COM RESSALVA: a ficha do FIS-37 está pendente de conferência da Day; conferido; transmissão da contadora. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
