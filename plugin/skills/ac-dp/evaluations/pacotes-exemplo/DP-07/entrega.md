---
pop: DP-07
pop_conferido_por: pendente
skill: ac-dp
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/partes.csv"
    sha256: c6d6d428f80f2b127b942b13767a12ec2a7aa19acbcaddb833cb7205a3778f59
    documento: "qualificação do contratante e do MEI (nome, CPF, RG, endereço, CNPJ e inscrição municipal)"
  - arquivo: "entradas/servico.txt"
    sha256: "41348c84e8275845772f4a07ea355b14ea6cc056e1f2517db26b1c0d88595fc5"
    documento: "objeto do serviço e atividades"
  - arquivo: "entradas/valores.txt"
    sha256: "1abd16f4d18e175430e033f439a758ac6c26ae121515631af5febae1d5583cb3"
    documento: "valor, forma de pagamento, prazo e reajuste"
  - arquivo: "entradas/ccmei.txt"
    sha256: a113f761b0535394cd30fc3f41fb200f99928a1ab573187708a971a74abfb74d
    documento: "CCMEI ou cartão CNPJ do MEI com a atividade"
produzidos: [minuta-campos.md]
fontes:
  - id: "comum:FED-13"
    vigencia: compilada
    verificado_em: "2026-11-30"
  - id: "dp:dp-001"
    vigencia: compilada
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "arts. 18-A e 18-B da LC 123 não lidos no texto da base"
bloqueios: []
---
# DP-07 Contrato com MEI · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (minuta preenchida; POP pendente)

> Exemplo fictício para avaliação do DP-07 (caso de `evaluations/casos/DP-07.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| qualificação do contratante e do MEI (nome, CPF, RG, endereço, CNPJ e inscrição municipal) | `entradas/partes.csv` | cadastro e pedido |
| objeto do serviço e atividades | `entradas/servico.txt` | pedido do cliente |
| valor, forma de pagamento, prazo e reajuste | `entradas/valores.txt` | pedido do cliente |
| CCMEI ou cartão CNPJ do MEI com a atividade | `entradas/ccmei.txt` | resumo do PDF |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `minuta-campos.md`: valores de cada campo do modelo.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| atividade x CNAE | design | 7410-2/02 no CCMEI | OK |
| sinais de vínculo | sem horário nem exclusividade | CLT, art. 3º | OK |

## Fontes

- `comum:FED-13`: LC 123/2006: regime do MEI (art. 18-A) e contratação de MEI para hidráulica, eletricidade, pintura, alvenaria, carpintaria e manutenção (art. 18-B) (compilada; verificado em 2026-11-30)
- `dp:dp-001`: CLT, art. 3º: requisitos do vínculo de emprego (pessoalidade, não eventualidade, subordinação e salário) (compilada; verificado em 2026-11-30)

## Pendências e lacunas

Testemunhas não informadas.

## Para a contadora decidir

1. Aprovar a minuta e indicar as testemunhas.

## Estado final

COM RESSALVA: minuta preenchida; POP pendente.
