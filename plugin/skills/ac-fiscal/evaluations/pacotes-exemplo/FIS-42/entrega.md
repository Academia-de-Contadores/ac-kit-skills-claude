---
pop: FIS-42
pop_conferido_por: pendente
skill: ac-portais-governo
cliente: "Comércio Fictício de Utilidades Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T16:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/solicitacao-acesso.csv"
    sha256: a423968a238a2a73a0c7909ef698b2d11e65e79a7386dbcb0200426189645acd
    documento: "solicitação de acesso (CNPJ, nome, CPF e e-mail do solicitante, se tem e-CPF)"
  - arquivo: "entradas/cliente.json"
    sha256: "0bb87965763048efbb8032d2a789998273e79c3c64f8ae9e540551bbdfaa52d2"
    documento: "CNPJ, inscrição estadual e sócios do cliente (cadastro do cliente)"
produzidos: [roteiro.md, roteiro.json]
fontes:
  - id: "societario:PR-35"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-048"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "LACUNA DE FONTE OFICIAL: o termo de adesão ao Receita/PR, o prazo de 30 dias e o endereço de envio não estão na base; vêm do POP e da tela"
bloqueios: []
---
# FIS-42 Acesso ao Receita/PR · Comércio Fictício de Utilidades Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; termo de adesão sem fonte na base)

> Exemplo fictício. Nenhum dado real (CNPJ e CPF com dígito verificador inválido de
> propósito). Gerado com os scripts da skill.

## Entradas

| Documento da ficha | Arquivo | sha256 (início) |
|---|---|---|
| solicitação de acesso (CNPJ, nome, CPF e e-mail do solicitante, se... | `entradas/solicitacao-acesso.csv` | `a423968a238a` |
| CNPJ, inscrição estadual e sócios do cliente (cadastro do cliente) | `entradas/cliente.json` | `0bb879657630` |

## O que foi produzido

- `roteiro.md` e `roteiro.json` (`roteiro_portal.py montar` com a receita `portais/fis-42-cadastro-receita-pr.md`): estado `aguardando_ok`; o envio do formulário espera o gate.

## Conferências

| Item | Documento | Conferência | Situação |
|---|---|---|---|
| CNPJ | 22.333.444/0001-00 | cadastro do cliente | OK |
| Inscrição estadual | 000.00000-00 | cadastro do cliente | OK |
| Solicitante | Sócio Fictício C, 333.444.555-00 | sócio no cadastro | OK |
| e-CPF do solicitante | sim | assina o termo ele mesmo | OK |

## Fontes

- `societario:PR-35`: Receita Estadual do PR: cadastro de contribuintes do ICMS e cadastro eletrônico (a empresa que o acesso vincula)
- `fiscal:FIS-KB-048`: RICMS/PR (Decreto 7.871/2017): regras do cadastro de contribuintes do ICMS no Paraná (LACUNA DE FONTE OFICIAL: o termo de adesão ao Receita/PR, o prazo de 30 dias e o endereço de envio não estão na base; vêm do POP e da tela)

## Pendências e lacunas

- O termo de adesão é assinado pelo sócio com o e-CPF dele, fora da IA.
- Prazo e endereço de envio do termo vêm do POP e da tela (sem fonte na base).

## Para a contadora decidir

1. Dar o ok no gate antes de enviar a solicitação.
2. Combinar com o sócio a assinatura do termo.

## Estado final

COM RESSALVA: POP ainda não conferido pela Day; termo de adesão sem fonte na base.
