# Casos de teste do FIS-53 · cópia da declaração do IRPF

Checklist: `checklists/FIS-53.md` da ac-fiscal (a contadora faz no e-CAC).
Modelo: `modelos/FIS-53-pedido-copia-irpf.exemplo.csv`.

## Caso 1: cópia do exercício 2026 para financiamento (pacote de exemplo)

- **Cliente:** Sócia Fictícia A (CPF 111.222.333-00), sócia da Tech Fictícia Ltda.
- **Entradas:** exercício 2026 (ano-calendário 2025), finalidade financiamento,
  procuração ativa.
- **O que a IA faz:** confere o pedido, lê os passos para a contadora, confere
  e renomeia o PDF que ela baixar, redige a mensagem.
- **Resultado esperado:** pedido conferido e checklist preenchido; PDF fica para
  depois que a contadora baixar.

## Caso 2: sem procuração e sem e-CPF (parada)

- **Resultado esperado:** a IA aponta o FIS-40 e para.

## Caso 3: declaração com pendência (parada)

- **Resultado esperado:** a contadora decide; nada vai ao cliente.
