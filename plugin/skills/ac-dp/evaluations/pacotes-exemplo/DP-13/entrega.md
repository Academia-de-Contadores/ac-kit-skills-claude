---
pop: DP-13
pop_conferido_por: pendente
skill: ac-dp
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/folha-averiguada-2026-11.txt"
    sha256: "1cbfbfc488d449798c8d762c24d6080f054ac0aba67b10c7ceddc224a300dcbd"
    documento: "folha do mês calculada e averiguada pelo cliente (DP-11)"
  - arquivo: "entradas/encargos-empresa-2026-11.csv"
    sha256: "736dccdf0c5b11558f08b19ea418a627ba42ba44581c7529bd8cbcf5eff318dd"
    documento: "relatório de encargos da folha no Domínio (INSS e retenções)"
  - arquivo: "entradas/resumo-dctfweb-2026-11.csv"
    sha256: "9f05237dcc804de5818ab4b70d6e9eafab5e216c252878a2000aaf16021abed0"
    documento: "resumo da DCTFWeb com o saldo a pagar, depois do fechamento"
produzidos: [conferencia-dctfweb.md]
fontes:
  - id: "dp:dp-024"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-016"
    vigencia: "S-1.3, NT 08/2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-031"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-029"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "softwares:DOM-119"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "softwares:DOM-115"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "softwares:DOM-118"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "comum:RFB-28"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "prazos da DCTFWeb (dia 15 e dia 20) vêm do Guia Rápido sem data (dp:dp-031); conferir com a IN RFB 2.237/2024"
bloqueios: []
---
# DP-13 Eventos periódicos do eSocial · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (saldo da DCTFWeb igual ao relatório de encargos; POP pendente)

> Exemplo fictício para avaliação do DP-13 (caso de `evaluations/casos/DP-13.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| folha do mês calculada e averiguada pelo cliente (DP-11) | `entradas/folha-averiguada-2026-11.txt` | ok do cliente registrado |
| relatório de encargos da folha no Domínio (INSS e retenções) | `entradas/encargos-empresa-2026-11.csv` | valores fictícios |
| resumo da DCTFWeb com o saldo a pagar, depois do fechamento | `entradas/resumo-dctfweb-2026-11.csv` | lido do resumo em PDF |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `conferencia-dctfweb.md`: total do relatório de encargos x saldo a pagar da DCTFWeb.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| saldo a pagar | R$ 1.039,94 | igual ao total do relatório de encargos | OK |

## Fontes

- `dp:dp-024`: MOS do eSocial S-1.3: eventos periódicos S-1200, S-1210 e fechamento S-1299 (vigente; verificado em 2026-11-30)
- `dp:dp-016`: leiautes do eSocial S-1.3 dos eventos S-1200, S-1210 e S-1299 (S-1.3, NT 08/2026; verificado em 2026-11-30)
- `dp:dp-031`: DCTFWeb, Guia Rápido: antes, os eventos de fechamento do eSocial; entrega até o dia 15 e DARF até o dia 20 (vigente; verificado em 2026-11-30)
- `dp:dp-029`: página oficial da DCTFWeb (IN RFB 2.237/2024): manuais e guia (vigente; verificado em 2026-11-30)
- `softwares:DOM-119`: Domínio: enviar eventos periódicos ao eSocial (vigente; verificado em 2026-11-30)
- `softwares:DOM-115`: Domínio: transmitir a DCTFWeb (vigente; verificado em 2026-11-30)
- `softwares:DOM-118`: Domínio: identificar diferenças da folha na DCTFWeb (vigente; verificado em 2026-11-30)
- `comum:RFB-28`: IN RFB 2.320/2026: acesso ao e-CAC e procurações; nenhuma automação no e-CAC, a contadora faz o ato (vigente; verificado em 2026-11-30)

## Pendências e lacunas

Guia do INSS ainda não emitida: o ato no e-CAC é da contadora.

## Para a contadora decidir

1. Emitir no e-CAC a guia e o recibo da DCTFWeb e enviar ao cliente.

## Estado final

COM RESSALVA: saldo da DCTFWeb igual ao relatório de encargos; POP pendente.
