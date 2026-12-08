# FIS-20 · Checklist da temporada do IRPF (processo blindado)

> Meio do POP FIS-20 (nível E1). A declaração é preenchida e transmitida no
> programa da Receita (PGD ou Meu Imposto de Renda) e a malha é acompanhada no
> e-CAC: sistemas da Receita Federal, sem automação (IN RFB 2.320/2026, art. 13,
> `comum:RFB-28`; Termo de Uso da RFB, item 7.2.2, `softwares:ECAC-06`). A IA
> organiza a pasta, aponta o que falta, monta o relatório por ficha e o checklist
> anti-malha; a contadora revisa, preenche, transmite e acompanha. A IA nunca
> pede a senha do gov.br do cliente.
>
> Regras do exercício (prazo, quem é obrigado, limites, multa) mudam todo ano e
> não estão na base: conferir na Receita antes de usar (LACUNA DE FONTE OFICIAL
> para o exercício 2027). Tabela anual do IR: `dp:dp-034`.

## O que pedir

| O que | De onde vem | Obrigatório |
|---|---|---|
| política de atendimento assinada (ou o "OK" escrito) | cliente, em janeiro | sim |
| documentos do cliente (identificação, rendimentos, dedutíveis, bens e dívidas) | cliente, pela lista do FIS-52 | sim |
| declaração do ano anterior | cliente ou pasta do escritório | sim |
| pré-preenchida da Receita | a contadora baixa (procuração ou acesso do cliente) | não |
| planilha de controle de entregas | escritório | sim |

## Passos

1. **IA:** abrir 1 pasta, 1 checklist e 1 status por cliente na planilha de controle.
2. **IA:** marcar cada documento da lista do FIS-52 (saída do `triagem_irpf.py`) como recebido, falta ou divergente (informe com valor diferente do ano anterior sem motivo, CPF de dependente faltando).
3. **IA:** montar a mensagem de cobrança só do que falta, na trilha de 5 mensagens do POP; urgência só para quem aceitou a política.
4. **IA:** com a pasta completa, montar o relatório por ficha (o que preencher e de qual documento vem); dado que falta fica PENDENTE e volta ao cliente, nunca no chute.
5. **Contadora:** revisa o relatório e preenche no programa da Receita ficha a ficha.
6. **IA:** conferência anti-malha com `conferir_informes.py conferir` (informes x declaração preenchida): fontes pagadoras, IR retido, previdência, despesas médicas, dependentes, bens e saldos. Achado que bloqueia volta para a contadora resolver ou registrar a decisão. Fora do script, a IA lembra movimentação bancária, aluguel e carnê-leão.
7. **IA:** `pacote_irpf.py resumo` com o resultado (imposto a pagar ou restituir lido do programa pela contadora) e `pacote_irpf.py aprovar` com o ok escrito dela; o ok guarda o hash da declaração conferida.
8. **Contadora (ato externo, gate):** transmite a declaração.
9. **IA, depois do ato:** `pacote_irpf.py registrar` no recibo (CPF, exercício e resultado batem com o aprovado), salvar com o nome padronizado e registrar na planilha.
10. **IA, depois do ato:** mensagem ao cliente com o resultado e o honorário; envio só com o ok.
11. **Contadora:** acompanha a malha no e-CAC; a IA lembra a data de olhar e registra o que ela encontrar.

Scripts da ac-irpf: `triagem_irpf.py` (perfil e lista), `conferir_informes.py` (anti-malha) e `pacote_irpf.py` (resumo, ok e recibo). Nenhum deles calcula o imposto nem transmite.

## Evidência

- checklist de documentos executado (recebido, falta, divergente)
- relatório por ficha com as pendências resolvidas
- conferência anti-malha (`conferir_informes.py`) sem achado que bloqueia em aberto
- resumo e ok da contadora (`pacote_irpf.py aprovar`)
- recibo de entrega registrado (`pacote_irpf.py registrar`) e mensagem enviada ao cliente

## Pare se

- falta documento que muda o resultado (informe de rendimentos, bens)
- o cliente oferece login e senha do gov.br (recusar; usar procuração ou o próprio cliente)
- regra do exercício não conferida na Receita
- variação patrimonial sem explicação
