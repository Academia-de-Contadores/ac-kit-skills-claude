# Pedidos por POP

Um CSV por frente (`<skill>.csv`), com as colunas `codigo,pedido,observacao`.
Cada linha é um pedido como a contadora falaria, sem citar o código do POP.
Todo POP precisa de pelo menos um pedido aqui (critério 6 do medidor).

`python3 scripts/medir_pronto.py` roda o roteador em cada pedido e confere se o
POP aparece entre os 3 primeiros.
