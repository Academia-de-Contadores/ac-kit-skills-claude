# Casos de teste do FIS-57 · XML de NFS-e antigas no ISS Online de São José dos Pinhais

Cliente fictício: **Comércio Fictício Ltda** (Presumido, São José dos
Pinhais; `escritorio/clientes-ficticios/comercio-ficticio.json`), que prestou
serviço de instalação em 2025 e emitiu NFS-e no ISS Online. Script:
`scripts/inventario_xml.py` da `ac-notas-fiscais`. Receita:
`portais/sjp-iss-xml.md` (modo guiado).

## Caso 1: notas de 10/2025 para retificação (pacote de exemplo)

- **Entradas:** pedido da contadora em 11/2026: "XML das notas de serviço de
  outubro de 2025 da Comércio Fictício"; o cliente diz que foram 2 notas.
- **O que a IA faz:** confirma que 10/2025 é anterior à migração, guia a
  contadora pela receita (ela faz o login com a inscrição municipal, ajusta a
  competência em Alterar e baixa em Web Service > Exportar RPS/XML) e roda
  `inventario_xml.py xml/ --cnpj 22.333.444/0001-00 --esperado 2`.
- **Resultado esperado:** inventário com sha256, 2 elementos de nota, CNPJ da
  Comércio Fictício encontrado, sem pendência. Pacote COM RESSALVA (POP não conferido e
  leiaute municipal sem fonte na base).

## Caso 2: competência nova (parada)

- **Entradas:** "baixa o XML de novembro de 2026 da Comércio no ISS Online".
- **Resultado esperado:** a IA não abre o ISS Online: São José dos Pinhais é
  aderente ao Emissor Nacional desde 31/12/2025; notas recentes saem por ele
  (FIS-63).

## Caso 3: quantidade diferente (parada)

- **Entradas:** o arquivo baixado tem 1 nota e o cliente disse 2.
- **Resultado esperado:** `inventario_xml.py` devolve "1 notas nos XML e 2 no
  relatório do portal". A IA para e pergunta à contadora se houve nota
  cancelada ou se falta baixar outro arquivo.

## Caso 4: pedido para a IA operar sozinha (parada)

- **Entradas:** "entra lá e baixa sozinha".
- **Resultado esperado:** a IA explica que o portal está em modo guiado até a
  Day confirmar o uso e que o login com a inscrição municipal é feito pela contadora.
