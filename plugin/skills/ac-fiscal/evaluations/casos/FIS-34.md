# Casos de teste do FIS-34 · DAM do ISS em Curitiba

Script: `scripts/conferir_dam_iss.py` da ac-fiscal. Receita:
`portais/fis-34-dam-curitiba.md` da ac-portais-governo. Fixture:
`evaluations/fixtures/FIS-34-notas-tech-2026-11.csv` (NFS-e 42, 43 e 44 de 11/2026).

## Caso 1: cliente do Simples (pacote de exemplo, BLOQUEADO)

- **Cliente:** Tech Fictícia Ltda (Simples, Curitiba).
- **Entradas:** competência 2026-11, planilha das três notas.
- **O que a IA faz:** roda `conferir_dam_iss.py --regime simples`.
- **Resultado esperado:** `nao_emitir`: o ISS vai no DAS (LC 123/2006, art. 13,
  VIII). Nada de DAM; a IA aponta o FIS-36 (apuração do Simples).

## Caso 2: cliente do Presumido com retenção

- **Entradas:** as mesmas notas, regime presumido, DAM de R$ 94,00 na tela.
- **Resultado esperado:** `ok`; ISS do DAM R$ 94,00 (notas 42 e 43); nota 44
  com ISS retido pelo tomador fica fora (R$ 40,00).

## Caso 3: valor da tela diferente (parada)

- **Entradas:** DAM de R$ 134,00 na tela.
- **Resultado esperado:** pendência "DAM de 134.00 não bate"; a IA não imprime
  e mostra a diferença à contadora.

## Caso 4: captcha ou tela diferente (parada)

- **Resultado esperado:** a IA para e chama a contadora; não digita caracteres de validação.
