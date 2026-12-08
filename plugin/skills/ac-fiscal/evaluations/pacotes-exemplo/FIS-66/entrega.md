---
pop: FIS-66
pop_conferido_por: pendente
skill: ac-dominio-operador
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T16:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/recibos-2026-11.csv"
    sha256: "7131e934c12e37527999f5d50ef5f2b3870523503556431ccc989ac8571afeb9"
    documento: "recibos da competência (PDF, planilha ou fotos legíveis) com data, valor e nome do cliente"
  - arquivo: "entradas/confirmacao-acumulador.md"
    sha256: e2a9decad4ed7ba7a5123837e9efa8b0154a87904a1ad7f3668141aeb668a6cf
    documento: "confirmação do acumulador a usar (o POP usa 300, prestação de serviços à vista, Anexo III) e soma total dos recibos conferida"
produzidos: [lancamento.json]
fontes:
  - id: "softwares:DOM-68"
    verificado_em: "2026-11-30"
  - id: "contabil:ctb-020"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "aviso do script: recibo 17 de 2026-11-27: cliente sem nome ou sem CPF/CNPJ (a contadora decide se aceita)"
  - "LACUNA DE FONTE OFICIAL: não há na base leiaute de importação de nota de serviço na Escrita Fiscal; o lançamento é feito na tela (Movimentos > Serviços > Novo)"
bloqueios: []
---
# FIS-66 Lançamento dos recibos no Domínio · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; lançamento na tela, sem leiaute na base)

> Exemplo fictício. Nenhum dado real (CNPJ e CPF com dígito verificador inválido de
> propósito). Gerado com os scripts da skill.

## Entradas

| Documento da ficha | Arquivo | sha256 (início) |
|---|---|---|
| recibos da competência (PDF, planilha ou fotos legíveis) com data,... | `entradas/recibos-2026-11.csv` | `7131e934c12e` |
| confirmação do acumulador a usar (o POP usa 300, prestação de... | `entradas/confirmacao-acumulador.md` | `e2a9decad4ed` |

## O que foi produzido

- `lancamento.json` (`recibos_dominio.py`): soma dos recibos e campos da tela Movimentos > Serviços > Novo.

## Conferências

| Item | Documento | Script | Situação |
|---|---|---|---|
| Recibos da competência | 15, 16 e 17 | 3 recibos de serviço | OK |
| Soma | R$ 1.250,00 informado | R$ 1250.00 | OK |
| Emissão | último dia do mês | 2026-11-30 | OK |
| Acumulador | 300 (contadora) | 300 | OK |
| Espécie e cliente | NFS-e, CLIENTES DIVERSOS | igual | OK |
| Avisos | recibo 17 de 2026-11-27: cliente sem nome ou sem CPF/CNPJ (a contadora decide se aceita) | | a contadora decide |

## Fontes

- `softwares:DOM-68`: Central de Soluções 7644: cadastro de acumuladores e configuração de importação na Escrita Fiscal (título visto no índice; página não aberta no levantamento: o acumulador 300 vem do POP da Day e a contadora confirma)
- `contabil:ctb-020`: Central de Soluções 672: leiaute TXT com separador do Domínio (lançamentos contábeis) (LACUNA DE FONTE OFICIAL: não há na base leiaute de importação de nota de serviço na Escrita Fiscal; o lançamento é feito na tela (Movimentos > Serviços > Novo))

## Pendências e lacunas

- Recibo 17 sem CPF ou CNPJ do cliente: a contadora decide se aceita.
- Lançamento feito na tela do Domínio: não há leiaute de importação de nota de serviço na base.

## Para a contadora decidir

1. Aceitar ou não o recibo 17 sem documento.
2. Lançar a nota em Movimentos > Serviços > Novo com os campos do quadro.

## Estado final

COM RESSALVA: POP ainda não conferido pela Day; lançamento na tela, sem leiaute na base.
