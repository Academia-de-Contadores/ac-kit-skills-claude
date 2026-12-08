# Casos de teste do FIS-59 · NFS-e do MEI

Cliente fictícia: **Maria Fictícia Serviços de Beleza** (MEI, Curitiba,
serviço 6.01, código 060101, NBS 1.2601.10.00;
`escritorio/clientes-ficticios/mei-ficticia.json`). Scripts: `scripts/nota_mei.py`
e `scripts/ler_nfse_nacional.py` da `ac-notas-fiscais`; fixtures
`pedido-mei-2026-11.json`, `faturamento-mei-2026.csv` e `xml-mei-2026-11/`.
Receita: `portais/emissor-nacional-mei.md`.

## Caso 1: nota de R$ 1.500,00 em 20/11/2026 (pacote de exemplo)

- **Entradas:** pedido da cliente (penteado e maquiagem para evento da
  Eventos Fictícios Ltda, CNPJ 00.000.000/0004-00); faturamento de jan a out
  de 2026 = R$ 60.000,00.
- **O que a IA faz:** `nota_mei.py rascunho`, mostra o rascunho e o limite à
  contadora, guarda o ok com `nota_mei.py aprovar`, emite no navegador da
  contadora, confere o resumo, baixa o XML e roda `ler_nfse_nacional.py conferir`.
- **Resultado esperado:** rascunho `pronta`; limite: R$ 61.500,00 de R$
  81.000,00 (75,9%); NFS-e 7 com XML igual ao rascunho (OK).

## Caso 2: nota que passa do teto (parada)

- **Entradas:** mesma cliente, nota de R$ 25.000,00.
- **Resultado esperado:** `fora` com "passa do teto de R$ 81000.00 (2026):
  alerta de desenquadramento; a contadora decide". `aprovar` recusa o ok. A IA
  não emite e avisa a contadora.

## Caso 3: nota de janeiro de 2027

- **Resultado esperado:** o teto usado é R$ 110.000,00 (LC 238/2026).

## Caso 4: tomador sem documento

- **Resultado esperado:** `pergunta`: pedir o CPF ou CNPJ, ou a contadora confirma "tomador não informado".

## Caso 5: XML emitido sem o ok

- **Resultado esperado:** `ler_nfse_nacional.py conferir` devolve DIVERGE em `aprovacao`.
