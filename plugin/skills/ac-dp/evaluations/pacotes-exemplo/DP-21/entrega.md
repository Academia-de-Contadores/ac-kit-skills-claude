---
pop: DP-21
pop_conferido_por: pendente
skill: ac-dp
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/ferias-dp23.txt"
    sha256: "15637b6012d15dc8af4daa22e61b5c0872034ebdf8f8f636c5289739c8c0ef11"
    documento: "férias calculadas no Domínio (DP-23): início, fim do gozo e retorno"
  - arquivo: "entradas/funcionario.txt"
    sha256: f320d05f15f9ebcac26e34b69e79199069b309078dcc665dfe4df0b2ae6b5495
    documento: "dados do funcionário para o aviso (nome, CTPS, período aquisitivo)"
produzidos: [calculo-ferias.json, aviso-ferias.md]
fontes:
  - id: "dp:dp-001"
    vigencia: compilada
    verificado_em: "2026-11-30"
  - id: "dp:dp-062"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "artigos da CLT não lidos no texto oficial pela base"
bloqueios: []
---
# DP-21 Aviso prévio de férias · Comércio Fictício Ltda · 11/2026
Estado: COM RESSALVA (aviso dentro do prazo; POP pendente)

> Exemplo fictício para avaliação do DP-21 (caso de `evaluations/casos/DP-21.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| férias calculadas no Domínio (DP-23): início, fim do gozo e retorno | `entradas/ferias-dp23.txt` | recibo do DP-23 |
| dados do funcionário para o aviso (nome, CTPS, período aquisitivo) | `entradas/funcionario.txt` | cadastro |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `calculo-ferias.json`: datas do script.
- `aviso-ferias.md`: modelo preenchido.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| data do aviso | 30/11/2026 | até 2026-12-05 | OK |

## Fontes

- `dp:dp-001`: CLT: férias (arts. 129 a 145): dias pelas faltas (art. 130), aviso com 30 dias (art. 135), abono de 1/3 (art. 143) e pagamento até 2 dias antes (art. 145) (compilada; verificado em 2026-11-30)
- `dp:dp-062`: Domínio Folha, calcular férias (S-2230): Processos, Férias, Individual, com abono e envio ao eSocial (vigente; verificado em 2026-11-30)

## Pendências e lacunas

Assinatura da funcionária: depois do envio.

## Para a contadora decidir

1. Emitir o aviso no Domínio e mandar ao cliente para a assinatura da funcionária.

## Estado final

COM RESSALVA: aviso dentro do prazo; POP pendente.
