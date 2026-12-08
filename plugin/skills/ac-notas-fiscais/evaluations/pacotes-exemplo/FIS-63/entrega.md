---
pop: FIS-63
pop_conferido_por: pendente
skill: ac-notas-fiscais
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-12-01T09:30:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/ficha-cliente.json"
    sha256: "875c30b284305f5265af452202ab431c1d82ec89319dccce34907202551eff8c"
    documento: "ficha do cliente: CNPJ, município da sede, regime, código de tributação nacional e NBS por serviço, alíquota do Simples do mês e retenções por tomador"
  - arquivo: "entradas/pedido-2026-11.json"
    sha256: fb6c4f6b1c9d792d6ab0114df82bca1cd961dcc869f8527ceebc7eaf7106468a
    documento: "pedido do mês: notas a emitir (modelo FIS-55, planilha ou e-mail) com tomador, serviço, valor, local da prestação e descontos"
  - arquivo: "entradas/lote-2026-10.json"
    sha256: dfa783300af1a8a45d5e3bdb5ee75cf584d7d4c592d966c7d4cecb7d35121f93
    documento: "lote do mês anterior do mesmo cliente (histórico para comparar valor, tomador e retenção)"
  - arquivo: "entradas/nfse-anexo-viii-v1.02.00.csv"
    sha256: ebd59befaebf4385d6a7d049d261aa1d5c477b5d97daa19869b73e616fd39837
    documento: "Anexo VIII v1.02.00 da NFS-e (fiscal:FIS-KB-025), da base"
    copia: false
produzidos:
  - lote.json
  - roteiro.md
  - "telas/tela-P1.json"
  - "telas/tela-P2.json"
  - "telas/tela-P3.json"
  - conferencia-tela.json
  - "notas/NFSe-42-P1.xml"
  - "notas/NFSe-43-P3.xml"
  - conferencia-xml.json
  - relatorio.json
fontes:
  - id: "fiscal:FIS-KB-007"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-025"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-024"
    verificado_em: "2026-11-30"
  - id: "softwares:ECAC-06"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-150"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-28"
    verificado_em: "2026-11-30"
reverificar_em: "2026-12-07"
ressalvas:
  - "NFS-e 43 (P3) saiu com data de competência 01/12/2026; o lote aprovou 11/2026 (conferencia-xml.json: DIVERGE competencia). A contadora decide se substitui a nota ou se ela fica na apuração de 12/2026"
  - "P2 não foi emitida: o resumo da tela tinha R$ 1.300,00 e o lote aprovou R$ 1.200,00. Confirmar o valor com o cliente e montar o lote de novo"
  - "P4 e P5 estão prontas e aguardam o ok da contadora (ela pediu para a semana que vem)"
  - "DANFS-e não faz parte deste exemplo fictício; na carteira real, salvar o PDF ao lado do XML"
bloqueios: []
---
# FIS-63 Emissão de notas fiscais no Portal Nacional da NFS-e · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; NFS-e 43 com competência de 12/2026; P2 não emitida)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJs com
> dígito verificador inválido de propósito). A IA emitiu no navegador da
> contadora, com o login dela, depois do ok.

## Entradas

| Documento da ficha | Arquivo | sha256 (início) |
|---|---|---|
| ficha do cliente | `entradas/ficha-cliente.json` | `875c30b28430` |
| pedido do mês | `entradas/pedido-2026-11.json` | `fb6c4f6b1c9d` |
| lote do mês anterior | `entradas/lote-2026-10.json` | `dfa783300af1` |
| Anexo VIII v1.02.00 (`fiscal:FIS-KB-025`) | só o hash (fonte da base, não copiada) | `ebd59befaebf` |

## O que foi produzido

- `lote.json` (`montar_lote.py montar`): 5 notas, as 5 `pronta`; ok da Contadora Fictícia em 30/11/2026 14:20 para P1, P2 e P3 ("a 4 e a 5 ficam para semana que vem").
- `roteiro.md` (`montar_lote.py roteiro`): P1, P2 e P3 campo a campo, com a origem de cada valor (o quadro que a IA seguiu; serve de modo manual de reserva).
- `telas/` e `conferencia-tela.json` (`montar_lote.py conferir-tela`): resumo lido na tela antes de cada Emitir.
- `notas/NFSe-42-P1.xml` e `notas/NFSe-43-P3.xml`: XML baixados do emissor (fictícios, produção restrita). Número e chave registrados no lote com `montar_lote.py registrar --xml`.
- `conferencia-xml.json` (`ler_nfse_nacional.py conferir`) e `relatorio.json` (`montar_lote.py relatorio`).

## Conferências

| Item | Documento | Script (lote aprovado) | Situação |
|---|---|---|---|
| Tela de P1 | R$ 3.500,00, 01.07.01, tomador 0002-00 | igual | OK: emitida |
| Tela de P2 | valor R$ 1.300,00 | R$ 1.200,00 | DIVERGE: não clicou em Emitir (`parada`) |
| Tela de P3 | R$ 2.800,00; a tela não mostrou a data de competência | igual | OK, com `competencia` em `nao_conferidos` |
| NFS-e 42 (P1) | XML: R$ 3.500,00, competência 30/11/2026 | igual | OK |
| NFS-e 43 (P3) | XML: data de competência 01/12/2026 | competência 2026-11 | DIVERGE `competencia` (o XML pegou o que a tela não mostrou) |

## Fontes

- `fiscal:FIS-KB-007`: XSD oficiais v1.01 da NFS-e (produção e produção restrita): tags lidas por ler_nfse_nacional.py.
- `fiscal:FIS-KB-025`: Anexo VIII v1.02.00: NBS 1.1501.30.00 da ficha corresponde ao item 01.07.
- `fiscal:FIS-KB-024`: Curitiba aderente ao Emissor Nacional (não prova obrigatoriedade).
- `softwares:ECAC-06`: Termo de Uso da RFB, item 7.2.2 (sanção prevista: bloqueio do acesso); a automação pelo navegador é decisão da AC de 30/11/2026, ciente desse item.
- `fiscal:FIS-KB-150`: termos de uso do Emissor Nacional: sem termo próprio; a base trata o 7.2.2 da RFB como aplicável.
- `comum:RFB-28`: IN RFB 2.320/2026, art. 13: vale só para procurações; não alcança a emissão.

## Pendências e lacunas

- P4 e P5 aguardam o ok da contadora.
- `ler_nfse_nacional.py` não verifica a assinatura do XML, não lê eventos (cancelamento) e não compara a alíquota do Simples (a tag não foi confirmada nos XSD); ver `LACUNAS` no script.
- O leiaute muda com a NT 009 a partir de 07/12/2026 (`fiscal:FIS-KB-007`): refazer o roteiro de telas e reconferir as tags (`ler_nfse_nacional.py conferir-leiaute`) antes da primeira emissão depois dessa data.

## Para a contadora decidir

1. NFS-e 43 (P3): saiu com data de competência 01/12/2026. Substituir por uma nota de 11/2026 ou deixar na apuração de 12/2026?
2. P2: confirmar o valor com o cliente (R$ 1.200,00 aprovado, R$ 1.300,00 no resumo) e montar o lote de novo.
3. P4 e P5: dar o ok quando for a hora.
4. DANFS-e: na carteira real, salvar o PDF de cada nota ao lado do XML.

## Estado final

COM RESSALVA: a ficha do FIS-63 ainda está pendente de conferência da Day, a NFS-e 43 diverge do lote na competência e a P2 não foi emitida. Nada foi emitido sem o ok da contadora nem sem a conferência da tela.
