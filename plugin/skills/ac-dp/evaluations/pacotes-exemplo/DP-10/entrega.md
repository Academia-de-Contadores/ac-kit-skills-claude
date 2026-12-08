---
pop: DP-10
pop_conferido_por: pendente
skill: ac-dp
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/competencia.txt"
    sha256: "9b66f1ce182425deb8bb656ff8977796df5613e09f59faa000bb22b8a5439ff8"
    documento: "competência do adiantamento e data de pagamento"
  - arquivo: "entradas/funcionarios-2026-11.csv"
    sha256: d0d96d4e5446e1666ff2de3c347d4b3d90ed3dd57493c71a4b9d74d23ef60b32
    documento: "lista de funcionários com salário contratual (por código)"
  - arquivo: "entradas/parametro-adiantamento.txt"
    sha256: "9348ab1dc512d37bd76331d2240fa52ecb43ade7b9e0583d40fbc35353ee6c79"
    documento: "percentual de adiantamento do cliente nos parâmetros do Domínio (DP-26)"
  - arquivo: "entradas/recibo-adiantamento-2026-11.csv"
    sha256: e769c0344cc65212989c5294199998069b901809448469a7b79faeec3693ba2c
    documento: "relatório do adiantamento calculado no Domínio (recibo em PDF ou CSV)"
produzidos: [conferencia-adiantamento.csv, calculo-adiantamento.json]
fontes:
  - id: "dp:dp-036"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "softwares:DOM-03"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-064"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "o percentual de 40% é parâmetro do cliente (DP-26), não número de lei; CCT do cliente não veio para conferir se ela fixa outro percentual"
bloqueios: []
---
# DP-10 Adiantamento salarial · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (valores do recibo batem com o script; POP ainda não conferido pela Day)

> Exemplo fictício para avaliação do DP-10 (caso de `evaluations/casos/DP-10.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| competência do adiantamento e data de pagamento | `entradas/competencia.txt` | pagamento combinado com o cliente |
| lista de funcionários com salário contratual (por código) | `entradas/funcionarios-2026-11.csv` | 2 funcionários, nenhum admitido no mês |
| percentual de adiantamento do cliente nos parâmetros do Domínio (DP-26) | `entradas/parametro-adiantamento.txt` | padrão do escritório |
| relatório do adiantamento calculado no Domínio (recibo em PDF ou CSV) | `entradas/recibo-adiantamento-2026-11.csv` | valores copiados do recibo em PDF do Domínio |
| CCT quando ela fixar adiantamento | não veio | não obrigatória; sem ela a IA não confere percentual de convenção |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `conferencia-adiantamento.csv`: uma linha por funcionário com o valor do Domínio, o do script e a situação.
- `calculo-adiantamento.json`: saída de `scripts/calculo_eventos.py adiantamento` de cada funcionário, com a memória da conta.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| Funcionária Fictícia Um | R$ 1.280,00 | R$ 3.200,00 x 40% = R$ 1.280,00 | OK |
| Funcionário Fictício Dois | R$ 1.640,00 | R$ 4.100,00 x 40% = R$ 1.640,00 | OK |

## Fontes

- `dp:dp-036`: Mediador do MTE: CCT ou ACT do cliente, quando a convenção fixar percentual ou data do adiantamento (vigente; verificado em 2026-11-30)
- `softwares:DOM-03`: Central de Soluções Domínio, índice da Folha: cálculo da folha de adiantamento e recibos (vigente; verificado em 2026-11-30)
- `dp:dp-064`: Domínio Folha: parametrização da empresa, onde fica o percentual e a proporcionalidade do adiantamento (vigente; verificado em 2026-11-30)

## Pendências e lacunas

CCT do cliente não veio (entrada não obrigatória). Férias e afastamentos do mês: nenhum informado.

## Para a contadora decidir

1. Liberar o recibo de adiantamento para o cliente.
2. Confirmar se a CCT do cliente não fixa outro percentual ou outra data.

## Estado final

COM RESSALVA: valores do recibo batem com o script; POP ainda não conferido pela Day.
