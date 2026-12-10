---
pop: SOC-12
pop_conferido_por: pendente
skill: ac-societario
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/ficha-abertura.json"
    sha256: "89371c5ee41693f2758f366bc33f515fde562f3966c886b68ba69b47e3a2bd6d"
    documento: "ficha da abertura em JSON (modelo em modelos/ficha-abertura.exemplo.json); indicação fiscal ou inscrição imobiliária do endereço; CNAEs, objeto e tipo de unidade definidos pela contadora; capital social, quotas, datas de integralização e início das atividades; escolha entre contrato padrão e contrato próprio, com a minuta se for próprio"
produzidos: [abertura.json, dossie-abertura.md, mensagem-cliente.md, minuta-contrato-social.md]
fontes:
  - id: "comum:FED-01"
    vigencia: "compilado Planalto; sem alteração no Livro II em 2025-2026 encontrada"
    verificado_em: null
  - id: "comum:FED-13"
    vigencia: "alterada pela LC 214/2025"
    verificado_em: null
  - id: "comum:RFB-17"
    vigencia: "versão 2.3, em vigor desde 01/01/2019"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-28"
    vigencia: "DOU 09/04/2026"
    verificado_em: "2026-11-30"
  - id: "societario:FED-14"
    vigencia: "consolidada até IN DREI/MEMP 01/2025"
    verificado_em: null
  - id: "societario:FED-15"
    vigencia: "compilado até a IN DREI 01/2024; vigente em 30/11/2026"
    verificado_em: "2026-11-30"
  - id: "societario:PR-01"
    vigencia: "Res. CAD 01/2026, desde 01/05/2026"
    verificado_em: "2026-11-30"
  - id: "societario:PR-02"
    vigencia: "desde 01/05/2026"
    verificado_em: null
  - id: "societario:PR-03"
    vigencia: "alterada pelas RP 1/2024 e 2/2025"
    verificado_em: "2026-11-30"
  - id: "societario:PR-07"
    vigencia: "sistema até fev/2026"
    verificado_em: "2026-11-30"
  - id: "societario:PR-14"
    vigencia: "alterado pelos Decretos 10.590/2025 e 11.063/2025"
    verificado_em: "2026-11-30"
  - id: "societario:PR-16"
    vigencia: portal
    verificado_em: null
  - id: "societario:PR-17"
    vigencia: "desde 09/02/2026"
    verificado_em: "2026-11-30"
  - id: "societario:PR-19"
    vigencia: "página sem data"
    verificado_em: "2026-11-30"
  - id: "societario:PR-21"
    vigencia: "em vigor desde 08/2020"
    verificado_em: null
  - id: "societario:PR-29"
    vigencia: "desde 18/04/2026"
    verificado_em: "2026-11-30"
  - id: "societario:RFB-11"
    vigencia: "novembro/2025"
    verificado_em: "2026-11-30"
  - id: "softwares:ECAC-06"
    vigencia: "página atualizada em 11/06/2026"
    verificado_em: "2026-11-30"
reverificar_em: "2027-02-28"
ressalvas:
  - "baixo risco com condição a confirmar: estadual: art. 14, I a III, do Decreto 3.434/2023 (ambiental, área protegida e uso de água), cumulativos para todos os CNAEs do anexo (§ 1º); declarados na consulta prévia"
  - "taxa da JUCEPAR calculada pela soma dos eventos (R$ 134,55); a tabela não diz se a cobrança é por ato ou por evento quando o arquivamento tem vários eventos (regra na Res. CAD 01/2026, societario:PR-02, não reconferida). Tratamento: conferir o valor da guia gerada no Empresa Fácil antes de pagar."
  - "POP SOC-12 ainda não conferido pela Day"
  - "fonte sem verificado_em (catálogo parcial ou inacessível): comum:FED-01, comum:FED-13, societario:FED-14, societario:PR-02, societario:PR-16, societario:PR-21"
bloqueios: []
---
# SOC-12 Abertura de LTDA no Paraná · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (4 ressalva(s))

## Entradas

- entradas/ficha-abertura.json (sha256 89371c5ee416)

## O que foi produzido

- abertura.json
- dossie-abertura.md
- mensagem-cliente.md
- minuta-contrato-social.md

## Conferências

| Conferência | Resultado |
|---|---|
| Documentos e dados do checklist SOC-10 | 18 recebido(s) ou informado(s), 0 faltando |
| Quotas somam o capital | sim: 10.000 quotas, R$ 10.000,00 |
| Taxa da JUCEPAR | R$ 134,55 (090/090 contrato R$ 134,55 + 090/315 enquadramento de microempresa R$ 0,00; societario:PR-01, vigente desde 01/05/2026) |
| Risco consolidado | estadual baixo; municipal baixo |
| Cláusulas obrigatórias da minuta (FED-15, Cap. II, Seção I, item 4) | I ok; II ok; III ok; IV ok; V ok; VI ok; VII ok; VIII não se aplica; IX ok; X ok |
| Campos da minuta a preencher | data de assinatura |

## Fontes

