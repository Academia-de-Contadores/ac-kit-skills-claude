---
pop: DP-11
pop_conferido_por: pendente
skill: ac-dp
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:23:44-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/ponto-2026-11.csv"
    sha256: e25721248950b2f01dfa4b567a7994eaeb24f6da022aa5f7fa2d6be03c044fb8
    documento: "planilha de ponto do cliente (lançamentos fixos e competência)"
  - arquivo: "entradas/relatorio-folha-2026-11.csv"
    sha256: "2c5e51a6d628f07860268019faff6815d0441ebe10c7dcd641724256e8d8351c"
    documento: "relatório da folha calculada no Domínio, no layout de modelos/relatorio-folha.modelo.csv"
  - arquivo: "entradas/cct-ficticia-LEIA.txt"
    sha256: "93d2d7bffa87c565c7075164ac7e20e44f2372292100694edfe9cbe08b40fc35"
    documento: "CCT ou ACT vigente do sindicato do cliente, com o extrato do Mediador"
produzidos: [conferencia-folha.csv, resumo-conferencia.json]
fontes:
  - id: "dp:dp-033"
    vigencia: "2026-01-01 a 2026-12-31"
    verificado_em: "2026-11-30"
  - id: "dp:dp-050"
    vigencia: "2026-01-01 a 2026-12-31"
    verificacao: "inacessível; texto no DOU não conferido"
  - id: "dp:dp-034"
    vigencia: "2026-01-01 a 2026-12-31"
    verificado_em: "2026-11-30"
  - id: "comum:dp-013"
    vigencia: "desde 2026-01-01"
    verificado_em: "2026-11-30"
  - id: "dp:dp-007"
    vigencia: "desde 2026-01-01 (alíquota de lei, sem prazo)"
    verificado_em: "2026-11-30"
reverificar_em: "2026-12-16"
ressalvas:
  - "IRRF da Ana (001) diverge do script: relatório R$ 312,40, script R$ 0,00 (rendimentos até R$ 5.000,00, redução da Lei 15.270/2025, comum:dp-013); corrigir no Domínio antes de fechar a folha"
  - "faixas e teto do INSS vêm da página do eSocial (dp:dp-033); a portaria no DOU (dp:dp-050) não foi conferida"
  - "horas extras e falta de Fulano de Tal e bonificação de Beltrana não foram recalculadas pelo script; conferir com a planilha de ponto"
  - "piso, reajuste e adicionais da CCT não foram conferidos pelo script (CCT fictícia neste exemplo)"
  - "folha do mês anterior não veio; a comparação das variações não foi feita"
  - "LACUNA DE FONTE OFICIAL nos dados (arredondamento oficial do INSS, FGTS do aprendiz, dispensa de retenção do IRRF pequeno); nenhuma afetou esta folha"
bloqueios: []
---
# DP-11 Cálculo da folha e fechamento mensal · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (IRRF da Ana diverge do script; POP ainda não conferido pela Day; portaria do INSS no DOU não conferida)

> Exemplo fictício para avaliação do DP-11 (caso 2 de
> `evaluations/casos-conferencia-folha.md`). Empresa, CNPJ, pessoas e valores
> são inventados. Nada foi lançado no Domínio nem enviado ao cliente.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| planilha de ponto do cliente (lançamentos fixos e competência) | `entradas/ponto-2026-11.csv` | Fulano de Tal: 8 horas extras e 1 falta. Beltrana: bonificação de R$ 300,00 |
| relatório da folha calculada no Domínio, no layout de modelos/relatorio-folha.modelo.csv | `entradas/relatorio-folha-2026-11.csv` | 5 funcionários. O guia do Domínio na base (`softwares:DOM-03`) não traz leiaute público de exportação: num caso real, a contadora confere as bases antes de seguir |
| CCT ou ACT vigente do sindicato do cliente, com o extrato do Mediador | `entradas/cct-ficticia-LEIA.txt` | Arquivo de exemplo, não é CCT. Num caso real, o PDF registrado no Mediador (`dp:dp-036`) |
| folha do mês anterior, para comparar as variações | não veio | Entrada não obrigatória. A comparação com 10/2026 não foi feita |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `conferencia-folha.csv`: 15 linhas (INSS, IRRF e FGTS de cada funcionário)
  com relatório, script, diferença, situação e motivo provável.
- `resumo-conferencia.json`: totais, divergências, fontes, ressalvas e lacunas
  dos dados, sha256 do relatório e das tabelas usadas, e a memória de cálculo
  de cada funcionário.

Ambos gerados por
`python3 scripts/calculo_folha.py conferir --folha entradas/relatorio-folha-2026-11.csv --competencia 2026-11 --saida <esta pasta>`.

Lançamentos por rubrica para digitar no Domínio (da planilha de ponto; o
código de cada rubrica é o do cadastro do escritório no Domínio):

| Código | Funcionário | Lançamento | Quantidade ou valor |
|---|---|---|---|
| 003 | Fulano de Tal | horas extras a 50% | 8 horas |
| 003 | Fulano de Tal | falta | 1 dia |
| 004 | Beltrana | bonificação | R$ 300,00 |

Mensagem para o cliente, em rascunho (não enviada; só sai depois da correção
do IRRF da Ana e do ok da contadora):

