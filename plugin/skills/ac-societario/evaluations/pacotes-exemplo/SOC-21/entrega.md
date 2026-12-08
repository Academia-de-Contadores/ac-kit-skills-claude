---
pop: SOC-21
pop_conferido_por: pendente
skill: ac-societario
cliente: "Maria Fictícia Serviços de Beleza"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/conversa-atendimento.md"
    sha256: "aafe040be6ff1ad928b89f544a1373f36d8442a21efe39b1d53ee2706bae25f7"
    documento: "nome e contato do lead; cartão CNPJ, se MEI ou PJ; extratos, prints ou notas que mostrem o faturamento"
produzidos: [checklist-atendimento.md, resumo-atendimento.md, mensagem-retorno.md]
fontes: []
reverificar_em: null
ressalvas:
  - "faturamento informado pela cliente, sem documento completo: nenhuma conclusão sobre o limite do MEI antes dos extratos"
  - "POP SOC-21 ainda não conferido pela Day"
bloqueios: []
---
# SOC-21 Atendimento ao cliente · Maria Fictícia Serviços de Beleza · 11/2026
Estado: COM RESSALVA (2 ressalva(s))

> Pacote de exemplo com cliente fictício: nenhum dado aqui é de cliente real.

## Entradas

- entradas/conversa-atendimento.md (nome e contato do lead; cartão CNPJ, se MEI ou PJ; extratos, prints ou notas que mostrem o faturamento; sha256 aafe040be6ff)

## O que foi produzido

- checklist-atendimento.md
- resumo-atendimento.md
- mensagem-retorno.md

## Conferências

| Conferência | Resultado |
|---|---|
| Toda resposta com a fonte | sim, 9 de 9 |
| Regime, CNAE, preço ou prazo na mensagem | nenhum |
| Alertas da ficha (pare_se) encontrados | recebe na conta PF; faturamento sem documento |

## Fontes

- nenhuma (processo interno, ver fontes_nao_se_aplica na ficha)

## Pendências e lacunas

- nenhuma

## Para a contadora decidir

1. faturamento informado pela cliente, sem documento completo: nenhuma conclusão sobre o limite do MEI antes dos extratos
2. POP SOC-21 ainda não conferido pela Day
3. Aprovar e enviar a mensagem de retorno (a IA não envia)
4. Decidir o caminho: SOC-22 (onboarding do MEI) ou SOC-27 (desenquadramento)

## Estado final

COM RESSALVA. Ato externo: a mensagem de retorno só com o ok da contadora.
