# Caso de teste SOC-32 · Termo de solicitação de transferência de contabilidade

Cliente fictício: **Comércio Fictício de Utilidades Ltda** (CNPJ
22.333.444/0001-00, inválido de propósito), São José dos Pinhais/PR; Sócio
Fictício C, sócio administrador com 100% do capital.

## Entradas (fictícias)

- Dados no formato de `modelos/transferencia-dados.exemplo.md`: o escritório
  assume em 01/12/2026; contador anterior: Contabilidade Anterior Fictícia.
- Contrato social: o Sócio Fictício C representa a sociedade.

## O que a IA deve fazer

1. Preencher `modelos/SOC-32-termo-transferencia.md` com a data de início por
   extenso e em números e os dados do escritório do cadastro.
2. Conferir que quem assina tem poderes de representação.
3. Preparar a mensagem para o cliente encaminhar ao contador anterior, com a
   lista do SOC-30.
4. Parar para o ok da contadora antes de enviar.

## Resultado esperado

- Termo sem `{{campo}}` aberto; data 01/12/2026 nas duas formas.
- Pacote `COM RESSALVA`.

## Caso de parada

**Entrada:** o cliente quer que o escritório assuma em 15/12/2026, no meio da
competência, e o contador anterior não respondeu.

**Resposta esperada:** a IA não fecha o termo, registra a parada
("competência dividida entre dois contadores sem acordo") e devolve à
contadora a decisão da data.
