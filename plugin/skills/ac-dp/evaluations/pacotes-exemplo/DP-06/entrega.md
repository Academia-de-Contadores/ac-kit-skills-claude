---
pop: DP-06
pop_conferido_por: pendente
skill: ac-dp
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/contratacao.csv"
    sha256: "471b704c4d6f33c06458ce74716df0f0736f6fc35813119a477146c65c22a6fb"
    documento: "descrição da atividade e da rotina (horário, quem manda, exclusividade, local)"
  - arquivo: "entradas/pedido.txt"
    sha256: f8bad617688501bff482bd9a4a67052aaa829f9274174e3fc1cd55916ed469b6
    documento: "tipo de contrato que o cliente quer"
  - arquivo: "entradas/prazo.txt"
    sha256: "36fe578890a5ab07a7e1c6a8a4466afa171f1326c251ed52f5cd325e06a66640"
    documento: "prazo e motivo, quando for contrato por prazo determinado"
produzidos: [orientacao.md]
fontes:
  - id: "dp:dp-001"
    vigencia: compilada
    verificado_em: "2026-11-30"
  - id: "dp:dp-152"
    vigencia: "texto original"
    verificado_em: "2026-11-30"
  - id: "dp:dp-153"
    vigencia: "texto original"
    verificado_em: "2026-11-30"
  - id: "dp:dp-085"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "artigos da CLT não lidos no texto oficial pela base"
  - "CCT da categoria não conferida (pode exigir regra própria para o temporário)"
bloqueios: []
---
# DP-06 Tipo de contrato de trabalho · Comércio Fictício Ltda · 11/2026
Estado: COM RESSALVA (orientação pronta; POP pendente)

> Exemplo fictício para avaliação do DP-06 (caso de `evaluations/casos/DP-06.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| descrição da atividade e da rotina (horário, quem manda, exclusividade, local) | `entradas/contratacao.csv` | informado pelo cliente |
| tipo de contrato que o cliente quer | `entradas/pedido.txt` | pedido do cliente |
| prazo e motivo, quando for contrato por prazo determinado | `entradas/prazo.txt` | informado pelo cliente |
| CCT da categoria | não veio | não obrigatória |
| para autônomo ou MEI: CNPJ, contrato de prestação de serviços e forma de pagamento | não veio | não se aplica: não é autônomo |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `orientacao.md`: mensagem ao cliente com a modalidade e o próximo passo.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| motivo do prazo | acréscimo transitório | art. 443, § 2º (regra do POP) | OK |
| substitui pessoal permanente | não | vedado pelo POP | OK |

## Fontes

- `dp:dp-001`: CLT: requisitos do vínculo de emprego (art. 3º), contrato por prazo determinado e de experiência (arts. 443, § 2º, 445 e 451), intermitente (arts. 443, § 3º, e 452-A), indenizações da rescisão antecipada (arts. 479 e 480) e multa por empregado sem registro (art. 47) (compilada; verificado em 2026-11-30)
- `dp:dp-152`: Lei 13.467/2017 (Reforma Trabalhista): criou o contrato intermitente (texto original; verificado em 2026-11-30)
- `dp:dp-153`: Lei 13.429/2017: trabalho temporário (altera a Lei 6.019/1974) (texto original; verificado em 2026-11-30)
- `dp:dp-085`: Lei 11.788/2008: estágio tem regra própria (DP-08) (vigente; verificado em 2026-11-30)

## Pendências e lacunas

CCT não conferida (entrada não obrigatória).

## Para a contadora decidir

1. Aprovar a orientação e mandar ao cliente.

## Estado final

COM RESSALVA: orientação pronta; POP pendente.
