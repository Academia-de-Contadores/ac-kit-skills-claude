---
pop: DP-14
pop_conferido_por: pendente
skill: ac-dp
cliente: "Consultoria Zero Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/zerados-2026-11.csv"
    sha256: "1709bb98b4f493973083e5ed3dd0067dc264989430d141949925076192fbe0af"
    documento: "lista dos clientes zerados do mês com CNPJ"
  - arquivo: "entradas/confirmacao-cliente.txt"
    sha256: d3fb28e9fdbe02c5570ae7d4f7c3006486ab10042f7c3bd08e07c599f266189a
    documento: "confirmação do cliente de que não houve empregado, pró-labore, autônomo ou movimento no mês"
produzidos: [checklist-fechamento.md]
fontes:
  - id: "dp:dp-024"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-101"
    vigencia: "versão de 21/11/2023"
    verificado_em: "2026-11-30"
  - id: "softwares:DOM-57"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "softwares:DOM-127"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-031"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "comum:RFB-28"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "telas do eSocial web vêm do manual de 2023 (dp:dp-101); conferir na primeira execução"
bloqueios: []
---
# DP-14 Fechamento de cliente sem colaborador · Consultoria Zero Fictícia Ltda · 11/2026
Estado: COM RESSALVA (cliente confirmado como zerado; POP pendente)

> Exemplo fictício para avaliação do DP-14 (caso de `evaluations/casos/DP-14.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| lista dos clientes zerados do mês com CNPJ | `entradas/zerados-2026-11.csv` | 1 cliente na lista |
| confirmação do cliente de que não houve empregado, pró-labore, autônomo ou movimento no mês | `entradas/confirmacao-cliente.txt` | texto copiado do grupo |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `checklist-fechamento.md`: o que a IA conferiu e os passos que faltam à contadora.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| cliente zerado | sem movimento (cliente) | sem folha no Domínio | OK |

## Fontes

- `dp:dp-024`: MOS do eSocial S-1.3: fechamento da folha (S-1299) sem movimento (vigente; verificado em 2026-11-30)
- `dp:dp-101`: Manual do Usuário Web Geral do eSocial: Gestão da Folha e Encerrar Folha (versão de 21/11/2023; verificado em 2026-11-30)
- `softwares:DOM-57`: Domínio: enviar eSocial sem movimento (alternativa pelo sistema) (vigente; verificado em 2026-11-30)
- `softwares:DOM-127`: Domínio: DCTFWeb sem movimento (vigente; verificado em 2026-11-30)
- `dp:dp-031`: DCTFWeb, Guia Rápido: antes, os eventos de fechamento do eSocial; entrega até o dia 15 e DARF até o dia 20 (vigente; verificado em 2026-11-30)
- `comum:RFB-28`: IN RFB 2.320/2026: acesso ao e-CAC e procurações; nenhuma automação no e-CAC, a contadora faz o ato (vigente; verificado em 2026-11-30)

## Pendências e lacunas

O fechamento e o recibo ainda não foram feitos: são atos da contadora.

## Para a contadora decidir

1. Encerrar a folha no eSocial e salvar o recibo da DCTFWeb zerada.

## Estado final

COM RESSALVA: cliente confirmado como zerado; POP pendente.
