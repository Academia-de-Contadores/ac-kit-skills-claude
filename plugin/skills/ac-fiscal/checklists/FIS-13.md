# FIS-13 · Checklist do ciclo de acompanhamento da Reforma

> Meio do POP FIS-13. Executora: `ac-reforma-tributaria-rag` (consulta ao corpus
> da Reforma com fonte e lacuna). A IA monta o pacote do ciclo (pauta, situação
> das tarefas, aviso de norma nova e minuta do registro); a reunião, a decisão e
> o envio ao cliente são da contadora.

## 1. O que pedir

| O que | De onde vem | Obrigatório |
|---|---|---|
| plano de ação do FIS-10 (ações A-01 a A-10, com responsável, marco e evidência) | pasta do cliente | sim |
| situação de cada tarefa e pendências | cliente e analista | sim |
| escopo do pacote contratado (Essencial, Completo ou Premium) | contrato do cliente | sim |
| anotações da reunião anterior | pasta do cliente | não |

## 2. O que a IA confere e prepara

- [ ] Montar a planilha de situação: ação, responsável, data combinada, situação (feito, em andamento, atrasado, bloqueado), evidência recebida.
- [ ] Separar o que o pacote contratado cobre e o que é extra.
- [ ] Consultar a skill `ac-reforma-tributaria-rag` (perfil current) para norma nova desde o último ciclo, com `needs_current_source=true`, e escrever o aviso só com fonte e data. Sem fonte: "LACUNA DE FONTE OFICIAL" e nada de conclusão.
- [ ] Conferir as premissas de 2027 em `references/cbs-2027-simulation.md` da executora: até a resolução do Senado (prazo de 15/12/2026), a CBS de 11,3% é referência do TCU, não alíquota fixada.
- [ ] Montar a pauta (até 5 itens: tarefas atrasadas, decisões pendentes, norma nova, próximos marcos, data do próximo ciclo).
- [ ] Deixar pronta a minuta do registro de decisões, com espaço para o que for decidido na reunião.

## 3. Onde a contadora age

1. Confere a pauta e o aviso de norma nova.
2. Faz a reunião com o cliente e decide.
3. Aprova e envia o registro de decisões.

## 4. Evidência

- planilha de situação do ciclo
- registro de decisões enviado, com a data
- data do próximo ciclo marcada

## 5. Pare se

- o cliente pede nova decisão de regime (volta ao FIS-10)
- a norma nova muda o plano e ainda não tem fonte oficial
- o pedido está fora do pacote contratado (proposta de extra, com a contadora)
