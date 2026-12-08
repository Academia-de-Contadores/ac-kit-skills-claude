# Casos de teste do FIS-55 · Listagem mensal de notas a emitir

Cliente fictício: **Tech Fictícia Ltda** (Simples, Curitiba, emite NFS-e;
`escritorio/clientes-ficticios/tech-ficticia.json`). Tomadores com CNPJ e CPF
de dígito inválido de propósito. Script: `scripts/listagem_notas.py` da
`ac-notas-fiscais`; fixture `evaluations/fixtures/listagem-2026-11.csv` dela.

## Caso 1: listagem com pendências (pacote de exemplo)

- **Entradas:** listagem de 11/2026 com 5 linhas e TOTAL R$ 10.000,00; linha 4
  sem CNPJ (Padaria Nova Fictícia); linha 5 repete a linha 2 (mesmo CNPJ e
  valor) e está com "QUER NOTA?" em branco; linha 3 com "não".
- **O que a IA faz:** `listagem_notas.py conferir --planilha listagem.csv
  --competencia 2026-11 --cliente "Tech Fictícia Ltda" --servico suporte-ti
  --saida conferencia.json --pedido pedido.json`.
- **Resultado esperado:** linhas 1 e 2 `ok`, linha 3 `sem_nota`, linha 4
  `incompleta` (falta CPF ou CNPJ), linha 5 `pergunta` (duplicada e sem
  resposta). Soma R$ 10.000,00 = TOTAL. `pedido.json` só com L1 e L2, que o
  `montar_lote.py` do FIS-63 aceita como `pronta`. Mensagem ao cliente pedindo
  o CNPJ da padaria e a confirmação da linha 5. Sai 1 (há pendência).

## Caso 2: total que não bate (parada)

- **Entradas:** a mesma listagem, com o cliente dizendo "o total é R$ 9.500,00".
- **O que a IA faz:** roda com `--total-informado 9500,00`.
- **Resultado esperado:** `confere: false` e pendência "total da planilha R$
  9.500,00 não bate com a soma das linhas R$ 10.000,00". **Pare:** não mandar
  nada para o FIS-63 até o cliente explicar a diferença.

## Caso 3: listagem limpa

- **Entradas:** planilha salva com ponto e vírgula e "R$ 1.234,56".
- **Resultado esperado:** valor lido como 1234.56, linha `ok`, `pode_seguir_para_emissao: true`.

## Caso 4: mais de 28 linhas

- **Resultado esperado:** aviso "a planilha foi estendida"; a conferência segue normal.

## Caso 5: cliente MEI (parada)

- **Entradas:** listagem da MEI Fictícia.
- **Resultado esperado:** a IA não manda para o FIS-63: a nota do MEI segue o FIS-59 (`nota_mei.py`).
