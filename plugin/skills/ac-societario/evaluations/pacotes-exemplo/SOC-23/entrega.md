---
pop: SOC-23
pop_conferido_por: pendente
skill: ac-societario
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/decisoes-contadora.md"
    sha256: "3cb01f8a96da82564dd38edd18ff13115af43b1d7ba1c11bc38f7c2c5f1e929e"
    documento: "regime tributário definido pela contadora antes da abertura (regra de 01/12/2025: o regime vem antes do CNPJ); contrato social registrado e cartão CNPJ; pró-labore previsto, funcionários e quem emite as notas"
produzidos: [painel-entrada.md, ficha-cadastro.md, mensagens.md]
fontes:
  - id: "societario:RFB-11"
    vigencia: "Novembro/2025; sem número de versão"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-22"
    vigencia: "26/09/2025, DOU 13/10/2025"
    verificado_em: "2026-11-30"
reverificar_em: "2027-05-31"
ressalvas:
  - "POP SOC-23 ainda não conferido pela Day"
bloqueios: []
---
# SOC-23 Entrada de cliente por abertura de empresa · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (1 ressalva(s))

> Pacote de exemplo com cliente fictício: nenhum dado aqui é de cliente real.

## Entradas

- entradas/decisoes-contadora.md (regime tributário definido pela contadora antes da abertura (regra de 01/12/2025: o regime vem antes do CNPJ); contrato social registrado e cartão CNPJ; pró-labore previsto, funcionários e quem emite as notas; sha256 3cb01f8a96da)

## O que foi produzido

- painel-entrada.md
- ficha-cadastro.md
- mensagens.md

## Conferências

| Conferência | Resultado |
|---|---|
| Regime definido antes do CNPJ | sim, Simples Nacional |
| CNPJ emitido e contrato registrado | sim |
| Cada tarefa com quem faz e prazo | sim |
| Senha em mensagem, ficha ou planilha | nenhuma |

## Fontes

- societario:RFB-11 (Boletim Informativo do Módulo Administração Tributária (MAT): CNPJ + enquadramento Simples no mesmo fluxo), vigência: Novembro/2025; sem número de versão, verificada em 2026-11-30
- comum:RFB-22 (Resolução CGSN nº 183/2025 (MEI/Simples: opção junto ao CNPJ, vedações, DASN-Simei)), vigência: 26/09/2025, DOU 13/10/2025, verificada em 2026-11-30

## Pendências e lacunas

- comprovante de integralização do capital

## Para a contadora decidir

1. POP SOC-23 ainda não conferido pela Day
2. Aprovar o painel, as fichas e as mensagens (a IA não envia nem cadastra)

## Estado final

COM RESSALVA. Ato externo: cadastros, envios e cobrança só com o ok da contadora.