- comum:FED-01 (Código Civil, Livro II (arts. 966 a 1.195)), vigência: compilado Planalto; sem alteração no Livro II em 2025-2026 encontrada, verificada em PENDENTE; catálogo: aberto, mas truncado antes do Livro II; conferir os artigos citados na minuta
- comum:FED-13 (Lei Complementar 123/2006 (enquadramento ME e EPP)), vigência: alterada pela LC 214/2025, verificada em PENDENTE; catálogo: parcial (truncado no art. 17)
- comum:RFB-17 (CNAE-Subclasses 2.3 (IBGE/CONCLA)), vigência: versão 2.3, em vigor desde 01/01/2019, verificada em 2026-11-30
- comum:RFB-28 (IN RFB 2.320/2026, art. 13 (acesso intermediado vedado)), vigência: DOU 09/04/2026, verificada em 2026-11-30
- societario:FED-14 (IN DREI 81/2020 consolidada (jan/2025)), vigência: consolidada até IN DREI/MEMP 01/2025, verificada em PENDENTE; catálogo: parcial
- societario:FED-15 (Manual de Registro de Sociedade Limitada (IN DREI 81/2020, Anexo IV): modelo de contrato do Cap. III e cláusulas obrigatórias do Cap. II, Seção I, item 4), vigência: compilado até a IN DREI 01/2024; vigente em 30/11/2026, verificada em 2026-11-30
- societario:PR-01 (JUCEPAR: tabela de preços 2026), vigência: Res. CAD 01/2026, desde 01/05/2026, verificada em 2026-11-30
- societario:PR-02 (JUCEPAR: Resolução CAD 01/2026 (tabela de preços, Anexo I)), vigência: desde 01/05/2026, verificada em PENDENTE; catálogo: parcial; regra de cobrança por ato ou por evento não reconferida
- societario:PR-03 (JUCEPAR: Resolução Plenária 01/2023 (natodigital, assinatura, foro, endereço no preâmbulo)), vigência: alterada pelas RP 1/2024 e 2/2025, verificada em 2026-11-30
- societario:PR-07 (JUCEPAR: manual de protocolo no Empresa Fácil (assinatura eletrônica)), vigência: sistema até fev/2026, verificada em 2026-11-30
- societario:PR-14 (Decreto PR 3.434/2023, Anexo Único (baixo risco estadual)), vigência: alterado pelos Decretos 10.590/2025 e 11.063/2025, verificada em 2026-11-30
- societario:PR-16 (Empresa Fácil Paraná (viabilidade, FCN, taxa, assinatura e protocolo)), vigência: portal, verificada em PENDENTE; catálogo: parcial; portal com login, receita de navegação a validar com a contadora
- societario:PR-17 (Curitiba: Decreto 2.350/2025, Anexos I a VII (Facilita Mais)), vigência: desde 09/02/2026, verificada em 2026-11-30
- societario:PR-19 (Curitiba: Consulta Prévia de Viabilidade (CPV)), vigência: página sem data, verificada em 2026-11-30
- societario:PR-21 (Curitiba: Lei 15.511/2019 (zoneamento e uso do solo)), vigência: em vigor desde 08/2020, verificada em PENDENTE; catálogo: parcial
- societario:PR-29 (CBMPR: NPA 001 versão 02 (Portaria 199/2026), vistoria e licenciamento), vigência: desde 18/04/2026, verificada em 2026-11-30; risco de incêndio (condição do baixo risco em Curitiba, art. 6º, I) e licenciamento dos Bombeiros
- societario:RFB-11 (Boletim do Módulo Administração Tributária (regime antes do CNPJ)), vigência: novembro/2025, verificada em 2026-11-30
- softwares:ECAC-06 (Termo de Uso da Receita Federal, item 7.2.2 (sem robô nos portais da RFB sem autorização expressa)), vigência: página atualizada em 11/06/2026, verificada em 2026-11-30; CC BY-ND: citado por id e link, sem copiar o texto

## Pendências e lacunas

- nenhuma

## Para a contadora decidir

1. baixo risco com condição a confirmar: estadual: art. 14, I a III, do Decreto 3.434/2023 (ambiental, área protegida e uso de água), cumulativos para todos os CNAEs do anexo (§ 1º); declarados na consulta prévia
2. taxa da JUCEPAR calculada pela soma dos eventos (R$ 134,55); a tabela não diz se a cobrança é por ato ou por evento quando o arquivamento tem vários eventos (regra na Res. CAD 01/2026, societario:PR-02, não reconferida). Tratamento: conferir o valor da guia gerada no Empresa Fácil antes de pagar.
3. POP SOC-12 ainda não conferido pela Day
4. fonte sem verificado_em (catálogo parcial ou inacessível): comum:FED-01, comum:FED-13, societario:FED-14, societario:PR-02, societario:PR-16, societario:PR-21
5. Decidir com a contadora se o IBS e a CBS vão dentro do DAS ou no regime regular (regime_tributario.ibs_cbs = "simples" ou "regular"; LC 214/2025 e Res. CGSN 186/2026, alterada pela Res. CGSN 194/2026, comum:FED-57): empresa com CNPJ de 31/10 a 31/12/2026 não segue o prazo geral e decide na abertura; a opção vale por semestre e o prazo de cada semestre de 2027 em diante a contadora confere no ato do CGSN
6. Aprovar e enviar a mensagem ao cliente (a IA não envia)
7. Fazer a consulta de viabilidade e preencher a FCN no Empresa Fácil com o dossiê (societario:PR-16)
8. Gerar a taxa da Junta e conferir o valor da guia antes de pagar
9. Mandar o link de assinatura aos sócios (SOC-13) e protocolar depois da compensação da taxa
10. Depois do deferimento: escolher o regime e emitir o CNPJ no MAT pelo gov.br dela (societario:RFB-11); portal da RFB: só a contadora, sem robô (Termo de Uso da RFB, item 7.2.2, softwares:ECAC-06)
11. Autorização de acesso no Portal de Serviços da Receita (SOC-18): o cliente concede pelo gov.br dele e a contadora valida em até 30 dias, no navegador dela; nada automatizado (comum:RFB-28, art. 13; softwares:ECAC-06, item 7.2.2)

## Estado final

COM RESSALVA. Ato externo: protocolo na Junta e na REDESIM, assinatura, taxa e CNPJ são da contadora; a IA não opera o Empresa Fácil, o gov.br nem o e-CAC.
