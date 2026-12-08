---
pop: DPE-02
pop_conferido_por: pendente
skill: ac-dp
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/lead.csv"
    sha256: "3ea8099e9ede762e358968452931f9f51baf94887e314f70251d0c8818e92ae5"
    documento: "dados do lead: funcionários (contam afastados e em férias), CCTs, unidades, implantação e decisores"
  - arquivo: "entradas/simulador.txt"
    sha256: "464436f426784c02ed01943cc08b2f3a04a5d7cbd1618d419fc870ccbb9e89d3"
    documento: "relatório do simulador do kit com a estimativa do cliente (PDF)"
  - arquivo: "entradas/margem.txt"
    sha256: c33252f1c4af23d54a0c4170a0c0999b3c580efc5199fb04fc7160e6129abca7
    documento: "margem conferida no FIN-03"
produzidos: [preco.json, proposta.md, cobranca-nfse.md]
fontes:
  - id: "dp:dp-014"
    vigencia: "promulgada em 16/10/2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-036"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: "2026-12-16"
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "régua de preço interna do método, sem fonte oficial"
  - "código de serviço da NFS-e a confirmar"
bloqueios: []
---
# DPE-02 Proposta do Raio-X 6x1 · Comércio Fictício Ltda · 11/2026
Estado: COM RESSALVA (proposta pronta com o preço do script; POP pendente)

> Exemplo fictício para avaliação do DPE-02 (caso de `evaluations/casos/DPE-02.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| dados do lead: funcionários (contam afastados e em férias), CCTs, unidades, implantação e decisores | `entradas/lead.csv` | modelo preenchido |
| relatório do simulador do kit com a estimativa do cliente (PDF) | `entradas/simulador.txt` | resumo do PDF |
| margem conferida no FIN-03 | `entradas/margem.txt` | contadora |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `preco.json`: saída do script.
- `proposta.md`: proposta curta.
- `cobranca-nfse.md`: texto da cobrança.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| preço | R$ 550,00 | script preco-raio-x: revisão = R$ 500 + (6 - 5) x R$ 50 = R$ 550,00 | OK |
| pagamento | à vista no aceite | régua: à vista até R$ 750 | OK |
| margem | conferida | FIN-03 (contadora) | OK |
| código de serviço da NFS-e | não preenchido | município do escritório | A CONFERIR |

## Fontes

- `dp:dp-014`: EC 141/2026: 42 horas semanais e 2 repousos a partir de 16/12/2026 e 40 horas a partir de 16/12/2027, sem redução de salário; cláusulas coletivas incompatíveis perdem efeito em 2 meses (art. 3º) (promulgada em 16/10/2026; verificado em 2026-11-30)
- `dp:dp-036`: Mediador do MTE: CCT ou ACT registrada do cliente, com vigência e cláusulas de jornada, compensação e banco de horas (vigente; verificado em 2026-11-30)

## Pendências e lacunas

Código de serviço da NFS-e.

## Para a contadora decidir

1. Revisar e enviar a proposta; cobrança e NFS-e só depois do aceite.

## Estado final

COM RESSALVA: proposta pronta com o preço do script; POP pendente.
