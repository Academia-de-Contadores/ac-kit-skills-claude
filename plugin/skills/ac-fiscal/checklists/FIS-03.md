# FIS-03 · Checklist da rotina mensal do MEI (dias 5, 15 e 25)

> Meio do POP FIS-03. A IA lança o faturamento, roda a conta do limite
> (`scripts/limite_mei.py`, tabela `dados/mei-limite-2026.json`), prepara as três
> mensagens do mês e a lista de pendências. Quem gera o DAS é o cliente no PGMEI
> ou no app MEI oficial: a IA não abre o PGMEI (sistema da Receita Federal, sem
> automação: IN RFB 2.320/2026, art. 13). Nada é enviado ao cliente sem o ok da
> contadora.

## 1. O que pedir

| O que | De onde vem | Obrigatório |
|---|---|---|
| faturamento do mês anterior, com onde recebeu (conta do negócio, CPF, maquininha) | cliente, no dia 5 | sim |
| notas emitidas no mês | cliente ou Emissor Nacional (consulta da contadora) | sim |
| comprovante do DAS do mês anterior | cliente | sim |
| planilha de controle de faturamento do escritório | pasta do cliente | sim |

## 2. Dia 5: lançar e conferir

- [ ] Lançar cada receita uma vez. Transferência entre contas próprias não entra; receita da atividade recebida no CPF entra.
- [ ] Conciliar as notas com os recebimentos; diferença vai para a lista de pendências.
- [ ] Rodar `python3 scripts/limite_mei.py --ano <ano> --receitas "<jan>;<fev>;..."` e lançar no registro o acumulado, o % usado e quanto falta.
- [ ] Status `atencao` (80% ou mais) ou `acima_do_limite`: avisar a contadora no mesmo dia.
- [ ] Sem resposta do cliente até o dia 10: preparar a segunda cobrança.

## 3. Dia 15: lembrete do DAS

- [ ] Preparar o lembrete com o passo a passo do PGMEI do POP (o cliente gera; só pelo PGMEI ou app oficial; alerta de golpe por WhatsApp ou Pix).
- [ ] Marcar no registro quem já mandou o comprovante.

## 4. Dia 25: resumo de 4 linhas

- [ ] Rodar `limite_mei.py ... --resumo --nome "<negócio>" --mes "<MM/AAAA>" --alerta "<frase>"`.
- [ ] Escolher o alerta do mês na tabela do POP (passo 3) e trocar qualquer número de regra por `[conferir regra vigente]` se a contadora não conferiu.
- [ ] Entregar os resumos para o ok da contadora; ela envia.

## 5. Onde a contadora age

1. Aprova o lançamento e o alerta de quem passou de 80%.
2. Envia as mensagens dos dias 5, 15 e 25 (ou aprova o envio).
3. Decide desenquadramento, migração para ME, dívida e empregado.

## 6. Evidência

- planilha de controle com o mês lançado e o % do limite
- comprovante do DAS guardado (ou cobrança registrada)
- resumo de 4 linhas aprovado e enviado

## 7. Pare se

- cliente acima de 80% do limite ou com receita acima dele
- faturamento não bate com notas e recebimentos
- DAS em atraso com dívida (remissão da LC 238/2026: a contadora confere a regulamentação)
- cliente quer contratar empregado
- a regra de limite, DAS ou nota mudou e não foi conferida
