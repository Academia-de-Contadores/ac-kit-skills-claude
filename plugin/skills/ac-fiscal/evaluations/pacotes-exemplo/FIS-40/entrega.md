---
pop: FIS-40
pop_conferido_por: pendente
skill: ac-fiscal
cliente: "Maria Fictícia Serviços de Beleza"
competencia: "2026-11"
gerado_em: "2026-11-30T16:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/pedido-autorizacao.csv"
    sha256: "136a70ff9ea971f67bf4b4dfcd543e4d194645e9ab1dd1cabcabd47268aed32e"
    documento: "ficha da autorização (outorgante, procurador, vigência, serviços, nível do gov.br do outorgante)"
  - arquivo: "entradas/cliente.json"
    sha256: e545752980715b6ba280d954f49e1f94f5a8907e2ab923f0ee9025399ce6264d
    documento: "CNPJ ou CPF do cliente outorgante: 33.444.555/0001-00 (cadastro do cliente)"
produzidos: [checklist-preparado.json, mensagem-cliente.md]
fontes:
  - id: "comum:RFB-28"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-29"
    verificado_em: "2026-11-30"
  - id: "softwares:ECAC-08"
    verificado_em: "2026-11-30"
  - id: "softwares:ECAC-06"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-061"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "comprovante da autorização fica para depois que a cliente confirmar no gov.br"
bloqueios: []
---
# FIS-40 Autorização de acesso no e-CAC · Maria Fictícia Serviços de Beleza · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; comprovante depois do ato da cliente)

> Exemplo fictício. Nenhum dado real (CNPJ e CPF com dígito verificador inválido de
> propósito). Gerado com os scripts da skill.

## Entradas

| Documento da ficha | Arquivo | sha256 (início) |
|---|---|---|
| ficha da autorização (outorgante, procurador, vigência, serviços,... | `entradas/pedido-autorizacao.csv` | `136a70ff9ea9` |
| CNPJ ou CPF do cliente outorgante: 33.444.555/0001-00 (cadastro do... | `entradas/cliente.json` | `e54575298071` |

## O que foi produzido

- `checklist-preparado.json` (`preparar_checklist.py montar` com `checklists/FIS-40.md`): 9 passos; o único ato externo é da outorgante ou da contadora.
- `mensagem-cliente.md`: instrução para a cliente cadastrar a autorização com o gov.br dela.

## Conferências

| Item | Documento | Conferência | Situação |
|---|---|---|---|
| Outorgante | Maria Fictícia Serviços de Beleza, 33.444.555/0001-00 | igual ao cadastro | OK |
| Procuradora | Contadora Fictícia, 555.666.777-00 | ficha | OK |
| Vigência | até 30/11/2031 | até 5 anos | OK |
| Nível do gov.br da outorgante | prata | basta para a Autorização de Acesso | OK |

## Fontes

- `comum:RFB-28`: IN RFB 2.320/2026: autorização de acesso de até 5 anos; art. 13 veda automação para outorgar, alterar ou revogar
- `comum:RFB-29`: guia do usuário: Autorização de Acesso (gov.br prata ou ouro) e Solicitação de Procuração Digital (sem prata ou ouro)
- `softwares:ECAC-08`: serviço gov.br Cadastrar Autorização de Acesso: quem pode, etapas e validade
- `softwares:ECAC-06`: Termo de Uso da RFB, item 7.2.2: bots e scrapers vedados
- `fiscal:FIS-KB-061`: IN RFB 2.320/2026 na base fiscal (procuração vira Autorização de Acesso)

## Pendências e lacunas

- O comprovante só existe depois que a cliente confirmar; a IA confere procurador, vigência e serviços.
- A pergunta com a opção "Não" do POP antigo está A VALIDAR com a Day.

## Para a contadora decidir

1. Dar o ok para a mensagem ir à cliente.
2. Conferir o resumo da tela antes de a cliente confirmar.

## Estado final

COM RESSALVA: POP ainda não conferido pela Day; comprovante depois do ato da cliente.
