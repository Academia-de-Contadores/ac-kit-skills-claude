---
pop: DP-33
pop_conferido_por: pendente
skill: ac-dp
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: BLOQUEADO
entradas:
  - arquivo: "entradas/meu-inss.txt"
    sha256: a3d495687cb1ff382649b66a0f473f34e70a6065beab9a52aaac1f8f0d63ad28
    documento: "PDF do cadastro no Meu INSS (dados do contribuinte)"
  - arquivo: "entradas/pro-labore.txt"
    sha256: "02050b553108324843b39b6cf2153ca366e47ef6ea96504943072dab58a715c5"
    documento: "valor do pró-labore"
produzidos: [ficha-digitacao.csv]
fontes:
  - id: "dp:dp-066"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-018"
    vigencia: "S-1.3, NT 08/2026"
    verificado_em: "2026-11-30"
  - id: "softwares:DOM-18"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "LACUNA DE FONTE: o Domínio não tem leiaute de importação de contribuinte"
  - "rubrica do pró-labore diferente entre o POP e o artigo do Domínio"
bloqueios:
  - "sem leiaute de importação no Domínio (LACUNA DE FONTE): o arquivo não é gerado; a ficha de digitação está pronta e a contadora digita tela a tela"
---
# DP-33 Cadastro de contribuinte · Tech Fictícia Ltda · 11/2026
Estado: BLOQUEADO (sem leiaute de importação no Domínio; a ficha de digitação está pronta, a rubrica a confirmar e a contadora digita)

> Exemplo fictício para avaliação do DP-33 (caso de `evaluations/casos/DP-33.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| PDF do cadastro no Meu INSS (dados do contribuinte) | `entradas/meu-inss.txt` | resumo do PDF |
| valor do pró-labore | `entradas/pro-labore.txt` | informado pelo cliente |
| dados dos dependentes com CPF e data de nascimento, quando houver | não veio | sem dependentes |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `ficha-digitacao.csv`: campos do leiaute com valor e origem.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| categoria eSocial | 723 | Tabela 01 | OK |
| rubrica | 9380 no POP | 100 no artigo dp:dp-066 | A CONFERIR |

## Fontes

- `dp:dp-066`: Domínio Folha, cadastrar contribuinte (S-2300): sócio com pró-labore na categoria SEFIP 11 e eSocial 723 (vigente; verificado em 2026-11-30)
- `dp:dp-018`: eSocial, Tabela 01: categoria 723 (contribuinte individual: empresário, sócio) (S-1.3, NT 08/2026; verificado em 2026-11-30)
- `softwares:DOM-18`: Domínio: lançar rubricas via API; é a única importação de folha documentada (cadastro e eventos não têm leiaute público) (vigente; verificado em 2026-11-30)

## Pendências e lacunas

LACUNA DE FONTE: sem leiaute de importação. Rubrica a confirmar.

## Para a contadora decidir

1. Confirmar a rubrica do pró-labore e digitar o contribuinte no Domínio.

## Estado final

BLOQUEADO: sem leiaute de importação no Domínio; a ficha de digitação está pronta, a rubrica a confirmar e a contadora digita.
