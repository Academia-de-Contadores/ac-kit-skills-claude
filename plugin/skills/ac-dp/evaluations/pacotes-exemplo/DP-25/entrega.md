---
pop: DP-25
pop_conferido_por: pendente
skill: ac-dp
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/creditos.csv"
    sha256: "47117238c8d91f7fb9b61a1f90bca2bf3dcbaf9034feb6210002d73aa1584f32"
    documento: "planilha de controle de créditos (salário-maternidade e salário-família pagos e já compensados)"
  - arquivo: "entradas/conta-pj.txt"
    sha256: "022d40ca34f7b0efc1537be9b0f7de6d27007d0011d8a7496c352ca04f3cac78"
    documento: "dados bancários da conta PJ no nome da empresa"
  - arquivo: "entradas/responsaveis.txt"
    sha256: "1bf589d1c3d968f513d378f6510678a3abe5f834232f51873d954260b11fc819"
    documento: "dados do sócio responsável perante a RFB e do responsável pelo preenchimento"
  - arquivo: "entradas/afastamento.txt"
    sha256: "81349e3a2292693a4cb9eee52247b1d7cd7b075d1ba1b8061239d38a39233da4"
    documento: "dados da segurada e do afastamento, no salário-maternidade"
produzidos: [saldo-reembolso.json, quadro-pedido.md]
fontes:
  - id: "dp:dp-151"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-029"
    vigencia: "IN RFB 2.237/2024"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-28"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "tipo de documento e de crédito [A VALIDAR] no POP"
  - "material de 2021: conferir se o pedido vai pelo PER/DCOMP Web"
bloqueios: []
---
# DP-25 Pedido de reembolso pelo PER/DCOMP · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (saldo conferido por script; transmissão no gate e POP pendente)

> Exemplo fictício para avaliação do DP-25 (caso de `evaluations/casos/DP-25.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| planilha de controle de créditos (salário-maternidade e salário-família pagos e já compensados) | `entradas/creditos.csv` | planilha do escritório (fictícia) |
| dados bancários da conta PJ no nome da empresa | `entradas/conta-pj.txt` | informado pelo cliente |
| dados do sócio responsável perante a RFB e do responsável pelo preenchimento | `entradas/responsaveis.txt` | cadastro |
| dados da segurada e do afastamento, no salário-maternidade | `entradas/afastamento.txt` | Domínio |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `saldo-reembolso.json`: saída do script.
- `quadro-pedido.md`: dados do pedido para a contadora digitar.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| saldo 08/2026 | R$ 1.400,00 | script saldo-reembolso | OK |
| saldo 09/2026 | R$ 0,00 | script saldo-reembolso | FORA DO PEDIDO |
| conta bancária | titular é a empresa | regra do POP | OK |

## Fontes

- `dp:dp-151`: PER/DCOMP: restituição de contribuições previdenciárias; depende de retificar eSocial e DCTFWeb; pedido da PJ pela matriz (vigente; verificado em 2026-11-30)
- `dp:dp-029`: página oficial da DCTFWeb (IN RFB 2.237/2024): manuais da declaração em que o crédito é compensado (IN RFB 2.237/2024; verificado em 2026-11-30)
- `comum:RFB-28`: IN RFB 2.320/2026, art. 13: nenhuma automação nos serviços digitais da RFB; a contadora faz o ato (vigente; verificado em 2026-11-30)

## Pendências e lacunas

Pedido não transmitido: ato da contadora no PER/DCOMP.

## Para a contadora decidir

1. Decidir o tipo de documento e de crédito.
2. Digitar o pedido e transmitir (gate).

## Estado final

COM RESSALVA: saldo conferido por script; transmissão no gate e POP pendente.
