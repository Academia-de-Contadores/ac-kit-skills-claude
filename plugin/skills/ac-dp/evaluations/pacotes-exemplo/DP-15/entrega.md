---
pop: DP-15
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
    sha256: "7d63269f9d347c894ba6d021ae3b17274fee237b9518c956e0fb54fac729edc9"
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
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "telas do eSocial web vêm do manual de 2023 (dp:dp-101); conferir na primeira execução"
bloqueios: []
---
# DP-15 Fechamento do DP de cliente sem movimento · Consultoria Zero Fictícia Ltda · 11/2026
Estado: COM RESSALVA (cliente confirmado sem movimento; POP pendente)

> Exemplo fictício para avaliação do DP-15 (caso de `evaluations/casos/DP-15.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| lista dos clientes zerados do mês com CNPJ | `entradas/zerados-2026-11.csv` | 1 cliente na lista |
| confirmação do cliente de que não houve empregado, pró-labore, autônomo ou movimento no mês | `entradas/confirmacao-cliente.txt` | texto copiado do grupo |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `checklist-fechamento.md`: o que a IA conferiu e o passo que falta à contadora.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| cliente sem movimento | confirmado pelo cliente | sem folha no Domínio | OK |

## Fontes

- `dp:dp-024`: MOS do eSocial S-1.3: fechamento da folha (S-1299) sem movimento (vigente; verificado em 2026-11-30)
- `dp:dp-101`: Manual do Usuário Web Geral do eSocial: Gestão da Folha e Encerrar Folha (versão de 21/11/2023; verificado em 2026-11-30)
- `softwares:DOM-57`: Domínio: enviar eSocial sem movimento (alternativa pelo sistema) (vigente; verificado em 2026-11-30)

## Pendências e lacunas

Encerramento ainda não feito: ato da contadora.

## Para a contadora decidir

1. Encerrar a folha no eSocial.

## Estado final

COM RESSALVA: cliente confirmado sem movimento; POP pendente.
