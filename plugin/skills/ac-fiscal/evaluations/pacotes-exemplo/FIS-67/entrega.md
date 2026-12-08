---
pop: FIS-67
pop_conferido_por: pendente
skill: ac-portais-governo
cliente: "Comércio Fictício de Utilidades Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T16:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/pedido-certidao.csv"
    sha256: "2327771c75fc8e237e7fd69327c07303bc05e19c305166dfa5d30f218a336d0d"
    documento: "pedido da certidão (CNPJ, motivo, data em que precisa valer)"
  - arquivo: "entradas/cliente.json"
    sha256: "0bb87965763048efbb8032d2a789998273e79c3c64f8ae9e540551bbdfaa52d2"
    documento: "CNPJ do cliente com 14 dígitos: 22333444000100 (cadastro do cliente)"
produzidos: [roteiro.md, roteiro.json, certidoes.json]
fontes:
  - id: "dp:dp-007"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "LACUNA DE FONTE OFICIAL para a página de consulta da Caixa e a validade do CRF, que se lê no próprio certificado"
bloqueios: []
---
# FIS-67 Certificado de Regularidade do FGTS · Comércio Fictício de Utilidades Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; página da Caixa e validade do CRF sem fonte na base)

> Exemplo fictício. Nenhum dado real (CNPJ e CPF com dígito verificador inválido de
> propósito). Gerado com os scripts da skill.

## Entradas

| Documento da ficha | Arquivo | sha256 (início) |
|---|---|---|
| pedido da certidão (CNPJ, motivo, data em que precisa valer) | `entradas/pedido-certidao.csv` | `2327771c75fc` |
| CNPJ do cliente com 14 dígitos: 22333444000100 (cadastro do cliente) | `entradas/cliente.json` | `0bb879657630` |

## O que foi produzido

- `roteiro.md` e `roteiro.json` (`roteiro_portal.py montar` com a receita `portais/fis-67-crf-fgts.md`): estado `aguardando_ok`; o captcha é da contadora.
- `certidoes.json` (`controle_certidoes.py registrar`): CRF regular, número, emissão e validade.

## Conferências

| Item | Documento | Script | Situação |
|---|---|---|---|
| Situação na Caixa | REGULAR | regular | OK |
| Certificado | 2026113000000000001 | registrado | OK |
| Validade | 29/12/2026 | 29 dias | OK |
| Data de uso (licitação) | 10/12/2026 | antes da validade | OK |

## Fontes

- `dp:dp-007`: Lei 8.036/1990: regularidade perante o FGTS comprovada pelo Certificado de Regularidade (CRF) emitido pela Caixa (compilada da base; artigos não relidos nesta frente. LACUNA DE FONTE OFICIAL para a página de consulta da Caixa e a validade do CRF, que se lê no próprio certificado)

## Pendências e lacunas

- O PDF do CRF fica na pasta do cliente; no exemplo, só o registro.

## Para a contadora decidir

1. Conferir o registro e mandar o CRF para a licitação.

## Estado final

COM RESSALVA: POP ainda não conferido pela Day; página da Caixa e validade do CRF sem fonte na base.
