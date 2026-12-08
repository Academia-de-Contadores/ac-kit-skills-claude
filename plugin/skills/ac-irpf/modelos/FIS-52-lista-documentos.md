# FIS-52 · Modelo da lista de documentos do IRPF por cliente

> Meio do POP FIS-52. A lista base é a do POP (corpo); este modelo personaliza
> por cliente, marca o que já chegou e destaca o que falta. **Correção sobre o
> POP original:** a lista da Day pede "acesso do gov.br (login e senha)". A IA
> nunca pede nem guarda essa senha: ou o cliente baixa os documentos com o gov.br
> dele, ou a contadora usa a procuração digital (IN RFB 2.320/2026, `comum:RFB-28`).
> O envio é da contadora.

## Triagem antes da lista

Quando o cliente responde o questionário (`triagem_irpf.py modelo` gera o modelo em branco), a IA roda
`triagem_irpf.py triar` (ac-irpf): sai o perfil, a obrigatoriedade com regra e fonte (critério sem
fonte fica "nao_da_para_afirmar", LACUNA DE FONTE OFICIAL) e a lista de documentos por perfil, sem
item repetido. A contadora lê as lacunas e os avisos antes de aprovar o envio.

## Campos e origem

| Campo | Origem |
|---|---|
| `{{cliente}}`, `{{email_escritorio}}` | cadastro do cliente e do escritório |
| `{{recebidos}}` | pasta do cliente (o que já chegou), conferida pela IA |
| `{{faltam}}` | lista por perfil do `triagem_irpf.py triar` (quando o cliente respondeu o questionário) ou a lista base do POP, menos `{{recebidos}}` e o que não se aplica ao cliente |
| `{{nao_se_aplica}}` | declaração do ano anterior (sem aluguel, sem dependentes etc.), confirmado com o cliente |
| `{{acesso}}` | "você mesmo baixa pelo gov.br" ou "usamos a procuração digital" |

## Mensagem ao cliente

> Oi, {{cliente}}! Para fazer a sua declaração, já recebi: {{recebidos}}.
> Ainda falta:
> {{faltam}}
> Os informes você baixa no app ou site de cada banco e da empresa; para a pré-preenchida, {{acesso}}. Nunca mande a sua senha do gov.br. Pode enviar tudo para {{email_escritorio}}.

## Lista base (do POP), para marcar

| Grupo | Documento | Situação (recebido, falta, não se aplica) |
|---|---|---|
| Dados pessoais | CPF, título de eleitor, data de nascimento, endereço, e-mail, telefone, profissão | |
| Dados pessoais | dependentes: nome, CPF, data de nascimento | |
| Dados pessoais | dados bancários | |
| Dados pessoais | última declaração, se não foi feita pelo escritório | |
| Recebimentos | informes de bancos e corretoras | |
| Recebimentos | informes de salário, pró-labore, lucros, aposentadoria, pensão | |
| Recebimentos | aluguéis, pensão alimentícia, doações, heranças | |
| Recebimentos | DARF do carnê-leão | |
| Bens | compra e venda de bens (RENAVAM de veículo comprado; valor, de quem e para quem) | |
| Pagamentos | plano de saúde, despesas médicas e odontológicas, educação, previdência, doações | |

## Pare se

- o cliente manda login e senha do gov.br (não guardar, avisar a contadora e orientar o cliente)
- falta a declaração anterior feita por outro profissional
