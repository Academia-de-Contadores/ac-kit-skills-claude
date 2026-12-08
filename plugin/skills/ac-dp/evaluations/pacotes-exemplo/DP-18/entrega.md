---
pop: DP-18
pop_conferido_por: pendente
skill: ac-dp
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/vt-cadastro.csv"
    sha256: "62dccf1ed40cc32848c6be23162632d79ed676ac5dfcf8e6bca1e879f038907b"
    documento: "funcionário com vale-transporte cadastrado no Domínio (itinerário, tarifa e vales por dia)"
  - arquivo: "entradas/dias-uteis.txt"
    sha256: b09fa6115eabf0b3b1cdde903b3c6239bed1ebf5c6001a79ad86e9cb8adba786
    documento: "quantidade de dias úteis do mês"
  - arquivo: "entradas/salario-basico.txt"
    sha256: "75da438c6612820b934614cef97b97f0d25ede9184244f9098b0a364d5d4e3eb"
    documento: "salário básico do funcionário"
produzidos: [calculo-vale-transporte.json, recibo-vale-transporte.md]
fontes:
  - id: "dp:dp-005"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-039"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "softwares:DOM-03"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "trechos do recibo continuam [A VALIDAR] (print cortado no POP)"
  - "artigo da Lei 7.418 não lido no texto oficial pela base (ressalva de dados/parametros-trabalhistas.json)"
bloqueios: []
---
# DP-18 Recibo de vale-transporte · Comércio Fictício Ltda · 11/2026
Estado: COM RESSALVA (valores do recibo batem com o script; POP pendente e modelo com trechos a validar)

> Exemplo fictício para avaliação do DP-18 (caso de `evaluations/casos/DP-18.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| funcionário com vale-transporte cadastrado no Domínio (itinerário, tarifa e vales por dia) | `entradas/vt-cadastro.csv` | cadastro no Domínio |
| quantidade de dias úteis do mês | `entradas/dias-uteis.txt` | informado pelo cliente |
| salário básico do funcionário | `entradas/salario-basico.txt` | cadastro no Domínio |
| declaração de opção pelo vale-transporte assinada pelo funcionário | não veio | não obrigatória |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `calculo-vale-transporte.json`: saída do script com a memória da conta.
- `recibo-vale-transporte.md`: modelo preenchido.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| vales do mês | 42 | 2 x 21 = 42 | OK |
| desconto do empregado | R$ 138,00 | menor entre 6% x R$ 2.300,00 e R$ 252,00 | OK |
| parte da empresa | R$ 114,00 | R$ 252,00 - R$ 138,00 | OK |

## Fontes

- `dp:dp-005`: Lei 7.418/1985, art. 4º, parágrafo único: desconto do empregado limitado a 6% do salário básico; a empresa paga o que passar (vigente; verificado em 2026-11-30)
- `dp:dp-039`: Decreto 10.854/2021: regulamento do vale-transporte (vigente; verificado em 2026-11-30)
- `softwares:DOM-03`: Central de Soluções Domínio, Folha: cadastro e lançamento do vale-transporte e recibos (vigente; verificado em 2026-11-30)

## Pendências e lacunas

Declaração de opção do vale-transporte não veio (não obrigatória neste exemplo).

## Para a contadora decidir

1. Liberar o recibo ao cliente.
2. Mandar à base o recibo inteiro para tirar os [A VALIDAR] do modelo.

## Estado final

COM RESSALVA: valores do recibo batem com o script; POP pendente e modelo com trechos a validar.
