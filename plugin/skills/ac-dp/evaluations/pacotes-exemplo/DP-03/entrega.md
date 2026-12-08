---
pop: DP-03
pop_conferido_por: pendente
skill: ac-dp
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/documentos.txt"
    sha256: "9ad6555cb438a83264ca7d32f5116a86cc61011c13abca6dd06ace74b4c63951"
    documento: "dados pessoais, da carteira de trabalho, do RG, do endereço e dos dependentes do funcionário (ver seções do formulário)"
produzidos: [ficha-dp03.md]
fontes:
  - id: "dp:dp-065"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-016"
    vigencia: "S-1.3, NT 08/2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-038"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-148"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "PIS não veio: o lançamento no Domínio espera esse dado"
bloqueios: []
---
# DP-03 Cadastro de novo funcionário · Comércio Fictício Ltda · 11/2026
Estado: COM RESSALVA (ficha preenchida com o PIS faltando; POP pendente)

> Exemplo fictício para avaliação do DP-03 (caso de `evaluations/casos/DP-03.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| dados pessoais, da carteira de trabalho, do RG, do endereço e dos dependentes do funcionário (ver seções do formulário) | `entradas/documentos.txt` | documentos fictícios |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `ficha-dp03.md`: formulário preenchido com a situação de cada campo.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| nome e CPF | RG, CPF e CTPS | iguais nos três | OK |
| PIS | não veio | pedir ao funcionário ou ver no Meu INSS | FALTA |

## Fontes

- `dp:dp-065`: Domínio Folha, cadastrar empregado (S-2200): campos do cadastro que o formulário alimenta (vigente; verificado em 2026-11-30)
- `dp:dp-016`: leiautes do eSocial S-1.3: evento S-2200 (admissão) (S-1.3, NT 08/2026; verificado em 2026-11-30)
- `dp:dp-038`: CBO: código da ocupação do cargo (vigente; verificado em 2026-11-30)
- `dp:dp-148`: brutils-python: conferência do dígito do CPF e do PIS (ferramenta, não regra) (vigente; verificado em 2026-11-30)

## Pendências e lacunas

PIS do funcionário faltando.

## Para a contadora decidir

1. Pedir o PIS ao funcionário e liberar o lançamento no Domínio (DP-09).

## Estado final

COM RESSALVA: ficha preenchida com o PIS faltando; POP pendente.
