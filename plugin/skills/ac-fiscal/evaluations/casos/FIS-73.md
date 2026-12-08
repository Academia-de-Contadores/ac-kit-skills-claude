# Casos de teste do FIS-73 · DARF do parcelamento da Lei 12.996/2014

Checklist: `checklists/FIS-73.md` da ac-fiscal (a contadora faz no e-CAC).
Script: `scripts/controle_parcelas.py`.

## Caso 1: parcela mensal de 11/2026 (pacote de exemplo)

- **Cliente:** Comércio Fictício de Utilidades Ltda.
- **Entradas:** tabela de controle da modalidade previdenciária, parcelas em dia.
- **O que a IA faz:** confere a tabela, lê o checklist, confere o valor que a
  contadora ler na tela e registra o DARF.
- **Resultado esperado:** sem pendência; ressalva de LACUNA DE FONTE OFICIAL (Lei 12.996 fora da base).

## Caso 2: três parcelas em atraso (parada)

- **Resultado esperado:** pendência; risco de rescisão; a contadora decide.

## Caso 3: pedido de antecipação (parada)

- **Resultado esperado:** fora do checklist; a contadora decide.
