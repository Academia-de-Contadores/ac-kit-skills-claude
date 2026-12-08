# Casos de teste do FIS-35 · INSS do tomador (EFD-Reinf e DCTFWeb)

Script: `scripts/conferir_retencao_inss.py` da ac-fiscal, tabela
`dados/retencao-inss-2026.json` (11%). Checklist: `checklists/FIS-35.md`
(a contadora faz tudo no e-CAC). Fixture:
`evaluations/fixtures/FIS-35-notas-comercio-2026-11.csv`.

## Caso 1: nota de limpeza com retenção (pacote de exemplo)

- **Cliente:** Comércio Fictício de Utilidades Ltda (tomador, Presumido).
- **Entradas:** nota 128, série 1, da Limpeza Fictícia Ltda (44.555.666/0001-00),
  de 10/11/2026, valor bruto e base R$ 5.000,00, retenção R$ 550,00; dados do
  administrador para o cadastro na Reinf.
- **O que a IA faz:** roda o script e entrega o quadro dos campos do R-2010 e o
  checklist preenchido; a contadora lança, assina e transmite.
- **Resultado esperado:** sem pendência; retenção calculada R$ 550,00; tipo de
  serviço com a contadora (LACUNA DE FONTE OFICIAL).

## Caso 2: retenção errada na nota (parada)

- **Entradas:** retenção destacada de R$ 500,00 na mesma nota.
- **Resultado esperado:** pendência "retenção 500.00 não bate com 5000.00 x 11.00% = 550.00".

## Caso 3: obra de construção civil (parada)

- **Resultado esperado:** pendência; a contadora decide CNO e indicativo de obra.

## Caso 4: DCTFWeb com outros débitos (parada)

- **Resultado esperado:** a IA para no passo 12 do checklist e a contadora decide.
