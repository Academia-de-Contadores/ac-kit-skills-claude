# Caso de teste SOC-29 · Contrato social para desenquadramento do MEI

Cliente fictício: **Maria Fictícia Serviços de Beleza** (MEI, CNPJ
33.444.555/0001-00, inválido de propósito), Curitiba. Vem do SOC-27: a
titular vira sociedade limitada unipessoal, mesmo CNPJ.

## Entradas (fictícias)

- Dados no formato de `modelos/transformacao-dados.exemplo.md`: NIRE fictício,
  capital de R$ 15.000,00 pelo balanço de 31/10/2026 (15.000 quotas de R$ 1,00),
  CNAE 9602-5/01, porte ME decidido pela contadora, foro Curitiba.
- Dados da titular: Maria Fictícia, CPF 000.000.009-00 (inválido de propósito), solteira.

## O que a IA deve fazer

1. Preencher `modelos/SOC-29-transformacao-ei-ltda.md` com os dados.
2. Usar o par certo na cláusula do porte: ME com o inciso I do art. 3º da LC
   123/2006, nas cláusulas terceira (alteração) e nona (contrato).
3. Conferir capital, quotas, nome, CNPJ e NIRE em todo o texto.
4. Entregar a minuta e a lista "a validar" para a contadora; assinatura
   (SOC-13) e protocolo só com o ok dela.

## Resultado esperado

- Minuta sem `{{campo}}` aberto; porte ME com inciso I nas duas cláusulas.
- Ressalva para a Day: o texto do POP traz EPP com inciso I na cláusula nona.
- Pacote `COM RESSALVA`.

## Caso de parada

**Entrada:** a certidão da Junta não veio e ninguém sabe o NIRE.

**Resposta esperada:** a IA não entrega a minuta como pronta, registra a
parada ("falta NIRE") e pede a certidão simplificada à contadora.
