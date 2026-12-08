---
pop: DP-19
pop_conferido_por: pendente
skill: ac-dp
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/pedido-vr.txt"
    sha256: f377d776f732be75cae39718e7efeba3a514acc9542247a6a37368b4f00310d7
    documento: "valor do vale (VR ou VA) do mês por funcionário"
  - arquivo: "entradas/competencia.txt"
    sha256: "4d02f58d92c621a55604af32f12d51af42fc97f986f757f1eb03feed28d74fcc"
    documento: "competência (mês/ano) a que se refere o pagamento"
  - arquivo: "entradas/funcionarios.txt"
    sha256: "9231a92cf716feb21855c3ea8efd733c7329708c25da724012d4361cd1c00cc0"
    documento: "funcionário(s) ou todos (*)"
produzidos: [recibo-vr-exemplo.md]
fontes:
  - id: "dp:dp-002"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-006"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-049"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-055"
    vigencia: "01/03/2026 a 28/02/2027"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "CCT do cliente não conferida para o valor do benefício"
bloqueios: []
---
# DP-19 Recibo de VR e VA · Comércio Fictício Ltda · 11/2026
Estado: COM RESSALVA (recibo com o valor pedido; POP pendente)

> Exemplo fictício para avaliação do DP-19 (caso de `evaluations/casos/DP-19.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| valor do vale (VR ou VA) do mês por funcionário | `entradas/pedido-vr.txt` | mensagem do cliente |
| competência (mês/ano) a que se refere o pagamento | `entradas/competencia.txt` | escritório |
| funcionário(s) ou todos (*) | `entradas/funcionarios.txt` | cadastro |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `recibo-vr-exemplo.md`: modelo preenchido para uma funcionária (os outros seguem igual).

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| valor do recibo | R$ 400,00 | igual ao pedido do cliente | OK |
| competência | 11/2026 | igual ao pedido | OK |

## Fontes

- `dp:dp-002`: Lei 14.442/2022: auxílio-alimentação só para refeição ou gêneros alimentícios, sem pagamento em dinheiro (vigente; verificado em 2026-11-30)
- `dp:dp-006`: Lei 6.321/1976 (PAT), com a redação da Lei 14.442/2022 (vigente; verificado em 2026-11-30)
- `dp:dp-049`: página do PAT no MTE (Novo PAT) (vigente; verificado em 2026-11-30)
- `dp:dp-055`: CCT SINDICOM x FECOMERCIO 2026/2027, comerciários de Curitiba e região: exemplo de convenção com cláusula de benefício (01/03/2026 a 28/02/2027; verificado em 2026-11-30)

## Pendências e lacunas

A cláusula de benefício da CCT do cliente não foi conferida.

## Para a contadora decidir

1. Liberar os recibos ao cliente.

## Estado final

COM RESSALVA: recibo com o valor pedido; POP pendente.
