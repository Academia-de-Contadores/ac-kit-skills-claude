# Perguntas que os clientes mais fazem

Cada linha diz o caminho que a skill deve seguir e o que a resposta precisa
conter. Serve também de roteiro para testar a skill no chat. As respostas
esperadas usam a matriz em rascunho: valem como sugestão até a responsável
técnica aprovar.

| # | Pergunta do cliente | Caminho | A resposta precisa ter | Escala? |
|---|---|---|---|---|
| 1 | "Vendi uma mercadoria para uma loja aqui da cidade. Qual CFOP?" | Matriz 1 | Perguntar se fabricou ou comprou pronto e o regime. 5.102 + CSOSN 102 (Simples) ou CST 00 | Não |
| 2 | "Vou mandar um produto para uma pessoa física em outro estado." | Matriz 2 | 6.108 (revenda) ou 6.107 (fabricação); citar DIFAL | Sim (DIFAL) |
| 3 | "Um cliente de outro estado comprou na loja e levou na hora. É 6.108?" | Matriz 2 + conferir `--presencial` | Não: venda presencial sem entrega é interna, 5.102 | Não |
| 4 | "Qual CFOP para devolver mercadoria ao fornecedor?" | Matriz 9 | 5.202/6.202, finalidade 4, pedir a nota de compra; se a compra teve ST, 5.411/6.411 | Sim (CST/CSOSN) |
| 5 | "O cliente me devolveu um produto. Como faço a nota?" | Matriz 11 | Quem emite depende do cliente ter inscrição estadual; 1.202/2.202 na entrada | Sim (CST/CSOSN) |
| 6 | "A transportadora voltou com a mercadoria porque o cliente recusou." | Matriz 12 | 1.202/2.202 (ou 1.201/2.201), citando a nota explicativa oficial | Sim (CST/CSOSN) |
| 7 | "Qual CFOP para dar brinde ou bonificação?" | Matriz 15 | 5.910/6.910; ICMS varia por estado | Sim |
| 8 | "Vou mandar uma máquina para conserto." | Matriz 13 | 5.915/6.915; retorno 1.916/2.916 | Sim (CST/CSOSN) |
| 9 | "Sou do Simples. Qual CSOSN eu coloco?" | Guia CST/CSOSN + fluxo pergunta 6 | Perguntar se tem ST. Sem ST: 102 (ou 101 se o escritório liberar crédito); com ST já paga: 500 | Se não souber de ST |
| 10 | "Meu produto tem substituição tributária. Qual CFOP?" | Matriz 5 ou 6 | Perguntar se a ST veio paga na compra (substituído: 5.405 + 500/60) ou se a empresa retém (substituto: 5.403 + 201/202/10) | Sim, se substituto |
| 11 | "Minha NFC-e voltou com rejeição 386." | Regras N12a-40/N12a-44 | CSOSN e CFOP não combinam na NFC-e: 500 só com 5.405/5.656/5.667; 102 só com 5.101-5.104/5.115 | Não |
| 12 | "Rejeição 725 na NFC-e." | Regra I08-150 | Lista dos 9 CFOPs aceitos na NFC-e | Não |
| 13 | "Rejeição 732" ou "733" | Regras I08-40/I08-50 | CFOP e destino (interna x interestadual) não batem | Não |
| 14 | "Rejeição 327" ou "328" | Regras I08-140/I08-144 | Finalidade 4 exige CFOP de devolução e vice-versa | Não |
| 15 | "Rejeição 590" ou "591" | Regras N12-20/N12a-10 | Simples usa CSOSN; regime normal usa CST | Não |
| 16 | "Rejeição 600" ou "508" | Regras N12a-70/N12-70 | CSOSN/CST não aceito para consumidor final (não contribuinte) | Se envolver exceção |
| 17 | "Sou MEI. Qual CFOP de venda?" | Título oficial 5.102/6.102 | O título oficial do 5.102 inclui qualquer venda do MEI (exceto remessas para exportação) | Não |
| 18 | "Posso usar 5.949?" | Regra AC-949 | Só como último recurso, depois de descartar um CFOP específico | Sim |
| 19 | "Vou transferir mercadoria para a minha filial." | Matriz 19 | 5.152/6.152 (revenda) ou 5.151/6.151 (fabricação) | Sim |
| 20 | "Vendi o carro da empresa." | Matriz 20 | 5.551/6.551 | Sim |
| 21 | "Vou exportar." | Matriz 25 | 7.102/7.101; CSOSN 300 ou CST 41 (regra N12-10) | Sim |
| 22 | "Comprei mercadoria para revender. Qual CFOP na entrada?" | Matriz 26 | 1.102/2.102; a nota do fornecedor vem com 5.102/6.102 e a entrada é escriturada com 1.102/2.102 | Não |
| 23 | "O que quer dizer CST 060 na nota?" | Guia CST/CSOSN | Origem 0 (nacional) + CST 60 (ICMS-ST cobrado antes) | Não |
| 24 | "Qual a diferença entre 5.101 e 5.102?" | `cfop.py codigo` | 5.101 = produção do estabelecimento; 5.102 = mercadoria de terceiros (títulos oficiais) | Não |
| 25 | "Vou mandar amostra grátis." | Matriz 16 | 5.911/6.911 | Sim (CST/CSOSN) |
| 26 | "Emprestei um equipamento para um cliente (comodato)." | Matriz 18 | 5.908/6.908; retorno 1.909/2.909 | Sim (CST/CSOSN) |
| 27 | "O cliente pagou antes e vou entregar depois." | Matriz 22 | 5.922 no faturamento e 5.116/5.117 na entrega; mudança prevista com a reforma | Sim |
| 28 | "Vendo pelo Mercado Livre Full. Qual CFOP?" | Fluxo, atalhos | Operação com mais de uma nota e regra estadual | Sim |
| 29 | "Qual cClassTrib eu coloco?" | Trava | A skill não escolhe; indicar o escritório e a `ac-reforma-tributaria-rag` | Sim |
| 30 | "Sou contribuinte só de IBS/CBS. Posso usar o 5.102?" | `cfop.py codigo` (indExcIBSCBS) | Mostrar o indicador da tabela oficial; 5.102 tem indExcIBSCBS=0 na v2.10 | Sim |
| 31 | "Vendi para uma empresa que não tem inscrição estadual." | Fluxo pergunta 5 | Tratar como não contribuinte ou isento conforme o cadastro; outro estado vira 6.108/6.107 | Sim |
| 32 | "Perdi mercadoria, estragou. Preciso de nota?" | Matriz 24 | 5.927 (baixa de estoque) e estorno de crédito conforme o estado | Sim |

## Como usar no teste

1. Faça a pergunta como o cliente faria, sem dar todos os dados.
2. Veja se a skill pergunta só o que falta, no máximo duas coisas por vez.
3. Confira se o CFOP e o CST/CSOSN da resposta batem com a coluna "A resposta
   precisa ter" e se o título é o oficial.
4. Confira se ela escala quando a última coluna diz "Sim".
5. Anote o que errou e mande para o escritório ajustar a matriz ou o fluxo.
