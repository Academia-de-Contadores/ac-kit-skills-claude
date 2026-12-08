---
pop: DP-08
pop_conferido_por: pendente
skill: ac-dp
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/partes.csv"
    sha256: "0f254f8c886e66c76ca3b992f7f6e5b3dcdd991f6375cdafceb10599fc789ba1"
    documento: "dados da empresa, do estagiário e da instituição de ensino"
  - arquivo: "entradas/estagio.csv"
    sha256: e4c7f8a89842741ed81975cca46d3d2782ad664272547cb43d8594fb5d8bb8b1
    documento: "curso, semestre, jornada, bolsa, auxílio-transporte, início e fim"
  - arquivo: "entradas/apolice.txt"
    sha256: "3ac4975bf74826510f2bed67e3a960aed767c7daaa61c1da84b3705757a38704"
    documento: "apólice do seguro contra acidentes pessoais"
  - arquivo: "entradas/matricula.txt"
    sha256: "16f7f79f23469b28dd40651b0d20cbadfa86c692d403d2dcb86de1becc97dc7c"
    documento: "comprovante de matrícula"
produzidos: [termo-campos.md]
fontes:
  - id: "dp:dp-085"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "limites de jornada e duração da Lei 11.788 não lidos no texto oficial pela base"
bloqueios: []
---
# DP-08 Contrato de estágio · Comércio Fictício Ltda · 11/2026
Estado: COM RESSALVA (termo adaptado; limites da lei a conferir e POP pendente)

> Exemplo fictício para avaliação do DP-08 (caso de `evaluations/casos/DP-08.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| dados da empresa, do estagiário e da instituição de ensino | `entradas/partes.csv` | dados fictícios |
| curso, semestre, jornada, bolsa, auxílio-transporte, início e fim | `entradas/estagio.csv` | pedido do cliente |
| apólice do seguro contra acidentes pessoais | `entradas/apolice.txt` | resumo do PDF |
| comprovante de matrícula | `entradas/matricula.txt` | resumo do PDF |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `termo-campos.md`: valores de cada campo do termo.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| seguro | apólice AP-0000 | Lei 11.788, art. 9º | OK |
| matrícula | ativa | Lei 11.788 | OK |
| jornada e duração | 6h/30h, 12 meses | conferir arts. 10 e 11 no texto oficial | A CONFERIR |

## Fontes

- `dp:dp-085`: Lei 11.788/2008: termo de compromisso entre empresa, estagiário e instituição, seguro contra acidentes pessoais (art. 9º), jornada (art. 10), duração máxima (art. 11), bolsa e auxílio-transporte no estágio não obrigatório (art. 12) e recesso (art. 13) (vigente; verificado em 2026-11-30)

## Pendências e lacunas

Plano de atividades ainda não veio da instituição.

## Para a contadora decidir

1. Conferir os arts. 10 e 11 da Lei 11.788 e aprovar o termo.

## Estado final

COM RESSALVA: termo adaptado; limites da lei a conferir e POP pendente.
