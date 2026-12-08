---
importacao:
  menu: "Contabilidade: Utilitários > Zeramento (menu do POP da Day; não conferido na Central de Soluções)"
---

# Leiaute CON-02 · Zeramento (encerramento das contas de resultado)

LACUNA DE FONTE OFICIAL: o zeramento não tem arquivo de importação. É uma
rotina do próprio Domínio (Utilitários > Zeramento, com data e histórico, no
POP da Day), e não achei na base nenhum leiaute de importação para ele. Por
isso `gerar_importacao.py` recusa este leiaute, e a IA não monta arquivo: ela
entrega o roteiro com os números lidos do balancete, e quem roda o zeramento
é a contadora.

O que a base diz sobre o zeramento:

- Na ECD, o zeramento são os lançamentos de encerramento das contas de
  resultado (registro I200 com indicador "E"), e o validador confere, por data
  de apuração, que eles batem com o saldo das contas de resultado antes do
  encerramento (registros I350 e I355; Manual da ECD, leiaute 9,
  `contabil:ctb-012`).
- A ECF lê da ECD esses saldos antes do encerramento por data de apuração
  (registro C350) e trabalha por período de apuração, trimestral (T01 a T04)
  ou anual (A00 a A12) (Manual da ECF, leiaute 12, blocos C e K,
  `contabil:ctb-014`). Por isso o POP manda zerar na periodicidade do IRPJ e
  da CSLL quando o cliente entrega ECD e ECF.
- Se entrarem por importação lançamentos de contas de resultado, o zeramento
  dessas contas é ajustado à mão com a origem "Zeramento" (solução 7584,
  `contabil:ctb-021`, ficha própria na base).
- Zeramento feito por engano se corrige por estorno, com histórico que diga o
  motivo, a data e o lançamento de origem (ITG 2000 (R1), itens 31 a 36,
  `contabil:ctb-006`).

## Roteiro que a IA entrega (sem arquivo)

| Item | O que a IA preenche | De onde vem |
|---|---|---|
| Balancete antes do zeramento | saldo de cada conta de resultado na data do zeramento | entrada.balancete liberado pela gestora |
| Resultado do período | o resultado que o balancete mostra, sem conta feita pela IA | entrada.balancete liberado pela gestora |
| Data do zeramento | último dia do período (mensal, trimestral ou anual) | contadora (periodicidade do cliente) |
| Histórico | o histórico de encerramento do exercício cadastrado no Domínio | contadora |
| Conferência depois | contas de resultado zeradas e resultado no patrimônio líquido | entrada.balancete depois do zeramento |

Proposta para a AC: como não há arquivo, o CON-02 serviria melhor como E1
(checklist com o roteiro) do que como D. A ficha continua D até a AC decidir.
