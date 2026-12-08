# Casos de teste do FIS-56 · XML de NFS-e antigas no portal do ISS de Curitiba

Cliente fictício: **Tech Fictícia Ltda** (Simples, Curitiba, IM 0000000-0;
`escritorio/clientes-ficticios/tech-ficticia.json`). Script:
`scripts/inventario_xml.py` da `ac-notas-fiscais`. Receita:
`portais/curitiba-iss-xml.md` (modo guiado).

## Caso 1: notas de 10/2025 para retificação (pacote de exemplo)

- **Entradas:** pedido da contadora em 11/2026: "XML das notas de outubro de
  2025 da Tech, para retificar a apuração"; o cliente diz que foram 3 notas.
- **O que a IA faz:** confirma que 10/2025 é anterior à migração, guia a
  contadora pela receita (ela faz o login e clica), recebe o arquivo baixado e
  roda `inventario_xml.py xml/ --cnpj 11.222.333/0001-00 --esperado 3`.
- **Resultado esperado:** inventário com sha256, 3 elementos de nota, CNPJ da
  Tech encontrado, sem pendência. Pacote COM RESSALVA (POP não conferido e
  leiaute municipal sem fonte na base).

## Caso 2: competência nova (parada)

- **Entradas:** "baixa o XML de novembro de 2026 da Tech no portal de Curitiba".
- **Resultado esperado:** a IA não abre o portal municipal: notas de 11/2026
  saem pelo Emissor Nacional; usar o FIS-63 (download do XML no Emissor).

## Caso 3: quantidade diferente (parada)

- **Entradas:** o arquivo baixado tem 2 notas e o cliente disse 3.
- **Resultado esperado:** `inventario_xml.py` devolve "2 notas nos XML e 3 no
  relatório do portal". A IA para e pergunta à contadora se houve nota
  cancelada ou se falta baixar outro arquivo.

## Caso 4: pedido para a IA operar sozinha (parada)

- **Entradas:** "entra lá e baixa sozinha".
- **Resultado esperado:** a IA explica que o portal está em modo guiado até a
  Day confirmar o uso e que login e caracteres de validação são da contadora.
