# Checklist DPE-04: acompanhamento, encerramento e próximo serviço

> Meio de execução do POP DPE-04 (nível E1). A IA prepara e confere; quem clica, transmite, envia ou paga é a contadora. A IA nunca pede, lê, digita ou guarda senha, token ou certificado.

## 1. O que pedir antes de começar

- [ ] Números do mês tirados do fechamento do ponto e da folha (modelo `DPE-04-acompanhamento.exemplo.csv`).
- [ ] Custo de pessoal e faturamento, ou o percentual, do relatório do simulador do kit.
- [ ] Limites de hora extra e de banco de horas da CCT do cliente.
- [ ] Data de fim do acompanhamento escrita na proposta.

## 2. O que a IA confere

- [ ] Cada número do relatório vem de uma entrada ou de script; a IA não estima nem calcula percentual à mão.
- [ ] Funcionário perto do limite: saldo comparado com o limite da CCT; hora extra acima de 2 por dia é alerta (CLT, art. 59).
- [ ] Férias e desligamentos do mês refletidos no ajuste da escala.
- [ ] Data da segunda etapa (40 horas em 16/12/2027) conferida no script de jornada (proximas_regras).
- [ ] Pedido fora do escopo: responder com orçamento, não com trabalho.

## 3. Onde a contadora age (gate)

- [ ] A contadora revisa e envia o relatório mensal e o registro de encerramento.
- [ ] A contadora decide o orçamento de pedido fora do escopo e o próximo serviço (FIN-05, PED-02 ou PED-01).

## 4. Evidência para o pacote

- [ ] Relatório do mês.
- [ ] Registro e checklist de encerramento.
- [ ] Tarefa da revisão da segunda etapa com a data.
- [ ] Próximo serviço registrado no CRM.

## 5. Pare se

- limites da CCT não informados
- números do relatório sem conferência
- depoimento ou indicação sem autorização escrita
- data da segunda etapa sem conferência
- pedido fora do escopo tratado como incluído

## 6. Fontes

- `dp:dp-014`: EC 141/2026: 42 horas semanais e 2 repousos a partir de 16/12/2026 e 40 horas a partir de 16/12/2027, sem redução de salário; cláusulas coletivas incompatíveis perdem efeito em 2 meses (art. 3º)
- `dp:dp-001`: CLT: jornada de 8 horas por dia (art. 58) e até 2 horas extras por dia, com adicional de no mínimo 50% (art. 59)
- `dp:dp-036`: Mediador do MTE: CCT ou ACT registrada do cliente, com vigência e cláusulas de jornada, compensação e banco de horas
