---
pop: FIS-68
pop_conferido_por: pendente
skill: ac-fiscal
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T16:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/pedido-certidao.csv"
    sha256: "608f6be3c65e9d36290c78245cb02ea0c72af4becc2a584157faa725d81c4802"
    documento: "pedido da certidão (CNPJ, motivo, data em que precisa valer)"
  - arquivo: "entradas/cliente.json"
    sha256: "573a60ac1f59da3647c125cd442a210021e9e959017ea2466fa5e633e0135cf6"
    documento: "CNPJ do cliente com 14 dígitos: 11222333000100 (cadastro do cliente)"
  - arquivo: "entradas/resultado-certidao.md"
    sha256: "0021d11e312e8141de9e3af6831e9a7899510e4387b221b444ffa2b2b2c917cd"
    documento: "PDF da certidão ou tela do resultado, salvos pela contadora"
produzidos: [checklist-preparado.json, certidoes.json, mensagem-cliente.md]
fontes:
  - id: "comum:RFB-30"
    verificado_em: "2026-11-30"
  - id: "softwares:ECAC-04"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-28"
    verificado_em: "2026-11-30"
  - id: "softwares:ECAC-06"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas: []
bloqueios: []
---
# FIS-68 Certidão de débitos federais · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day)

> Exemplo fictício. Nenhum dado real (CNPJ e CPF com dígito verificador inválido de
> propósito). Gerado com os scripts da skill.

## Entradas

| Documento da ficha | Arquivo | sha256 (início) |
|---|---|---|
| pedido da certidão (CNPJ, motivo, data em que precisa valer) | `entradas/pedido-certidao.csv` | `608f6be3c65e` |
| CNPJ do cliente com 14 dígitos: 11222333000100 (cadastro do cliente) | `entradas/cliente.json` | `573a60ac1f59` |
| PDF da certidão ou tela do resultado, salvos pela contadora | `entradas/resultado-certidao.md` | `0021d11e312e` |

## O que foi produzido

- `checklist-preparado.json` (`preparar_checklist.py montar` com `checklists/FIS-68.md`): 7 passos.
- `certidoes.json` (`controle_certidoes.py registrar`): negativa, código de controle e validade.
- `mensagem-cliente.md`: rascunho.

## Conferências

| Item | Documento | Script | Situação |
|---|---|---|---|
| Tipo | negativa | negativa | OK |
| Código de controle | ABCD.1234.EF56.7890 | registrado | OK |
| Validade | 29/05/2027 | cobre a data de uso | OK |
| Data de uso (financiamento) | 15/12/2026 | antes da validade | OK |

## Fontes

- `comum:RFB-30`: serviço gov.br da certidão de regularidade fiscal perante a Fazenda Nacional (CND, CPEND e CPD conjunta RFB e PGFN)
- `softwares:ECAC-04`: lista de serviços do e-CAC: consulta das pendências quando a certidão não sai
- `comum:RFB-28`: IN RFB 2.320/2026, art. 13: vedada automação nos serviços digitais da RFB
- `softwares:ECAC-06`: Termo de Uso da RFB, item 7.2.2: bots e scrapers vedados

## Pendências e lacunas

- Nenhuma além da conferência da Day.

## Para a contadora decidir

1. Conferir o registro e a mensagem e mandar a certidão ao cliente.

## Estado final

COM RESSALVA: POP ainda não conferido pela Day.
