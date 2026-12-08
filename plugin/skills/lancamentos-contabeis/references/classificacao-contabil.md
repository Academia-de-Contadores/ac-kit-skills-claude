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
