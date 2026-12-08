---
pop: DP-27
pop_conferido_por: pendente
skill: ac-dp
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/obra.csv"
    sha256: "88395bd4cdfd450e7eaa9757c5203643abfe91e036e5322a209f63cd53eecb38"
    documento: "dados da obra: nome, início, CNAE, unidade e medida, contrato quando houver"
  - arquivo: "entradas/endereco.txt"
    sha256: "8f1d1ec7e16fca7b31a5f160ce80f31dff87f673d2b748ccbf85a64db0030f92"
    documento: "endereço da obra com CEP, número e código de localização (plus code)"
  - arquivo: "entradas/responsavel.txt"
    sha256: "6c28ede753012c4923310aa4a24c8d2ade012838dca76b33fd652b778299b668"
    documento: "responsável, vínculo de responsabilidade, corresponsáveis e contratantes"
  - arquivo: "entradas/caracteristicas.txt"
    sha256: "13274b09729a13af5e9bd05cc066fe2c849ad512f976383111f778cb204e6547"
    documento: "categoria, destinação, tipo e metragem da obra"
produzidos: [ficha-cno.md]
fontes:
  - id: "dp:dp-150"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "comum:RFB-28"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "CNO no e-CAC: inscrição feita pela contadora, sem automação"
bloqueios: []
---
# DP-27 Inscrição de obra no CNO · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (ficha pronta; inscrição no gate e POP pendente)

> Exemplo fictício para avaliação do DP-27 (caso de `evaluations/casos/DP-27.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| dados da obra: nome, início, CNAE, unidade e medida, contrato quando houver | `entradas/obra.csv` | informado pelo cliente |
| endereço da obra com CEP, número e código de localização (plus code) | `entradas/endereco.txt` | informado pelo cliente |
| responsável, vínculo de responsabilidade, corresponsáveis e contratantes | `entradas/responsavel.txt` | informado pelo cliente |
| categoria, destinação, tipo e metragem da obra | `entradas/caracteristicas.txt` | projeto |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `ficha-cno.md`: dados aba por aba.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| CEI ou CNO existente | não | lista do sistema (contadora) | A CONFERIR |
| início | 16/11/2026 | não é futuro; inscrição em até 30 dias (dp:dp-150) | OK |
| endereço | com CEP e número | só 1 alteração pelo e-CAC | OK |

## Fontes

- `dp:dp-150`: CNO, página da Receita: inscrição da obra no Cadastro Nacional de Obras em até 30 dias do início; matrícula CEI migra para o CNO (vigente; verificado em 2026-11-30)
- `comum:RFB-28`: IN RFB 2.320/2026, art. 13: nenhuma automação nos serviços digitais da RFB; a contadora faz o ato (vigente; verificado em 2026-11-30)

## Pendências e lacunas

Inscrição não feita: ato da contadora no e-CAC.

## Para a contadora decidir

1. Entrar no e-CAC e inscrever a obra pela ficha (gate em Finalizar).

## Estado final

COM RESSALVA: ficha pronta; inscrição no gate e POP pendente.
