---
pop: DP-31
pop_conferido_por: pendente
skill: ac-dp
cliente: "Padaria Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: BLOQUEADO
entradas:
  - arquivo: "entradas/entrada-1.txt"
    sha256: "759fe64dc0a5494723367696e87b59f63bec68d37350e5a9694a02de421864f4"
    documento: "dados do empregador no eSocial (passo 1)"
  - arquivo: "entradas/entrada-2.txt"
    sha256: "3501edcf961d42255c17fa3c04e44bd39cc43dedb12cd9c620eb2c2e73678af9"
    documento: "cartão CNPJ (CNAE principal, porte e data de abertura)"
  - arquivo: "entradas/entrada-3.txt"
    sha256: ca41c7c2e6423b1ecfc4177ba9513026f774836131635678de46ff045a480d6b
    documento: "mês de início como cliente do escritório"
  - arquivo: "entradas/entrada-4.txt"
    sha256: bd92a5347f1c2f95089a3c51824c33f65a91ffd80e4ebb94cb50b7abe00e845d
    documento: "se a empresa tem certificado digital"
  - arquivo: "entradas/entrada-5.txt"
    sha256: "7d5cf85419f386b83b1906ff08c6107e48804db95aad38c4bcdb72db60e1cc37"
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
bloqueios:
  - "sem leiaute de importação no Domínio (LACUNA DE FONTE): o arquivo não é gerado; a ficha de digitação está pronta e a contadora digita tela a tela"
---
# DP-31 Parâmetros da folha na transferência de contabilidade (Simples Nacional) · Padaria Fictícia Ltda · 11/2026
Estado: BLOQUEADO (sem leiaute de importação de parâmetros no Domínio; a ficha de digitação está pronta e a contadora digita)

> Exemplo fictício para avaliação do DP-31 (caso de `evaluations/casos/DP-31.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| dados do empregador no eSocial (passo 1) | `entradas/entrada-1.txt` | PDF da tela, resumo |
| cartão CNPJ (CNAE principal, porte e data de abertura) | `entradas/entrada-2.txt` | resumo do cartão CNPJ fictício |
| mês de início como cliente do escritório | `entradas/entrada-3.txt` | informado pelo cliente |
| se a empresa tem certificado digital | `entradas/entrada-4.txt` | informado pelo cliente |
| anexo do Simples conforme a Econet | `entradas/entrada-5.txt` | contadora |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `ficha-digitacao.csv`: campos da ficha com valor e origem, na ordem das telas do POP.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| classificação tributária | Simples anexos I a III e V | igual ao eSocial | OK |
| código de terceiros | 0000 | Simples (LC 123, art. 13, § 3º, artigo não lido pela base) | OK |
| competência de início | 11/2026 | um mês antes de 12/2026, como o POP indica | OK |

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

1. Digitar os parâmetros e o serviço no Domínio e escolher Importação de Dados no Gravar.

## Estado final

BLOQUEADO: sem leiaute de importação de parâmetros no Domínio; a ficha de digitação está pronta e a contadora digita.
