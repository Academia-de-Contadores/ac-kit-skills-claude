# Classificação contábil

## Contrato de decisão

1. Procurar correspondência explícita por nome, alias ou regra empresarial documentada.
2. Confirmar que código e nome existem no plano fornecido.
3. Registrar justificativa e confiança.
4. Se houver mais de uma conta plausível, deixar pendente.
5. Se não houver correspondência, deixar código e conta vazios.

## Contas de adiantamento

Não usar 527, 607 ou qualquer conta de adiantamento como fallback automático. Usar somente quando:

- a conta existe no plano;
- a regra da empresa determina esse tratamento;
- a natureza do movimento foi confirmada;
- o contador aprovou.

## Confiança

- `alto`: correspondência nominal ou regra documental inequívoca.
- `medio`: contexto consistente, mas falta um comprovante.
- `baixo`: descrição genérica, pessoa ausente ou natureza ambígua.

Somente `alto` com conta existente pode ser marcado automaticamente como `conciliado`. Os demais permanecem `pendente`.

## IBS e CBS (a partir de 2027)

Regra da OT CFC 1/2026 (`contabil:ctb-008`): IBS e CBS são cobrados por fora. O valor destacado na nota não é receita da empresa. Na venda, vai para CBS a Recolher e IBS a Recolher. Na compra, o crédito vai para CBS a Recuperar e IBS a Recuperar e não entra no custo do estoque. A CBS começa em 2027, e o IBS de teste vale em 2027 e 2028 (EC 132/2023, `comum:FED-45`).

- Só classificar quando o plano tiver as contas de IBS e CBS a recolher e a recuperar. Sem elas, deixar pendente e pedir a criação à contadora.
- Crédito com direito duvidoso (nota sem destaque, fornecedor no Simples sem opção pelo recolhimento por fora, uso e consumo) fica `pendente`. Não marcar como conciliado.
- Alíquota de referência da CBS de 2027: LACUNA DE FONTE OFICIAL. O valor vem da nota, nunca de conta feita aqui.
- Exemplo de lançamentos: `modelos/ibs-cbs-2027.exemplo.md` da skill `ac-contabil`.
