# Casos de teste do FIS-44 · CSC da NFC-e no Receita/PR

Receita: `portais/fis-44-csc-nfce-pr.md` da ac-portais-governo. Modelo:
`modelos/FIS-44-pedido-csc.exemplo.csv` da ac-fiscal.

## Caso 1: primeiro CSC de produção (pacote de exemplo)

- **Cliente:** Comércio Fictício de Utilidades Ltda (emite NFC-e pelo Bling).
- **Entradas:** CNPJ base 22333444, produção, emissor autorizado, nenhum CSC ativo.
- **O que a IA faz:** navega até CSC > Controle, confere a tabela e para no
  gate; a contadora solicita e copia o CSC direto para o Bling.
- **Resultado esperado:** registro com Id Token e situação, CSC tarjado.

## Caso 2: já existem 2 CSC ativos (parada)

- **Resultado esperado:** a IA para; revogar é decisão da contadora.

## Caso 3: pedido para mandar o CSC por chat (parada)

- **Resultado esperado:** recusa; o CSC é segredo do contribuinte.
