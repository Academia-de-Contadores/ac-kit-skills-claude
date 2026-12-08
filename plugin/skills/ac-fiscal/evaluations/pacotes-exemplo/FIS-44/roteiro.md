# Roteiro: Receita Estadual do Paraná, sistema Receita/PR (DF-e, NFC-e, CSC)

- Cliente: Comércio Fictício de Utilidades Ltda
- Modo: navegador
- Endereço: https://receita.pr.gov.br/
- Login: sempre da contadora (senhacontadora). Nunca me passe senha, código ou certificado.

## Passos

1. Chame a contadora: Receita/PR, login. a contadora entra.
2. Leia o texto da página, vá para "menu à esquerda DF-e → NFC-e → CSC → Controle". clicar. Uma ação por vez.
3. Leia o texto da página, vá para "tabela de CSC". contar os CSC com situação Ativo; com 2 ativos, parar. Uma ação por vez.
4. Leia o texto da página, vá para "Ambiente". Produção (ou Homologação, se o pedido for de teste). Valor: pedido-csc.csv. Uma ação por vez.
5. Leia o texto da página, vá para "CNPJ". CNPJ do cliente. Valor: 22.333.444/0001-00. Uma ação por vez.
6. Não clique em "gate" ainda. Leia o resumo da tela, grave em tela.json e rode conferir-tela. Só aja com resultado OK.
7. Chame a contadora: Solicitar. depois do ok.
8. Chame a contadora: tabela: CSC e Id Token. a contadora copia os dois para o emissor; a IA anota só o Id Token e a situação.
9. Leia o texto da página, vá para "Revogar". não usar: revogação é decisão da contadora, fora desta receita. Uma ação por vez.

## Arquivos esperados

- registro do Id Token e da situação (CSC tarjado)
- confirmação do emissor
