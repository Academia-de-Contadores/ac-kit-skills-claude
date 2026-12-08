---
pop: FIS-81
pop_conferido_por: pendente
skill: ac-fiscal
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T23:45:23+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/cnaes.md"
    sha256: "9f6592d57a13b53c75956ef9aac482d932fb91e416a171cb2bbc6ed0e165736e"
    documento: "código CNAE ou descrição da atividade do cliente"
produzidos: [ficha-cnae.md]
fontes:
  - id: "fiscal:FIS-KB-001"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-002"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-015"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-023"
    verificado_em: "2026-11-30"
  - id: "contabil:ctb-149"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "Tela da Econet a conferir na primeira execução"
bloqueios: []
---
# FIS-81 Consulta de CNAE no Econet · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; ficha pronta; enquadramento da contadora)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| código CNAE ou descrição da atividade do cliente | `entradas/cnaes.md` |

## O que foi produzido

- `ficha-cnae.md`: preparado pela IA a partir do meio do POP (`portais/econet-cnae.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| CNAE impeditivo? | Anexos VI e VII | não consta | OK |

## Fontes

- `fiscal:FIS-KB-001`: LC 123/2006: regras do Simples Nacional e do MEI que este POP aplica.
- `fiscal:FIS-KB-002`: Resolução CGSN 140/2018: regulamento do Simples Nacional (apuração, declaração, parcelamento).
- `fiscal:FIS-KB-015`: CNAE oficial do IBGE (seções, classes e subclasses) para conferir o código e a descrição.
- `fiscal:FIS-KB-023`: Resolução CGSN 140/2018, Anexos VI e VII: CNAE impeditivos e ambíguos no Simples.
- `contabil:ctb-149`: Econet Editora: ferramenta paga que a contadora consulta logada; só referência, sem copiar o texto.

## Pendências e lacunas

- tela da Econet a conferir na primeira execução.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Conferir o enquadramento.

## Estado final

COM RESSALVA: a ficha do FIS-81 está pendente de conferência da Day; ficha pronta; enquadramento da contadora. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
