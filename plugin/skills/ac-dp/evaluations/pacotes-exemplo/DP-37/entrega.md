---
pop: DP-37
pop_conferido_por: pendente
skill: ac-dp
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/datas.txt"
    sha256: "4b283c68eebf3cb57f1e951a6b6f5bb35f6ad64e6d86fc6bb5800aa1a2f18086"
    documento: "datas de dispensa e de pagamento"
  - arquivo: "entradas/tipo.txt"
    sha256: "3cee36fb2b915813a50e6e2693c705449fb07fb6414a20ac1d4799034b6be8b1"
    documento: "tipo de rescisão e do aviso, com a comprovação (carta de pedido, aviso assinado)"
  - arquivo: "entradas/eventos.csv"
    sha256: "8a3243852d597ba47177b77518c27ec89a4098d2689a0529d44c2b5009bc0373"
    documento: "eventos do mês (falta, horas extras, atestados, atrasos, VA e VT)"
  - arquivo: "entradas/saldo-fgts.txt"
    sha256: b6295c70e89a70592f4be5a34856d82b46942cdf0fcb4732879c978aef1ae11d
    documento: "saldo do FGTS para fins rescisórios"
produzidos: [calculo-rescisao.json, checklist-rescisao.md]
fontes:
  - id: "dp:dp-001"
    vigencia: compilada
    verificado_em: "2026-11-30"
  - id: "dp:dp-011"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-007"
    vigencia: compilada
    verificado_em: "2026-11-30"
  - id: "dp:dp-022"
    vigencia: "S-1.3, NT 08/2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-028"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-043"
    vigencia: "última atualização do livro: Res. 225/2025"
    verificado_em: "2026-11-30"
  - id: "dp:dp-047"
    vigencia: "NO 13/2026 de 19/11/2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-024"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "INSS, IRRF e FGTS sobre as verbas não refeitos aqui (incidência por rubrica fica com o calculo_folha.py)"
  - "artigos da CLT e da Lei 8.036 não lidos no texto oficial pela base"
bloqueios: []
---
# DP-37 Rescisão de funcionário · Comércio Fictício Ltda · 11/2026
Estado: COM RESSALVA (verbas e prazo pelo script; POP pendente)

> Exemplo fictício para avaliação do DP-37 (caso de `evaluations/casos/DP-37.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| datas de dispensa e de pagamento | `entradas/datas.txt` | informado pelo cliente |
| tipo de rescisão e do aviso, com a comprovação (carta de pedido, aviso assinado) | `entradas/tipo.txt` | cópia do aviso na pasta do cliente |
| eventos do mês (falta, horas extras, atestados, atrasos, VA e VT) | `entradas/eventos.csv` | sem eventos no mês |
| saldo do FGTS para fins rescisórios | `entradas/saldo-fgts.txt` | consulta fictícia |
| ASO demissional | não veio | não obrigatória |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `calculo-rescisao.json`: verbas, memória e fontes.
- `checklist-rescisao.md`: itens do POP feitos ou faltando.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| saldo de salário | R$ 766,67 | R$ 2.300,00 / 30 x 10 dias | OK |
| aviso prévio indenizado | R$ 2.760,00 | R$ 2.300,00 / 30 x 36 dias | OK |
| 13º salário proporcional | R$ 2.300,00 | R$ 2.300,00 x avos / 12 | OK |
| férias proporcionais | R$ 2.108,33 | R$ 2.300,00 x 30/30 dias x 11/12 avos | OK |
| 1/3 sobre férias proporcionais | R$ 702,78 | férias proporcionais / 3 | OK |
| multa do FGTS | R$ 2.392,00 | 40% x R$ 5.980,00 | OK |

## Fontes

- `dp:dp-001`: CLT: aviso prévio (art. 487), prazo de 10 dias para pagar a rescisão (art. 477, § 6º) e férias na rescisão (art. 146) (compilada; verificado em 2026-11-30)
- `dp:dp-011`: Lei 12.506/2011: aviso prévio de 30 dias mais 3 por ano completo, até 90 (vigente; verificado em 2026-11-30)
- `dp:dp-007`: Lei 8.036/1990, art. 18: multa de 40% do FGTS na dispensa sem justa causa (20% no acordo) (compilada; verificado em 2026-11-30)
- `dp:dp-022`: eSocial, Tabela 19: motivos de desligamento (S-1.3, NT 08/2026; verificado em 2026-11-30)
- `dp:dp-028`: FGTS Digital, Perguntas Frequentes: recolhimento pelo FGTS Digital desde a competência 03/2024; guia rescisória até 10 dias do desligamento (vigente; verificado em 2026-11-30)
- `dp:dp-043`: TST, Súmulas 157, 171, 261 e 328: 13º e férias proporcionais no pedido de demissão e terço de férias (última atualização do livro: Res. 225/2025; verificado em 2026-11-30)
- `dp:dp-047`: FGTS Digital, Nota Orientativa 13/2026: FGTS do 13º e da competência do desligamento (NO 13/2026 de 19/11/2026; verificado em 2026-11-30)
- `dp:dp-024`: MOS do eSocial S-1.3: evento S-2299 (desligamento) (vigente; verificado em 2026-11-30)

## Pendências e lacunas

ASO demissional não veio (não obrigatório neste exemplo).

## Para a contadora decidir

1. Calcular a rescisão no Domínio, conferir com a planilha e enviar o S-2299.

## Estado final

COM RESSALVA: verbas e prazo pelo script; POP pendente.
