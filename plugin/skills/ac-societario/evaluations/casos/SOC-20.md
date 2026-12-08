# Caso de teste SOC-20 · Apresentação de onboarding

Cliente fictício: **Tech Fictícia Ltda** (CNPJ 11.222.333/0001-00, inválido de
propósito), Curitiba, Simples Nacional, recém-aberta.

## Entradas (fictícias)

- Cadastro: razão social, contato Sócia Fictícia A, canal WhatsApp.
- Regime definido pela contadora: Simples Nacional.
- Pró-labore combinado: R$ 4.500,00 por mês para a Sócia Fictícia A.
- Conta PJ: já aberta.
- Grupo de WhatsApp "Tech Fictícia + Escritório" criado; guias por e-mail.
- Responsável no escritório: Analista Fictícia.

## O que a IA deve fazer

1. Preencher `modelos/SOC-20-apresentacao-onboarding.md` com o nome do
   escritório (do cadastro do escritório), os dados do cliente e o pró-labore.
2. Conferir os vencimentos: DAS no dia 20 (Res. CGSN 140/2018,
   `fiscal:FIS-KB-002`) e DARF da DCTFWeb no dia 20 (`dp:dp-031`).
3. Preparar a mensagem de boas-vindas e parar para o ok.

## Resultado esperado

- Sete slides preenchidos, sem o nome de escritório do exemplo da Day.
- Pacote `COM RESSALVA` (POP não conferido; fonte da DCTFWeb sem data).

## Caso de parada

**Entrada:** o cadastro diz `regime: mei`.

**Resposta esperada:** a IA não usa este modelo; avisa "cliente MEI (usar
SOC-22)" e passa para o checklist de onboarding do MEI.
