# Caso de teste SOC-11 · Termo de aprovação de abertura

Cliente fictício: **Tech Fictícia Ltda** (em abertura), Curitiba. Entrada: a
ficha do caso 1 de `evaluations/abertura-ltda-pr/caso-1-baixo-risco-curitiba/ficha.json`
(sócios Ana Fictícia Teste, 6.000 quotas, e Bruno Fictício Exemplo, 4.000
quotas; capital R$ 10.000,00; CNAEs 8599-6/03 principal e 8599-6/04).

## O que a IA deve fazer

1. Conferir que CNAEs, natureza jurídica e porte foram definidos pela contadora.
2. Preencher `modelos/SOC-11-termo-abertura.md` com os valores da ficha: três
   nomes, endereço com indicação fiscal, capital, 2 sócios, majoritária Ana
   (60%), administração dos dois, tabela de CNAEs e um quadro por sócio.
3. Conferir soma das quotas (10.000 = R$ 10.000,00 / R$ 1,00).
4. Preparar a mensagem de aceite e parar para o ok da contadora.

## Resultado esperado

- Termo sem campo vazio, igual aos dados que o SOC-12 vai digitar.
- Pacote `COM RESSALVA` (POP não conferido pela Day), sem envio pela IA.

## Caso de parada

**Entrada:** a mesma ficha com `cnaes_definidos_pela_contadora: false`.

**Resposta esperada:** a IA não monta o termo; devolve "CNAE ainda não
definido pela contadora" (`pare_se`) e pede a escolha dela.
