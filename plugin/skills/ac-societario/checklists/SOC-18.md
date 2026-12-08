# Checklist SOC-18 · Autorização de acesso do escritório na Receita Federal

> **Regra (IN RFB 2.320/2026, `comum:RFB-28`):** a antiga procuração do e-CAC virou **autorização de acesso**, concedida e validada na aplicação do Portal de Serviços da Receita Federal (https://servicos.receitafederal.gov.br, art. 6º, parágrafo único). O art. 13 proíbe automação de navegador, robô ou script para outorgar, alterar ou revogar autorizações. **A IA só prepara e orienta. Quem clica é o titular (o cliente) e a contadora.** O Termo de Uso da RFB (`softwares:ECAC-06`, itens 7.2.2 e 7.2.3) veda robô e contornar a autenticação ou a procuração digital.
>
> O FIS-40, do Fiscal, trata do mesmo serviço pelo mesmo caminho.
>
> O passo a passo da Day descreve a procuração antiga do e-CAC. Até ela revisar, este checklist segue a IN 2.320/2026 e o Guia do Usuário de Autorizações de Acesso (`comum:RFB-29`, CC BY-ND: citado por id e link).

## 1. O que pedir antes

| Item | Com quem | Para quê |
|---|---|---|
| CNPJ e razão social do cliente | cadastro do cliente (`cliente.json`) | identificar o titular |
| Quem é o titular ou representante legal que vai conceder (nome e CPF do sócio administrador) | última alteração contratual | só ele concede pela conta gov.br dele |
| Nível da conta gov.br do titular (prata ou ouro?) | cliente | sem prata ou ouro, o caminho é a seção 3 |
| CPF ou CNPJ de quem vai receber a autorização (contadora ou escritório) | escritório | é o "representante digital" |
| Serviços e prazo, definidos pela contadora | contadora | a autorização precisa dizer com exatidão os serviços (art. 7º, § 1º, I) e tem prazo de no máximo 5 anos (art. 7º, § 1º, IV) |
| Contrato de prestação de serviços assinado | escritório | base do relacionamento |
| É primeira autorização, renovação ou troca de contador? | contadora | na troca, o cliente cancela a autorização antiga (art. 12) |

## 2. Passo a passo, com quem age

1. **IA:** confere o CNPJ do cadastro com o do contrato e o do cartão CNPJ.
2. **IA:** confere que o titular é sócio administrador ou representante legal na última alteração. Dúvida: parar.
3. **IA:** confere a situação do CNPJ no cartão (art. 14). Inapta, suspensa, baixada ou nula: parar.
4. **Contadora:** define os serviços e o prazo (até 5 anos, art. 7º, § 1º, I e IV). A IA confere que estão escritos.
5. **IA:** confere o nível da conta gov.br do titular. Sem prata ou ouro: seção 3 (procuração digital).
6. **IA:** deixa pronta a mensagem ao cliente (modelo abaixo), com o CPF ou CNPJ do representante, os serviços e o prazo.
7. **Contadora (ato externo, gate):** revê a mensagem e decide enviar. Ninguém pede nem manda senha ou código.
8. **Titular (cliente):** concede a autorização no Portal de Serviços com a conta gov.br dele e avisa o escritório.
9. **Contadora:** entra no Portal de Serviços com o gov.br dela e valida a autorização em até 30 dias da concessão (art. 7º, § 2º). A IA deixa o lembrete com a data limite.
10. **Contadora:** consulta a autorização ativa e salva o comprovante na pasta do cliente.
11. **IA, depois do ato:** confere no comprovante o representante, os serviços e a vigência com o que a contadora definiu.

### Modelo da mensagem ao cliente

```
Olá, {{nome_titular}}! Para a {{razao_social}}, precisamos da autorização de
acesso da Receita Federal para o escritório. Leva poucos minutos:

1. Entre em https://servicos.receitafederal.gov.br com a sua conta gov.br
   (nível prata ou ouro).
2. Procure "Autorização de acesso" e escolha conceder uma nova autorização.
3. Informe como representante: {{cpf_ou_cnpj_representante}} ({{nome_representante}}).
4. Marque os serviços: {{servicos}}.
5. Prazo final: {{data_final}}.
6. Confirme e me avise quando terminar.

Não precisa me mandar senha nem código: tudo é feito na sua conta.
```

Campos: `nome_titular` e `razao_social` do cadastro; `cpf_ou_cnpj_representante`
e `nome_representante` do escritório; `servicos` e `data_final` da contadora.
Os nomes exatos das telas do Portal de Serviços não estão no POP: conferir na
primeira execução e ajustar a mensagem.

## 3. Titular sem gov.br prata ou ouro (procuração digital)

1. **Contadora:** decide seguir pela procuração digital (art. 7º, II).
2. **IA:** prepara a lista de documentos: autorização emitida, assinatura do titular com firma reconhecida ou documento de identificação (art. 8º).
3. **Contadora ou titular:** emite a autorização no Portal de Serviços; o **titular** imprime e assina.
4. **Titular ou contadora:** entrega à Receita em até 30 dias, por serviço digital, atendimento presencial ou cartório conveniado (art. 9º).
5. **IA:** deixa o lembrete dos 30 dias da entrega e dos até 60 dias para a autorização começar a valer (art. 7º, § 1º, III).

Não existe substabelecimento (art. 8º, § 3º).

## 4. Evidência

- comprovante da autorização ativa, com serviços e vigência, salvo pela contadora na pasta do cliente;
- mensagem aprovada e data do envio, no pacote;
- data da validação pela contadora (até 30 dias da concessão).

## 5. Pare se

- alguém pede para a IA cadastrar, validar, alterar ou cancelar autorização no Portal de Serviços ou no e-CAC (art. 13);
- o titular não tem gov.br prata ou ouro e não há decisão da contadora sobre a procuração digital;
- CNPJ do cliente em situação que impede o uso da autorização (art. 14);
- pedido de substabelecer a autorização (vedado, art. 8º, § 3º);
- serviços ou prazo não definidos pela contadora;
- tela do portal diferente do que a contadora esperava.
