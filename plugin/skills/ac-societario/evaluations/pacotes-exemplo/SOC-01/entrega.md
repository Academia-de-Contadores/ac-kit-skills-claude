---
pop: SOC-01
pop_conferido_por: pendente
skill: ac-societario
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/ata-reuniao.md"
    sha256: "d5d7ae415323b021e7d8e853f5ab856b6f78f0e3e1aa49457f790e32f1724457"
    documento: "ficha do cliente ou ata da reunião com o cliente; dados dos sócios: nome, CPF, estado civil, regime de bens e endereço; atividades que o cliente quer exercer, descritas por ele; capital social, divisão de quotas e quem administra; endereço da sede"
  - arquivo: "entradas/contrato-vigente.md"
    sha256: "fa498b8bf13ac5d0b43a45c2beceeda1d3fda49c0b68c0fd4e27d3f718bf301e"
    documento: "contrato social vigente e última alteração (alteração e baixa)"
produzidos: [termo-aprovacao.md, mensagem-aceite.md]
fontes: []
reverificar_em: null
ressalvas:
  - "modelo do termo ainda é o rascunho do escritório: o texto final precisa da aprovação do CEO com o advogado antes do primeiro uso real"
  - "POP SOC-01 ainda não conferido pela Day"
bloqueios: []
---
# SOC-01 Termo de aprovação do cliente (alteração) · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (2 ressalva(s))

> Pacote de exemplo com cliente fictício: nenhum dado aqui é de cliente real.

## Entradas

- entradas/ata-reuniao.md (ficha do cliente ou ata da reunião com o cliente; dados dos sócios: nome, CPF, estado civil, regime de bens e endereço; atividades que o cliente quer exercer, descritas por ele; capital social, divisão de quotas e quem administra; endereço da sede; sha256 d5d7ae415323)
- entradas/contrato-vigente.md (contrato social vigente e última alteração (alteração e baixa); sha256 fa498b8bf13a)

## O que foi produzido

- termo-aprovacao.md
- mensagem-aceite.md

## Conferências

| Conferência | Resultado |
|---|---|
| Quotas somam 100% e batem com o capital | sim: 10.000 quotas, R$ 10.000,00 |
| CPF dos sócios igual nos documentos | sim |
| Atividade nova com as palavras da cliente | sim |
| Itens que mudam no quadro 6 | 2 (objeto e sede) |
| Campos vazios | só o aceite, a registrar |

## Fontes

- nenhuma (processo interno, ver fontes_nao_se_aplica na ficha)

## Pendências e lacunas

- nenhuma

## Para a contadora decidir

1. modelo do termo ainda é o rascunho do escritório: o texto final precisa da aprovação do CEO com o advogado antes do primeiro uso real
2. POP SOC-01 ainda não conferido pela Day
3. Aprovar o termo e enviar a mensagem à cliente (a IA não envia)
4. Escolher os CNAEs da atividade nova antes da minuta do SOC-15 (decisão da contadora)

## Estado final

COM RESSALVA. Ato externo: o envio do termo à cliente só com o ok da contadora; a minuta só depois do aceite registrado.
