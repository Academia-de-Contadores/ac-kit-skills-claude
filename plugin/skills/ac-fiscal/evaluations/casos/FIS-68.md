# Casos de teste do FIS-68 · certidão de débitos federais

Checklist: `checklists/FIS-68.md` da ac-fiscal (a contadora emite). Script:
`scripts/controle_certidoes.py`.

## Caso 1: certidão negativa para financiamento (pacote de exemplo)

- **Cliente:** Tech Fictícia Ltda.
- **Entradas:** CNPJ, motivo financiamento, precisa valer em 15/12/2026.
- **O que a IA faz:** lê o checklist para a contadora, lê a certidão que ela
  salvou e registra código de controle e validade.
- **Resultado esperado:** situação ok; validade de 29/05/2027 cobre o uso.

## Caso 2: informações insuficientes (parada)

- **Resultado esperado:** registro `insuficiente` com pendência; a contadora
  consulta as pendências no e-CAC.

## Caso 3: positiva com efeito de negativa

- **Resultado esperado:** `pergunta`; a contadora avalia se serve.
