# Checklist SOC-30 · Documentos para mudança de contador

> As quatro seções são as do POP da Day (DP, Fiscal, Contábil e Legalização).
> A IA marca cada item como `recebido`, `faltando` ou `não se aplica (motivo)`,
> conferindo o que chegou na pasta do cliente, e prepara a mensagem ao cliente
> e a carta ao contador anterior (com o termo do SOC-32). O envio é com o ok da
> contadora.
>
> **Acessos, nunca senha.** Onde o POP diz "senha" ou "procuração", a IA
> registra só se o acesso da contadora já existe. Senha, código de acesso e
> certificado não passam pela IA nem por mensagem: na Receita Federal o acesso
> é a autorização do titular (SOC-18, IN RFB 2.320/2026, `comum:RFB-28`); nos
> outros portais, o cliente cadastra a contadora como usuária ou combina com
> ela pelo canal do escritório.
>
> Regras da virada (Res. CFC 1.590/2020, `contabil:ctb-024`): a contabilidade
> anterior comunica os fatos ao novo responsável (art. 8º), devolve livros,
> documentos e arquivos na forma e no prazo do distrato (art. 9º) e responde
> pelas obrigações acessórias das competências do contrato dela (art. 10). O
> vínculo do contador na Receita Federal aparece no serviço "Meus Clientes"
> (`societario:RFB-12`), que a contadora consulta.
>
> Atualização (10/12/2026): DIRF extinta para fatos de 2025 em diante (IN RFB
> 2.181/2024, `comum:FED-70`); FGTS pelo FGTS Digital desde a competência
> 03/2024, com GFIP e Conectividade Social só para competências anteriores
> (`dp:dp-028`). Lucros apurados até 2025 com distribuição aprovada até
> 31/12/2025 e pagos nos termos do ato ficam fora da retenção de 10% (Lei
> 15.270/2025, `comum:dp-013`); o STF estendeu esse prazo a 31/01/2026 em
> liminar ainda sem referendo confirmado (`comum:FED-58`): a contadora decide.

## 1. Departamento Pessoal

| Item do POP | Situação | Observação |
|---|---|---|
| Acesso no Conectividade Social | | só para competências até 02/2024; acesso da contadora, sem senha por mensagem |
| Acesso no FGTS Digital | | acesso da contadora (procuração no próprio FGTS Digital ou autorização da Receita, conferir no manual `dp:dp-027`) |
| Acesso no eSocial | | autorização de acesso (SOC-18) |
| Acesso no e-CAC | | autorização de acesso (SOC-18) |
| Acesso no Empregador Web | | acesso da contadora; sem senha por mensagem |
| Última DIRF enviada | | só até o ano-calendário 2024 (entregue em 2025) |
| Última RAIS enviada | | |
| Recibos do eSocial, da EFD-Reinf e da DCTFWeb dos últimos 12 meses | | substituem a DIRF desde 2025 |
| Guias do FGTS Digital dos últimos 12 meses | | GFIP só até a competência 02/2024 |
| Relatório de médias (dois anos dos empregados ativos) | | |
| Folhas dos últimos 12 meses, com cálculos e valores pagos | | |
| Fichas de registro | | |
| Rescisões calculadas e pagas | | |
| Programação de férias com períodos aquisitivos e férias gozadas | | |
| Evolução de cargos e salários | | |

## 2. Departamento Fiscal

| Item do POP | Situação | Observação |
|---|---|---|
| Acesso ao portal do Simples Nacional | | a contadora acessa; código de acesso não passa pela IA |
| Inscrição municipal (CCM) | | |
| Acesso ao site da prefeitura | | acesso da contadora; sem senha por mensagem |
| Acesso ao Posto Fiscal Eletrônico | | acesso da contadora; sem senha por mensagem |

## 3. Departamento Contábil

| Item do POP | Situação | Observação |
|---|---|---|
| Balanço patrimonial até a última escrituração | | |
| Balancete até a última escrituração | | |
| Livro razão até a última escrituração | | |
| Livro diário até a última escrituração | | |
| DRE | | |
| Ata de aprovação dos lucros até 2025 (data até 31/12/2025), cronograma de pagamento e saldo a pagar | | passa à ac-contabil para o controle da retenção de 10% (Lei 15.270/2025) |

## 4. Legalização

| Item do POP | Situação | Observação |
|---|---|---|
| Certidão de inteiro teor ou atos constitutivos (contrato social, CCMEI, requerimento do empresário) | | |
| RG e CPF dos sócios | | |

## Certificado A1

Se a empresa tem certificado A1, ele fica com o cliente e com a contadora,
pelo canal seguro do escritório. A IA não recebe, não lê e não guarda
certificado.

## Mensagem ao cliente (o que falta)

```
{{nome_contato}}, para a transferência da contabilidade da {{razao_social}}
ainda faltam: {{lista_faltando}}. Pode pedir à {{contador_anterior}}? Se
preferir, nós mandamos o pedido junto com o termo de transferência. Não mande
senha por mensagem: a gente combina os acessos com você.
```

## Carta ao contador anterior

```
Prezados, a {{razao_social}} (CNPJ {{cnpj}}) transferiu a sua contabilidade
para {{nome_escritorio}} a partir de {{data_inicio}}, conforme o termo anexo.
Pedimos, por gentileza, os documentos da lista anexa e a comunicação de
qualquer fato que devamos conhecer. Obrigada.
```

Prazo: o POP fala em cerca de 30 dias como prazo médio de entrega (prática do
escritório, não prazo legal); o prazo de devolução é o do distrato com a
contabilidade anterior (Res. CFC 1.590/2020, art. 9º).
