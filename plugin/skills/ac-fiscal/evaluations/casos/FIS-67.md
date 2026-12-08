# Casos de teste do FIS-67 · CRF do FGTS

Receita: `portais/fis-67-crf-fgts.md` da ac-portais-governo. Script:
`scripts/controle_certidoes.py` da ac-fiscal. Modelo: `modelos/pedido-certidao.exemplo.csv`.

## Caso 1: empresa regular, certidão para licitação (pacote de exemplo)

- **Cliente:** Comércio Fictício de Utilidades Ltda (tem empregados).
- **Entradas:** CNPJ, motivo licitação, precisa valer em 10/12/2026.
- **O que a IA faz:** preenche a consulta, a contadora resolve o captcha, a IA
  salva o CRF e registra número e validade.
- **Resultado esperado:** situação ok; validade 29/12/2026 cobre a data de uso.

## Caso 2: validade vence antes do uso

- **Entradas:** a certidão precisa valer em 15/01/2027.
- **Resultado esperado:** pendência "vence antes da data de uso": emitir de novo mais perto da data.

## Caso 3: empresa irregular (parada)

- **Resultado esperado:** `controle_certidoes.py --resultado irregular` dá
  pendência; a IA avisa a contadora e o DP antes de qualquer envio.
