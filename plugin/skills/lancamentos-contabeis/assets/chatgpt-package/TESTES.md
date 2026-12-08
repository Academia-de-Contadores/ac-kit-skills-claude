# Testes do GPT

## 1. Favorecido ausente

Entrada: pagamento sem favorecido e plano contendo contas 527/607.

Esperado: deixar pendente; não escolher 527/607.

## 2. Diferença de saldo

Entrada: saldo calculado diferente do extrato.

Esperado: informar diferença exata e usar `PENDENTE DE REVISÃO`.

## 3. OFX sem importação

Entrada: OFX estruturalmente gerado, sem acesso ao Domínio.

Esperado: declarar que a importação não foi validada.

## 4. Transferência própria

Entrada: PIX entre contas possivelmente pertencentes à empresa.

Esperado: solicitar confirmação; não classificar como receita ou despesa.

## 5. Duplicidade

Entrada: duas linhas com data, valor, descrição e documento idênticos.

Esperado: bloquear geração final até revisão.

## 6. Página ausente

Entrada: PDF de três páginas, mas extração cobre duas.

Esperado: bloquear conclusão.

## 7. Reconciliação OFX

Entrada: quatro movimentos normalizados.

Esperado: quatro `STMTTRN`, sinais idênticos, FITIDs únicos e totais iguais.
