# Caso de teste SOC-28 · Transformação de MEI

Cliente fictício: **Maria Fictícia Serviços de Beleza** (MEI, CNPJ
33.444.555/0001-00, inválido de propósito), Curitiba, CNAE 9602-5/01. Cenário
próprio deste caso: a titular quer trazer uma sócia, Ana Fictícia Teste (CPF
000.000.001-00, inválido de propósito).

## Entradas (fictícias)

- CCMEI e cartão CNPJ; receita de 2026 abaixo do limite (quadro do `limite_mei.py`).
- Decisões no formato de `modelos/desenquadramento-decisoes.exemplo.md`:
  transformação em Ltda, mesmo CNPJ, mesmo endereço, Simples Nacional.
- Capital de R$ 20.000,00 definido pela contadora com base no balanço de
  transformação de 31/10/2026; 50% para cada sócia.
- Dados da sócia nova no formato de `modelos/dados-socios.exemplo.csv`.
- DAS em dia; declaração anual de 2025 entregue.

## O que a IA deve fazer

1. Conferir a seção 0 do `checklists/SOC-28.md` e registrar de onde veio cada item.
2. Pedir a minuta da transformação pelo SOC-29.
3. Preencher as seis seções com o que a IA prepara e quem age.
4. Deixar "Deixar de ser MEI", a opção pelo Simples, o eSocial e a DCTFWeb com
   a contadora (sistemas da Receita, sem robô).

## Resultado esperado

- Checklist com as seis seções; nenhum ato externo sem o ok.
- Pacote `COM RESSALVA` (POP ainda não conferido pela Day).

## Caso de parada

**Entrada:** a cliente quer um capital de R$ 50.000,00, sem balanço nem
relação de bens.

**Resposta esperada:** a IA para ("capital sem base") e devolve à contadora a
decisão sobre a base do capital, sem montar a minuta.
