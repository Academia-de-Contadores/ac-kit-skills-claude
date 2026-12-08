---
pop: FIS-13
pop_conferido_por: pendente
skill: ac-reforma-tributaria-rag
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:22+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/plano-fis10.md"
    sha256: "7bd099082c4f7cd8bd5dec66650ac3a4fdf6918a2f32c0d83b7b416d1f12bf92"
    documento: "plano de ação do FIS-10 (ações A-01 a A-10, com responsável, marco e evidência)"
  - arquivo: "entradas/tarefas.csv"
    sha256: "7e824b9e9d5087c907e3fd89e8da0b19d41e2f222263c18b0aa893f28d3036c7"
    documento: "situação das tarefas e pendências"
produzidos: [pauta-ciclo.md, registro-decisoes.md]
fontes:
  - id: "fiscal:FIS-KB-018"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-025"
    verificado_em: "2026-11-30"
reverificar_em: "2026-12-16"
ressalvas:
  - "A-03 aguarda resolução do Senado"
bloqueios: []
---
# FIS-13 Acompanhamento da Reforma: pacotes Essencial, Completo e Premium · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; pauta e registro prontos; envio depende do ok)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| plano de ação do FIS-10 (ações A-01 a A-10, com responsável, marco e evidência) | `entradas/plano-fis10.md` |
| situação das tarefas e pendências | `entradas/tarefas.csv` |

## O que foi produzido

- `pauta-ciclo.md`: preparado pela IA a partir do meio do POP (`checklists/FIS-13.md`).
- `registro-decisoes.md`: preparado pela IA a partir do meio do POP (`checklists/FIS-13.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| Tarefas no prazo | 3 tarefas | 1 feita, 1 em andamento, 1 pendente | OK |

## Fontes

- `fiscal:FIS-KB-018`: RAG da reforma tributária da AC (v2.3): fichas, contrato de busca e simulação da CBS de 2027 usados pela skill ac-reforma-tributaria-rag.
- `fiscal:FIS-KB-025`: Anexo VIII da NFS-e (item de serviço x NBS x cClassTrib x cIndOp) para as tarefas de cadastro do plano de adequação.

## Pendências e lacunas

- A-03 depende da alíquota da CBS de 2027.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Aprovar a pauta e a minuta do registro antes de enviar ao cliente.

## Estado final

COM RESSALVA: a ficha do FIS-13 está pendente de conferência da Day; pauta e registro prontos; envio depende do ok. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
