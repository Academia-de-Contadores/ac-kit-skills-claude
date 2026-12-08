---
pop: FIS-20
pop_conferido_por: pendente
skill: ac-irpf
cliente: "Cliente PF Fictício 1"
competencia: "2026-11"
gerado_em: "2026-11-30T23:55:44+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/documentos-recebidos.md"
    sha256: b0d0a3c846cfaba29f22cdd4caad3b0d1a722fec1b4a9bc92efed29a954a316d
    documento: "documentos do cliente (identificação, rendimentos, dedutíveis, patrimônio e dívidas)"
produzidos: [checklist-documentos.md, analise-fichas.md, anti-malha.md]
fontes:
  - id: "fiscal:FIS-KB-022"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-014"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-036"
    verificado_em: "2026-11-30"
  - id: "dp:dp-034"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-28"
    verificado_em: "2026-11-30"
  - id: "softwares:ECAC-06"
    verificado_em: "2026-11-30"
reverificar_em: "2027-02-01"
ressalvas:
  - "Regras do exercício: LACUNA DE FONTE OFICIAL até a publicação da Receita"
  - "Informe do banco B pendente"
bloqueios: []
---
# FIS-20 IRPF com processo blindado: política assinada, triagem, checklist, análise com IA, revisão anti-malha, transmissão e pós-envio · Cliente PF Fictício 1 · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; dossiê com pendência; a transmissão é da contadora)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| documentos do cliente (identificação, rendimentos, dedutíveis, patrimônio e dívidas) | `entradas/documentos-recebidos.md` |

## O que foi produzido

- `checklist-documentos.md`: preparado pela IA a partir do meio do POP (`checklists/FIS-20.md`).
- `analise-fichas.md`: preparado pela IA a partir do meio do POP (`checklists/FIS-20.md`).
- `anti-malha.md`: preparado pela IA a partir do meio do POP (`checklists/FIS-20.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| Documentação completa | 3 de 4 documentos | não há | FALTA |

## Fontes

- `fiscal:FIS-KB-022`: Lei 9.250/1995 (IRPF): rendimentos, deduções e declaração da pessoa física; Lei 9.249/1995 (IRPJ e CSLL).
- `fiscal:FIS-KB-014`: Lei 15.270/2025: tributação de dividendos e IR mínimo da pessoa física (IRPFM).
- `fiscal:FIS-KB-036`: Perguntas e Respostas da Receita, inclusive o da DIRPF do exercício, que a contadora confere a cada temporada.
- `dp:dp-034`: tabela mensal do IRRF de 2026 e a redução da Lei 15.270, usadas para conferir o imposto da pessoa física.
- `comum:RFB-28`: IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação.
- `softwares:ECAC-06`: Termo de Uso da RFB, item 7.2: condutas vedadas, entre elas robôs e contornar procuração; por isso a IA prepara e a contadora clica no sistema da Receita.

## Pendências e lacunas

- informe do banco B.
- regras do exercício 2027 (prazos e limites): LACUNA DE FONTE OFICIAL até a Receita publicar.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Cobrar o informe do banco B.
3. Preencher e transmitir no programa da Receita depois da análise.

## Estado final

COM RESSALVA: a ficha do FIS-20 está pendente de conferência da Day; dossiê com pendência; a transmissão é da contadora. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
