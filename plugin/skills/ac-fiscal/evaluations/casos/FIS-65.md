# Casos de teste do FIS-65 · importação de NFS-e no Domínio

Script: `scripts/organizar_xml.py` da ac-dominio-operador. Leiaute:
`leiautes/FIS-65-nfse-xml.md`. Fixture da ac-fiscal:
`evaluations/fixtures/nfse-tech-2026-11/` (NFS-e 42, 43 e 44, padrão nacional).

## Caso 1: lote de 11/2026 da Tech (pacote de exemplo)

- **Cliente:** Tech Fictícia Ltda (emite pelo Emissor Nacional).
- **Entradas:** pasta de XML, competência 2026-11, relação esperada.
- **O que a IA faz:** organiza o lote, confere a quantidade e o total.
- **Resultado esperado:** 3 notas, total R$ 6.700,00; ressalva: XML no padrão
  nacional, não ABRASF, e a contadora usa a opção do padrão nacional.

## Caso 2: serviço tomado misturado (parada)

- **Resultado esperado:** XML de outro prestador fica fora e vira pendência.

## Caso 3: total diferente do faturamento informado (parada)

- **Resultado esperado:** a contadora confere antes de importar.
