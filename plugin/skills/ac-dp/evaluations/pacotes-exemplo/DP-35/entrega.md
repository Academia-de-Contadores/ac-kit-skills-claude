---
pop: DP-35
pop_conferido_por: pendente
skill: ac-dp
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/pro-labore.txt"
    sha256: d1383d8feed2295238be2367426f994fd4b3ef43447aa453473cb798e5a199fa
    documento: "valor do pró-labore fixo do contribuinte (cadastrado, DP-33)"
  - arquivo: "entradas/regime.txt"
    sha256: "330c0933df53936d43b1929823a533223030c5f66114179364e8dc39dfea8f56"
    documento: "anexo do Simples ou regime da empresa"
  - arquivo: "entradas/recibo-pro-labore-2026-11.csv"
    sha256: ecd2ee376cc63bf5fb4b59863614d7b3e1488b90c213f4e7c07fe336ccb60a54
    documento: "recibo de pró-labore calculado no Domínio"
produzidos: [calculo-pro-labore.json]
fontes:
  - id: "dp:dp-008"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-033"
    vigencia: "2026-01-01 a 2026-12-31"
    verificado_em: "2026-11-30"
  - id: "dp:dp-034"
    vigencia: "2026-01-01 a 2026-12-31"
    verificado_em: "2026-11-30"
  - id: "comum:dp-013"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-035"
    vigencia: "2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-066"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-031"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "softwares:DOM-119"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "comum:RFB-28"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "artigos da Lei 8.212 não lidos no texto oficial pela base; INSS 2026 sem a portaria do DOU conferida (dp:dp-050)"
bloqueios: []
---
# DP-35 Pró-labore fixo · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (recibo do Domínio igual ao script; POP pendente)

> Exemplo fictício para avaliação do DP-35 (caso de `evaluations/casos/DP-35.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| valor do pró-labore fixo do contribuinte (cadastrado, DP-33) | `entradas/pro-labore.txt` | cadastro DP-33 |
| anexo do Simples ou regime da empresa | `entradas/regime.txt` | cliente.json |
| recibo de pró-labore calculado no Domínio | `entradas/recibo-pro-labore-2026-11.csv` | valores do recibo em PDF |
| dependentes para o IRRF | não veio | não obrigatória; sem dependentes informados |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `calculo-pro-labore.json`: saída de `calculo_eventos.py pro-labore`, com a memória e as fontes.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| INSS | R$ 495,00 | 11% x R$ 4.500,00 | OK |
| IRRF | R$ 0,00 | tabela R$ 0,00 com redução | OK |
| líquido | R$ 4.005,00 | R$ 4.005,00 | OK |

## Fontes

- `dp:dp-008`: Lei 8.212/1991: contribuinte individual, 11% retidos do pró-labore (art. 21 e art. 30, § 4º) e 20% da empresa (art. 22, III) (vigente; verificado em 2026-11-30)
- `dp:dp-033`: INSS 2026: teto do salário de contribuição (2026-01-01 a 2026-12-31; verificado em 2026-11-30)
- `dp:dp-034`: tabela mensal do IRRF 2026 (2026-01-01 a 2026-12-31; verificado em 2026-11-30)
- `comum:dp-013`: Lei 15.270/2025: redução mensal do IR até R$ 5.000,00 (vigente; verificado em 2026-11-30)
- `dp:dp-035`: Decreto 12.797/2025: salário mínimo de R$ 1.621,00 em 2026 (o pró-labore não fica abaixo dele, regra do POP DP-34) (2026; verificado em 2026-11-30)
- `dp:dp-066`: Domínio Folha, cadastrar contribuinte: sócio com pró-labore na categoria eSocial 723 (vigente; verificado em 2026-11-30)
- `dp:dp-031`: DCTFWeb, Guia Rápido: antes, os eventos de fechamento do eSocial; entrega até o dia 15 e DARF até o dia 20 (vigente; verificado em 2026-11-30)
- `softwares:DOM-119`: Domínio: enviar eventos periódicos ao eSocial (vigente; verificado em 2026-11-30)
- `comum:RFB-28`: IN RFB 2.320/2026: acesso ao e-CAC e procurações; nenhuma automação no e-CAC, a contadora faz o ato (vigente; verificado em 2026-11-30)

## Pendências e lacunas

Eventos, DCTFWeb e guia ainda não feitos (atos da contadora). Dependentes não informados: o cálculo usou zero.

## Para a contadora decidir

1. Enviar os eventos periódicos e emitir a guia no e-CAC.

## Estado final

COM RESSALVA: recibo do Domínio igual ao script; POP pendente.
