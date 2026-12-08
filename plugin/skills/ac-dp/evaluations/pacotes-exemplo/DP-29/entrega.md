---
pop: DP-29
pop_conferido_por: pendente
skill: ac-dp
cliente: "Maria Fictícia Serviços de Beleza"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: BLOQUEADO
entradas:
  - arquivo: "entradas/entrada-1.txt"
    sha256: ce2398f7b2b16dfb0051b12e9e5665ab2e59ea6aefa6875a4f215d6f7187ece6
    documento: "cartão CNPJ (CNAE principal, porte e data de abertura)"
  - arquivo: "entradas/entrada-2.txt"
    sha256: "6612c9b1fd37a71d6ed001e2677abbf551121da712bb1e4de1db39eb782add21"
    documento: "confirmação do regime (Simples Nacional; abertura ou transformação de MEI)"
  - arquivo: "entradas/entrada-3.txt"
    sha256: "83e0840d5754932389fb1f0aa668a02ed31e66765fea30e23912b7bc9b08c162"
    documento: "se a empresa tem certificado digital"
  - arquivo: "entradas/entrada-4.txt"
    sha256: "3e9ef3726ef73b3774217c4dfa4fde41f607029d81f5a36c70ea85dc15a38052"
    documento: "anexo do Simples conforme a Econet"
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
  - id: "dp:dp-129"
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
  - id: "comum:FED-13"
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
# DP-29 Parâmetros da folha de empresa nova do Simples Nacional · Maria Fictícia Serviços de Beleza · 11/2026
Estado: BLOQUEADO (sem leiaute de importação de parâmetros no Domínio; a ficha de digitação está pronta e a contadora digita)

> Exemplo fictício para avaliação do DP-29 (caso de `evaluations/casos/DP-29.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| cartão CNPJ (CNAE principal, porte e data de abertura) | `entradas/entrada-1.txt` | resumo do cartão CNPJ fictício |
| confirmação do regime (Simples Nacional; abertura ou transformação de MEI) | `entradas/entrada-2.txt` | informado pelo cliente |
| se a empresa tem certificado digital | `entradas/entrada-3.txt` | informado pelo cliente |
| anexo do Simples conforme a Econet | `entradas/entrada-4.txt` | contadora (Econet) |
| particularidades do empregador no eSocial | não veio | sem particularidades informadas |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `ficha-digitacao.csv`: campos da ficha com valor e origem, na ordem das telas do POP.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| classificação tributária | anexos I a III e V | anexo III pela Econet | OK |
| certificado | Contador | a empresa não tem certificado | OK |
| Empresa já enviada anteriormente | Não no texto | Sim no print do POP | A CONFERIR |

## Fontes

- `dp:dp-064`: Domínio Folha, 1º cadastro de empresa e parametrização (Área Iniciantes): caminho Controle, Parâmetros (artigo sem data visível; verificado em 2026-11-30)
- `dp:dp-132`: Domínio Folha, Parametrização da Folha (PDF da Central): abas dos parâmetros (artigo sem data visível; verificado em 2026-11-30)
- `dp:dp-131`: Domínio Folha: copiar parâmetros e cadastros por perfil de empresa (artigo sem data visível; verificado em 2026-11-30)
- `dp:dp-129`: Domínio Folha: configurar empresa do Simples Nacional anexos I a III e V (artigo sem data visível; verificado em 2026-11-30)
- `dp:dp-016`: eSocial, leiautes S-1.3: S-1000 (informações do empregador: classificação tributária, registro eletrônico de empregados, PcD), que a parametrização repete (S-1.3, NT 08/2026; verificado em 2026-11-30)
- `dp:dp-020`: eSocial, Tabela 04: códigos FPAS e de terceiros (S-1.3, NT 08/2026; verificado em 2026-11-30)
- `dp:dp-010`: Decreto 3.048/1999: alíquota do RAT pelo CNAE da atividade preponderante (art. 202 e Anexo V) (compilada; verificado em 2026-11-30)
- `comum:FED-13`: LC 123/2006: CPP recolhida no DAS (art. 13, VI) e dispensa das contribuições a terceiros (art. 13, § 3º); anexo IV paga a CPP fora do DAS (art. 18, § 5º-C) (compilada; verificado em 2026-11-30)
- `contabil:ctb-149`: Econet (assinatura paga): consulta do código de terceiros e do anexo do Simples; entra só por id e link (assinatura; verificado em 2026-11-30)
- `softwares:DOM-18`: Domínio: lançar rubricas via API; é a única importação de folha documentada (cadastro e eventos não têm leiaute público) (vigente; verificado em 2026-11-30)

## Pendências e lacunas

LACUNA DE FONTE: sem leiaute de importação de parâmetros no Domínio; a contadora digita pela ficha.

## Para a contadora decidir

1. Confirmar o campo Empresa já enviada anteriormente e digitar os parâmetros e o serviço no Domínio.

## Estado final

BLOQUEADO: sem leiaute de importação de parâmetros no Domínio; a ficha de digitação está pronta e a contadora digita.
