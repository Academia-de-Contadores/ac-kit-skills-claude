---
pop: DP-28
pop_conferido_por: pendente
skill: ac-dp
cliente: "Engenharia Nova Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: BLOQUEADO
entradas:
  - arquivo: "entradas/entrada-1.txt"
    sha256: "3f5f4937d0b62a0e9ffe3e68075bdeea525160fd3590ec7a156a855967263052"
    documento: "cartão CNPJ (CNAE principal, porte e data de abertura)"
  - arquivo: "entradas/entrada-2.txt"
    sha256: "63e67b110b69ce9fd60f47185906edb593a3bc7c3a3ba8e20b40ae4add1d4710"
    documento: "confirmação do regime (Lucro Presumido)"
  - arquivo: "entradas/entrada-3.txt"
    sha256: bd92a5347f1c2f95089a3c51824c33f65a91ffd80e4ebb94cb50b7abe00e845d
    documento: "se a empresa tem certificado digital"
  - arquivo: "entradas/entrada-4.txt"
    sha256: "4b924464c2cf1f68c47681975809a42b343cf1d5b7d1ed5d9a030148cb901f17"
    documento: "código de terceiros conforme a Econet"
produzidos: [ficha-digitacao.csv]
fontes:
  - id: "dp:dp-064"
    vigencia: "artigo sem data visível"
    verificado_em: "2026-11-30"
  - id: "dp:dp-132"
    vigencia: "artigo sem data visível"
    verificado_em: "2026-11-30"
  - id: "dp:dp-131"
    vigencia: "artigo sem data visível"
    verificado_em: "2026-11-30"
  - id: "dp:dp-016"
    vigencia: "S-1.3, NT 08/2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-020"
    vigencia: "S-1.3, NT 08/2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-010"
    vigencia: compilada
    verificado_em: "2026-11-30"
  - id: "dp:dp-008"
    vigencia: compilada
    verificado_em: "2026-11-30"
  - id: "contabil:ctb-149"
    vigencia: assinatura
    verificado_em: "2026-11-30"
  - id: "softwares:DOM-18"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "LACUNA DE FONTE: sem leiaute de importação de parâmetros da folha nem de serviços no Domínio (a base só documenta rubricas por API, softwares:DOM-18)"
  - "Empresa já enviada anteriormente: texto e print do POP divergem (A VALIDAR)"
bloqueios:
  - "sem leiaute de importação no Domínio (LACUNA DE FONTE): o arquivo não é gerado; a ficha de digitação está pronta e a contadora digita tela a tela"
---
# DP-28 Parâmetros da folha de empresa nova do Lucro Presumido · Engenharia Nova Fictícia Ltda · 11/2026
Estado: BLOQUEADO (sem leiaute de importação de parâmetros no Domínio; a ficha de digitação está pronta e a contadora digita)

> Exemplo fictício para avaliação do DP-28 (caso de `evaluations/casos/DP-28.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| cartão CNPJ (CNAE principal, porte e data de abertura) | `entradas/entrada-1.txt` | resumo do cartão CNPJ fictício |
| confirmação do regime (Lucro Presumido) | `entradas/entrada-2.txt` | informado pelo cliente |
| se a empresa tem certificado digital | `entradas/entrada-3.txt` | informado pelo cliente |
| código de terceiros conforme a Econet | `entradas/entrada-4.txt` | contadora |
| particularidades do empregador no eSocial | não veio | sem particularidades informadas |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `ficha-digitacao.csv`: campos da ficha com valor e origem, na ordem das telas do POP.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| classificação tributária | Pessoas jurídicas em geral | Presumido | OK |
| INSS Empresa e Pró-Lab./Aut. | 20,00 e 20,00 | Lei 8.212, art. 22, I e III (artigos não lidos pela base) | OK |
| Empresa já enviada anteriormente | Não no texto | Sim no print do POP | A CONFERIR |

## Fontes

- `dp:dp-064`: Domínio Folha, 1º cadastro de empresa e parametrização (Área Iniciantes): caminho Controle, Parâmetros (artigo sem data visível; verificado em 2026-11-30)
- `dp:dp-132`: Domínio Folha, Parametrização da Folha (PDF da Central): abas dos parâmetros (artigo sem data visível; verificado em 2026-11-30)
- `dp:dp-131`: Domínio Folha: copiar parâmetros e cadastros por perfil de empresa (artigo sem data visível; verificado em 2026-11-30)
- `dp:dp-016`: eSocial, leiautes S-1.3: S-1000 (informações do empregador: classificação tributária, registro eletrônico de empregados, PcD), que a parametrização repete (S-1.3, NT 08/2026; verificado em 2026-11-30)
- `dp:dp-020`: eSocial, Tabela 04: códigos FPAS e de terceiros (S-1.3, NT 08/2026; verificado em 2026-11-30)
- `dp:dp-010`: Decreto 3.048/1999: alíquota do RAT pelo CNAE da atividade preponderante (art. 202 e Anexo V) (compilada; verificado em 2026-11-30)
- `dp:dp-008`: Lei 8.212/1991: 20% da empresa sobre a folha (art. 22, I) e sobre o pró-labore (art. 22, III); 11% retidos do sócio (art. 21) (compilada; verificado em 2026-11-30)
- `contabil:ctb-149`: Econet (assinatura paga): consulta do código de terceiros e do anexo do Simples; entra só por id e link (assinatura; verificado em 2026-11-30)
- `softwares:DOM-18`: Domínio: lançar rubricas via API; é a única importação de folha documentada (cadastro e eventos não têm leiaute público) (vigente; verificado em 2026-11-30)

## Pendências e lacunas

LACUNA DE FONTE: sem leiaute de importação de parâmetros no Domínio; a contadora digita pela ficha.

## Para a contadora decidir

1. Confirmar o campo Empresa já enviada anteriormente e digitar os parâmetros e o serviço no Domínio.

## Estado final

BLOQUEADO: sem leiaute de importação de parâmetros no Domínio; a ficha de digitação está pronta e a contadora digita.
