---
pop: FIS-53
pop_conferido_por: pendente
skill: ac-fiscal
cliente: "Sócia Fictícia A (Tech Fictícia Ltda)"
competencia: "2026-11"
gerado_em: "2026-11-30T16:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/pedido-copia-irpf.csv"
    sha256: a273d777d266eac9e134302d836f39c5e37dc6311b71066a22e56bf807574727
    documento: "pedido da cópia (CPF, nome, ano-calendário, exercício, finalidade, acesso)"
produzidos: [checklist-preparado.json, mensagem-cliente.md]
fontes:
  - id: "softwares:ECAC-04"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-28"
    verificado_em: "2026-11-30"
  - id: "softwares:ECAC-06"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "o PDF da cópia fica para depois que a contadora baixar no e-CAC"
bloqueios: []
---
# FIS-53 Cópia da declaração do IRPF · Sócia Fictícia A (Tech Fictícia Ltda) · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; PDF depois do ato da contadora)

> Exemplo fictício. Nenhum dado real (CNPJ e CPF com dígito verificador inválido de
> propósito). Gerado com os scripts da skill.

## Entradas

| Documento da ficha | Arquivo | sha256 (início) |
|---|---|---|
| pedido da cópia (CPF, nome, ano-calendário, exercício, finalidade,... | `entradas/pedido-copia-irpf.csv` | `a273d777d266` |

## O que foi produzido

- `checklist-preparado.json` (`preparar_checklist.py montar` com `checklists/FIS-53.md`): 7 passos, 0 pendência(s).
- `mensagem-cliente.md`: rascunho com o nome do arquivo.

## Conferências

| Item | Documento | Conferência | Situação |
|---|---|---|---|
| CPF e nome | 111.222.333-00, Sócia Fictícia A | sócia da Tech no cadastro | OK |
| Exercício | 2026 (ano-calendário 2025) | pedido | OK |
| Acesso | procuração ativa | pedido | OK |

## Fontes

- `softwares:ECAC-04`: lista de serviços do e-CAC: Meu Imposto de Renda e Cópia de Declaração
- `comum:RFB-28`: IN RFB 2.320/2026, art. 13: vedada automação no e-CAC; a contadora faz
- `softwares:ECAC-06`: Termo de Uso da RFB, item 7.2.2: bots e scrapers vedados

## Pendências e lacunas

- O PDF só existe depois que a contadora baixar no e-CAC; a IA confere CPF, nome e exercício e renomeia.

## Para a contadora decidir

1. Baixar a cópia no e-CAC pelo checklist.
2. Rever o arquivo e a mensagem e decidir o envio.

## Estado final

COM RESSALVA: POP ainda não conferido pela Day; PDF depois do ato da contadora.
