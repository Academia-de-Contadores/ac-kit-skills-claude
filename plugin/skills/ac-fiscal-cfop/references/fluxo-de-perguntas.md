# Fluxo de perguntas

Pergunte só o que ainda não sabe e só o que muda o código. Uma ou duas
perguntas por mensagem. Se o cliente já contou na primeira mensagem, não
pergunte de novo.

## Ordem

| # | Pergunta em linguagem de cliente | O que muda | Se responder "não sei" |
|---|---|---|---|
| 1 | "A nota é de algo que sai da sua empresa ou de algo que está entrando?" | Primeiro dígito: 5, 6, 7 (saída) ou 1, 2, 3 (entrada) | Pergunte o que aconteceu (passo 3) e deduza |
| 2 | "Quem recebe fica no mesmo estado que você, em outro estado ou fora do Brasil?" | 5 ou 1 = mesmo estado; 6 ou 2 = outro estado; 7 ou 3 = exterior | Peça a cidade e o estado do comprador |
| 2a | Se for outro estado e consumidor final: "A pessoa comprou na loja e levou na hora, ou foi entregue no endereço dela?" | Venda presencial sem entrega é operação interna (5.xxx) | Escale |
| 3 | "O que aconteceu? Venda, devolução, troca, brinde, conserto, empréstimo, transferência para filial..." | Grupo do CFOP | Peça para contar com as próprias palavras |
| 4 | Se for venda: "Você fabricou esse produto ou comprou pronto para revender?" | x.101 (fabricação) ou x.102 (revenda) | Pergunte se a empresa é indústria ou comércio |
| 5 | Se for venda: "Quem está comprando é empresa com inscrição estadual, empresa sem inscrição, ou pessoa física / consumidor final?" | x.102 ou x.108 (outro estado); CST/CSOSN aceitos; DIFAL | Peça o CNPJ ou CPF do comprador (sem guardar) e escale |
| 6 | "Esse produto tem ICMS-ST (substituição tributária)? Na nota de compra aparece ICMS-ST retido?" | x.405 / x.403 / x.401; CSOSN 500 ou 201/202; CST 60 ou 10 | Escale: depende do cadastro do produto (NCM/CEST) |
| 7 | "Sua empresa é do Simples Nacional, MEI ou Lucro Presumido/Real?" (só se o escritório ainda não souber) | CSOSN (Simples e MEI) ou CST (demais) | Escale |
| 8 | "Vai emitir NF-e (nota completa) ou NFC-e (cupom no caixa)?" | NFC-e aceita poucos CFOPs | Pergunte se a venda é no balcão para consumidor |
| 9 | Se for devolução: "Qual é a nota original? Pode mandar o número ou a chave?" | Finalidade 4, nota referenciada, CST/CSOSN igual ao da nota original | Escale |

## Atalhos

- "Vendi no balcão / no caixa / cupom" = NFC-e, saída, mesmo estado,
  consumidor final.
- "Comprei de fora do país" = entrada, exterior (3.xxx), quase sempre escala.
- "O cliente devolveu" = depende de quem emite: empresa com inscrição estadual
  normalmente emite a própria nota de devolução (5.202/6.202) e o seu cliente
  só lança a entrada; consumidor final não emite, então o seu cliente emite a
  nota de entrada (1.202/2.202, finalidade 4).
- "Mercado Livre Full", "venda à ordem", "conta e ordem", "armazém geral",
  "drop shipping": escale. São operações com mais de uma nota e regra estadual.

## Dados que nunca pedir

Senha, certificado digital, código de acesso de portal, dados bancários. Para
CNPJ ou CPF do comprador, use só para entender o caso e não grave.
