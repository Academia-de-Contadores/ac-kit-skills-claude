---
pop: DP-26
pop_conferido_por: pendente
skill: ac-dp
cliente: "Agência Nova Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: BLOQUEADO
entradas:
  - arquivo: "entradas/entrada-1.txt"
    sha256: c46953889a7d647cabd74dca0f90db3750ea1c3bd8f7d7d742d21caf36ab56ba
    documento: "cartão CNPJ (CNAE principal, porte e data de abertura)"
  - arquivo: "entradas/entrada-2.txt"
    sha256: f4fa257bd4a30bb15b4d094992902e19b4637782b405888df571786bb814692a
    documento: "PIS e CPF do sócio"
  - arquivo: "entradas/entrada-3.txt"
    sha256: "04d17e276c24ec4f54d08699b0ec164012844570b45207064f1318b91dd20214"
    documento: "confirmação do pró-labore (se haverá e de quanto)"
  - arquivo: "entradas/entrada-4.txt"
    sha256: "873bbdf2086e2bdcc33d46e567cc65997e08a5cdfb67ebb1576420d04ea0a801"
    documento: "dados pessoais do sócio (endereço, nascimento e outros dados)"
produzidos: [ficha-digitacao.csv]
fontes:
  - id: "dp:dp-064"
    vigencia: "artigo sem data visível"
    verificado_em: "2026-11-30"
  - id: "dp:dp-132"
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
  - id: "dp:dp-066"
    vigencia: "artigo sem data visível"
    verificado_em: "2026-11-30"
  - id: "dp:dp-130"
    vigencia: "artigo sem data visível"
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
  - "LACUNA DE FONTE: sem leiaute de importação de parâmetros da folha nem de serviços no Domínio (a base só documenta rubricas por API, softwares:DOM-18)"
  - "Pró-Lab./Aut. 11,00 e rubrica 9380 a confirmar"
  - "certificado Contador no DP-26 e Empresa no DP-28 a DP-31: a contadora decide"
bloqueios:
  - "sem leiaute de importação no Domínio (LACUNA DE FONTE): o arquivo não é gerado; a ficha de digitação está pronta e a contadora digita tela a tela"
---
# DP-26 Parâmetros da folha, serviço e contribuinte de cliente novo (Simples) · Agência Nova Fictícia Ltda · 11/2026
Estado: BLOQUEADO (sem leiaute de importação de parâmetros no Domínio; a ficha de digitação está pronta e a contadora digita)

> Exemplo fictício para avaliação do DP-26 (caso de `evaluations/casos/DP-26.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| cartão CNPJ (CNAE principal, porte e data de abertura) | `entradas/entrada-1.txt` | resumo do cartão CNPJ fictício |
| PIS e CPF do sócio | `entradas/entrada-2.txt` | informado pelo cliente |
| confirmação do pró-labore (se haverá e de quanto) | `entradas/entrada-3.txt` | informado pelo cliente |
| dados pessoais do sócio (endereço, nascimento e outros dados) | `entradas/entrada-4.txt` | modelo preenchido |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `ficha-digitacao.csv`: campos da ficha com valor e origem, na ordem das telas do POP.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| regime | Simples, anexo III | cartão CNPJ e Econet | OK |
| Pró-Lab./Aut. (%) | 11,00 no POP | no Simples I a III e V a parte da empresa está no DAS | A CONFERIR |
| rubrica do pró-labore | 9380 no POP | 100 no artigo dp:dp-066 | A CONFERIR |
| certificado | Contador no DP-26 | Empresa no DP-28 a DP-31 | A CONFERIR |

## Fontes

- `dp:dp-064`: Domínio Folha, 1º cadastro de empresa e parametrização (Área Iniciantes): caminho Controle, Parâmetros (artigo sem data visível; verificado em 2026-11-30)
- `dp:dp-132`: Domínio Folha, Parametrização da Folha (PDF da Central): abas dos parâmetros (artigo sem data visível; verificado em 2026-11-30)
- `dp:dp-129`: Domínio Folha: configurar empresa do Simples Nacional anexos I a III e V (artigo sem data visível; verificado em 2026-11-30)
- `dp:dp-016`: eSocial, leiautes S-1.3: S-1000 (informações do empregador: classificação tributária, registro eletrônico de empregados, PcD), que a parametrização repete (S-1.3, NT 08/2026; verificado em 2026-11-30)
- `dp:dp-020`: eSocial, Tabela 04: códigos FPAS e de terceiros (S-1.3, NT 08/2026; verificado em 2026-11-30)
- `dp:dp-010`: Decreto 3.048/1999: alíquota do RAT pelo CNAE da atividade preponderante (art. 202 e Anexo V) (compilada; verificado em 2026-11-30)
- `comum:FED-13`: LC 123/2006: CPP recolhida no DAS (art. 13, VI) e dispensa das contribuições a terceiros (art. 13, § 3º); anexo IV paga a CPP fora do DAS (art. 18, § 5º-C) (compilada; verificado em 2026-11-30)
- `dp:dp-066`: Domínio Folha, cadastrar contribuinte (S-2300): sócio com pró-labore na categoria SEFIP 11 e eSocial 723 (artigo sem data visível; verificado em 2026-11-30)
- `dp:dp-130`: Domínio Folha: cadastrar sócio contribuinte com pró-labore (artigo sem data visível; verificado em 2026-11-30)
- `dp:dp-018`: eSocial, Tabela 01: categoria 723 (contribuinte individual: empresário, sócio) (S-1.3, NT 08/2026; verificado em 2026-11-30)
- `softwares:DOM-18`: Domínio: lançar rubricas via API; é a única importação de folha documentada (cadastro e eventos não têm leiaute público) (vigente; verificado em 2026-11-30)

## Pendências e lacunas

LACUNA DE FONTE: sem leiaute de importação de parâmetros no Domínio; a contadora digita pela ficha.

## Para a contadora decidir

1. Confirmar Pró-Lab./Aut., rubrica e certificado e digitar parâmetros, serviço e contribuinte no Domínio.

## Estado final

BLOQUEADO: sem leiaute de importação de parâmetros no Domínio; a ficha de digitação está pronta e a contadora digita.
