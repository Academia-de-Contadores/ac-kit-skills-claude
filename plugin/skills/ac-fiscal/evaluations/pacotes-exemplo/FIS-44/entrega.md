---
pop: FIS-44
pop_conferido_por: pendente
skill: ac-portais-governo
cliente: "Comércio Fictício de Utilidades Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T16:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/pedido-csc.csv"
    sha256: "45ca1786b32be918375c40fec5b8fc0f49881c3bef90f4a598ae29645878d8e8"
    documento: "pedido do CSC (CNPJ base, ambiente, sistema emissor, emissor autorizado, CSC válidos hoje)"
produzidos: [roteiro.md, roteiro.json, registro-csc.md]
fontes:
  - id: "fiscal:FIS-KB-131"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-048"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "LACUNA DE FONTE OFICIAL: a NPF 101/2014, citada na tela do CSC, não está na base"
bloqueios: []
---
# FIS-44 CSC da NFC-e no Receita/PR · Comércio Fictício de Utilidades Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; NPF 101/2014 fora da base)

> Exemplo fictício. Nenhum dado real (CNPJ e CPF com dígito verificador inválido de
> propósito). Gerado com os scripts da skill.

## Entradas

| Documento da ficha | Arquivo | sha256 (início) |
|---|---|---|
| pedido do CSC (CNPJ base, ambiente, sistema emissor, emissor... | `entradas/pedido-csc.csv` | `45ca1786b32b` |

## O que foi produzido

- `roteiro.md` e `roteiro.json` (`roteiro_portal.py montar` com a receita `portais/fis-44-csc-nfce-pr.md`): estado `aguardando_ok`.
- `registro-csc.md`: Id Token e situação, sem o código do CSC.

## Conferências

| Item | Documento | Conferência | Situação |
|---|---|---|---|
| CSC ativos antes | 0 | tabela CSC > Controle | OK (limite de 2) |
| Ambiente | produção | pedido | OK |
| CSC gravado no repositório ou no pacote | não | tarjado | OK |

## Fontes

- `fiscal:FIS-KB-131`: portal de documentos fiscais eletrônicos do PR (NFC-e): onde fica o serviço do CSC (não aberto na base; a tela do CSC vem do POP da Day)
- `fiscal:FIS-KB-048`: RICMS/PR: regras do ICMS e dos documentos fiscais no Paraná (LACUNA DE FONTE OFICIAL: a NPF 101/2014, citada na tela do CSC, não está na base)

## Pendências e lacunas

- A contadora confere no Bling se a primeira NFC-e sai autorizada com o Id Token 000001.

## Para a contadora decidir

1. Dar o ok no gate antes de solicitar o CSC.
2. Copiar o CSC direto para o Bling.

## Estado final

COM RESSALVA: POP ainda não conferido pela Day; NPF 101/2014 fora da base.