> Olá! Segue a folha de novembro/2026 da Tech Fictícia Ltda para sua
> averiguação. Confira, por favor, as horas extras e a falta do Fulano de Tal
> e a bonificação da Beltrana. Se algo não bater com o que vocês combinaram,
> nos avise para ajustarmos antes do fechamento.

## Conferências

Resumo do script: 5 funcionários, 15 itens, 14 OK, 1 DIVERGE, 0 não
conferidos. Tolerância de R$ 0,01. Valores copiados de `conferencia-folha.csv`.

| Funcionário | Item | Relatório | Script | Situação |
|---|---|---|---|---|
| Ana | INSS | 473,51 | 473,51 | OK |
| Ana | IRRF | 312,40 | 0,00 | DIVERGE |
| Ana | FGTS | 384,00 | 384,00 | OK |
| Bruno | INSS | 272,60 | 272,60 | OK |
| Bruno | IRRF | 0,00 | 0,00 | OK |
| Bruno | FGTS | 256,00 | 256,00 | OK |
| Fulano de Tal | INSS | 235,78 | 235,78 | OK |
| Fulano de Tal | IRRF | 0,00 | 0,00 | OK |
| Fulano de Tal | FGTS | 231,20 | 231,20 | OK |
| Beltrana | INSS | 227,69 | 227,69 | OK |
| Beltrana | IRRF | 0,00 | 0,00 | OK |
| Beltrana | FGTS | 224,00 | 224,00 | OK |
| Carla | INSS | 988,09 | 988,09 | OK |
| Carla | IRRF | 1.327,77 | 1.327,77 | OK |
| Carla | FGTS | 760,00 | 760,00 | OK |

Motivo da divergência, como o script escreveu: "rendimentos de R$ 4.800,00,
até R$ 5.000,00: o IR fica zerado pela redução da Lei 15.270/2025
(comum:dp-013)".

O que o script não conferiu: salário, horas extras, DSR, faltas, adicionais e
piso da CCT. As horas extras e a falta do Fulano e a bonificação da Beltrana
entraram nas bases do relatório, mas não foram recalculadas.

## Fontes

| Id | O que sustenta | Situação |
|---|---|---|
| `dp:dp-033` | faixas e teto do INSS 2026 (página oficial do eSocial) | verificada em 2026-11-30 |
| `dp:dp-050` | Portaria Interministerial MPS/MF 13/2026, ato das faixas do INSS | texto no DOU não conferido |
| `dp:dp-034` | tabela mensal do IRRF 2026, dedução por dependente e desconto simplificado | verificada em 2026-11-30 |
| `comum:dp-013` | Lei 15.270/2025: redução do IR até zerar em R$ 5.000,00 | verificada em 2026-11-30 |
| `dp:dp-007` | Lei 8.036/1990, art. 15: depósito mensal do FGTS | verificada em 2026-11-30 |

Os valores estão em `dados/inss-2026.json`, `dados/irrf-2026.json` e
`dados/fgts.json`, com o sha256 de cada arquivo em `resumo-conferencia.json`.

## Pendências e lacunas

- IRRF da Ana: o Domínio trouxe R$ 312,40 e o script dá R$ 0,00.
- Portaria do INSS no DOU (`dp:dp-050`) não conferida. As faixas vêm da página
  do eSocial (`dp:dp-033`), iguais às da base.
- Horas extras, falta e bonificação não recalculadas pelo script.
- Piso, reajuste e adicionais da CCT não conferidos (CCT fictícia neste
  exemplo).
- Folha de 10/2026 não veio: sem comparação das variações.
- `LACUNA DE FONTE OFICIAL` nos dados: arredondamento oficial do INSS,
  alíquota do FGTS do aprendiz e dispensa de retenção do IRRF pequeno. Nenhuma
  afetou esta folha: não há aprendiz, não há IRRF pequeno, e no teto (Carla) o
  relatório bateu com o método padrão (soma das faixas, R$ 988,09).

## Para a contadora decidir

1. IRRF da Ana: corrigir no Domínio, recalcular e rodar a conferência de novo,
   ou registrar por que o valor do Domínio está certo. A folha não fecha antes
   disso.
2. Conferir no DOU a Portaria Interministerial MPS/MF 13/2026 (`dp:dp-050`):
   as quatro faixas e o teto do INSS.
3. Conferir as horas extras e a falta do Fulano de Tal e a bonificação da
   Beltrana com a planilha de ponto.
4. Conferir piso, reajuste e adicionais com a CCT registrada no Mediador
   (`dp:dp-036`).
5. Pedir a folha de 10/2026 para comparar as variações, ou seguir sem a
   comparação.
6. Lacunas dos dados (`LACUNA DE FONTE OFICIAL`): não afetaram esta folha.
   Fechar quando houver fonte: art. 15, § 7º, da Lei 8.036 (aprendiz), o que o
   Domínio mostra de INSS no teto e a regra de dispensa do IRRF pequeno.
7. O POP DP-11 ainda está com `conferido_por: pendente`, e a etapa de
   conferência por script é proposta: conferir a ficha e a seção nova do POP.
8. Envio ao cliente (ato externo): só com o ok explícito da contadora, depois
   do item 1. A mensagem está em rascunho em "O que foi produzido".

## Estado final

COM RESSALVA. A conferência por script terminou com 14 itens OK e 1 DIVERGE
(IRRF da Ana). O POP ainda não foi conferido pela Day e a portaria do INSS no
DOU não foi conferida. Nada foi enviado ao cliente nem lançado no Domínio.
