---
pop: DP-36
pop_conferido_por: pendente
skill: ac-dp
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/empresa.txt"
    sha256: d74a3e9133c9dbdba2ac48f26272dd2b37a5efcc7c505a0a95f9ddbc46fa9183
    documento: "empresa e funcionário"
  - arquivo: "entradas/data.txt"
    sha256: "88824b222ba7728d206ecacbdf270583f2026e363de0ade7d45d34f3eae1a19b"
    documento: "data da rescisão"
  - arquivo: "entradas/liquido.txt"
    sha256: "6d09a76040b43dcccbae0b4c7ce06b95b03a561d20953f2ee764b5513e920524"
    documento: "valor a pagar (líquido do recibo de rescisão)"
  - arquivo: "entradas/limite.txt"
    sha256: f2fa00be579fb1a08754243fa2ed6dbca92b63202c7e7d562a674231c5d65475
    documento: "data limite de pagamento"
produzidos: [mensagem.md, cobranca.md]
fontes:
  - id: "dp:dp-001"
    vigencia: compilada
    verificado_em: "2026-11-30"
  - id: "dp:dp-022"
    vigencia: "S-1.3, NT 08/2026"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "art. 477 da CLT não lido no texto oficial pela base"
bloqueios: []
---
# DP-36 Após a rescisão · Comércio Fictício Ltda · 11/2026
Estado: COM RESSALVA (mensagem pronta com valor e prazo; POP pendente)

> Exemplo fictício para avaliação do DP-36 (caso de `evaluations/casos/DP-36.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| empresa e funcionário | `entradas/empresa.txt` | cadastro |
| data da rescisão | `entradas/data.txt` | DP-37 |
| valor a pagar (líquido do recibo de rescisão) | `entradas/liquido.txt` | recibo do Domínio |
| data limite de pagamento | `entradas/limite.txt` | script |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `mensagem.md`: aviso de valor, prazo e assinaturas.
- `cobranca.md`: segunda mensagem de cobrança.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| data limite | 2026-11-20 | 10 dias do término | OK |
| valor | R$ 7.900,00 | igual ao recibo | OK |

## Fontes

- `dp:dp-001`: CLT: aviso prévio (art. 487), prazo de 10 dias para pagar a rescisão (art. 477, § 6º) e férias na rescisão (art. 146) (compilada; verificado em 2026-11-30)
- `dp:dp-022`: eSocial, Tabela 19: motivos de desligamento (S-1.3, NT 08/2026; verificado em 2026-11-30)

## Pendências e lacunas

Assinatura e comprovante de pagamento: depois do envio.

## Para a contadora decidir

1. Aprovar e enviar a mensagem ao cliente.

## Estado final

COM RESSALVA: mensagem pronta com valor e prazo; POP pendente.
