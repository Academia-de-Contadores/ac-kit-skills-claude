# FIS-11 · Modelo do mapa da carteira e das mensagens da Reforma

> Meio do POP FIS-11. Executora: `ac-reforma-tributaria-rag`. A IA monta a
> planilha (uma linha por cliente) a partir do cadastro e classifica a prioridade
> pelos critérios do POP; escreve uma mensagem por perfil. Não cita alíquota de
> 2027 como fixada (premissa em `references/cbs-2027-simulation.md` da executora,
> pendente do Senado até 15/12/2026). O envio é da contadora.

## Colunas da planilha (CSV)

`cliente,regime,b2b_ou_b2c,cliente_grande,credito_comprador,concentracao,prioridade,observacao`

| Coluna | Origem |
|---|---|
| cliente, regime | cadastro do cliente (`cliente.json`: `regime`) |
| b2b_ou_b2c | cadastro ou pergunta ao cliente; sem dado: `a conferir` |
| cliente_grande, credito_comprador, concentracao | carteira do cliente (o cliente informa) |
| prioridade | regra do POP: alta se vende para PJ do regime regular, tem cliente grande ou o comprador pede crédito; média se B2B misto; baixa se só consumidor final ou MEI |
| observacao | o que falta conferir |

MEI vai numa lista à parte, com prioridade baixa e mensagem própria.

## Tabela "O que eu digo, o que eu não digo, o que precisa de dados"

| Digo | Não digo | Preciso de dados |
|---|---|---|
| Em 2027 começa a CBS e o IBS de teste; o Simples tem opção de recolher IBS e CBS por fora | "Sua carga vai subir X%" | RBT12, perfil de venda, compras com crédito |
| Vamos olhar o seu caso antes de decidir | "Fique no Simples" ou "saia do Simples" | |

## Mensagens por perfil (curtas, sem alíquota fixada)

- **Simples que vende para empresa:** Oi, {{nome}}! Em 2027 a Reforma muda a forma como seus clientes empresas aproveitam crédito. Quero olhar o seu caso com números antes de qualquer decisão. Posso te mandar a lista do que preciso?
- **Simples que vende para consumidor final:** Oi, {{nome}}! A Reforma começa em 2027. Para quem vende ao consumidor final, o primeiro passo é conferir notas e cadastro de produtos. Te aviso do que precisar.
- **MEI:** Oi, {{nome}}! Em 2027 mudam regras do MEI (limite e nota). Vou te avisar o que muda no seu caso assim que a regra estiver confirmada.
- **Presumido e Real:** Oi, {{nome}}! Em 2027 a CBS entra no lugar do PIS e da Cofins. Vamos rever cadastro de itens, notas e contratos. Te mando o plano.
- **Convite ao diagnóstico (prioridade alta):** {{nome}}, pelo seu perfil vale fazer o diagnóstico de adequação (FIS-10) antes do prazo de opção. Posso agendar?

## Pare se

- falta o regime do cliente no cadastro
- a norma nova não tem fonte oficial (escrever LACUNA DE FONTE OFICIAL e não mandar)
- alguém pede disparo em massa sem o ok da contadora
