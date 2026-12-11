# Cardápio de operações por cliente

O cardápio é a lista das operações que **um** cliente faz no dia a dia, com o
CFOP e o CSOSN ou CST que o escritório aprovou para ele. É o que permite a
skill responder direto, sem "confirme com o escritório".

## Onde fica

- `MODELO-cardapio-cliente.csv`: o molde, sem aprovação.
- `EXEMPLO-ficticio.csv`: exemplo com empresa inventada, só para teste. Nunca
  use para responder um cliente de verdade.
- Cardápio de cliente real **não entra neste repositório**. Fica na pasta do
  escritório ou no projeto do Claude do escritório, e é anexado na conversa
  quando for usado.

## Colunas

| Coluna | O que pôr |
|---|---|
| cliente | Nome do cliente (só no arquivo do escritório) |
| operacao | A operação nas palavras do cliente |
| sentido | `saida` ou `entrada` |
| destino | `interna`, `interestadual` ou `exterior` |
| destinatario | `contribuinte`, `isento` ou `nao_contribuinte` |
| modelo | `55` (NF-e) ou `65` (NFC-e) |
| regime | `simples` (Simples Nacional e MEI) ou `normal` |
| finalidade | `1` normal, `2` complementar, `3` ajuste, `4` devolução (vazio = 1) |
| cfop | Ex.: `5.102` |
| csosn / cst | Só um dos dois, conforme o regime |
| origem | `0` a `8` |
| observacao | O que o cliente precisa conferir antes de emitir |
| aprovado_por / aprovado_em | Quem aprovou e quando (AAAA-MM-DD). Vazio = não aprovado |
| revisar_em | Data da próxima revisão (AAAA-MM-DD) |

## Conferir antes de usar

```
python3 scripts/cfop.py cardapio <arquivo.csv>
```

Estados possíveis: `APROVADO` (pode responder direto), `APROVADO COM ALERTA`,
`SEM APROVAÇÃO`, `REVISÃO VENCIDA` e `COM ERRO`. Só `APROVADO` libera
resposta direta. Os demais viram sugestão para o escritório confirmar.

## Como montar o primeiro cardápio de um cliente

1. Puxar as últimas notas emitidas pelo cliente (relatório do emissor ou do
   Domínio) e listar as combinações de CFOP + CSOSN/CST que se repetem.
2. Escrever cada uma como o cliente falaria ("venda no balcão", "devolução ao
   fornecedor").
3. Conferir com o comando acima, corrigir o que der erro.
4. A responsável técnica aprova linha por linha e preenche as datas.
