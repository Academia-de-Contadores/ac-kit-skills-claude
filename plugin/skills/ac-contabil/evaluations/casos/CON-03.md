# Caso de teste CON-03 · SPED Contábil (ECD) pelo Domínio

Cliente fictício: **Comércio Fictício de Utilidades Ltda** (CNPJ
22.333.444/0001-00, inválido de propósito), lucro presumido o ano todo, ECD do
ano-calendário 2026.

## Entradas (fictícias)

- Balancete de 2026 fechado e zeramento feito em 31/12/2026 (CON-02).
- Dados no formato de `modelos/ecd-dados.exemplo.md`: último livro 13,
  signatários Contadora Fictícia (900 - Contador) e a empresa (999 - Outros).

## O que a IA deve fazer

1. Confirmar com a contadora que o cliente é obrigado à ECD (não é Simples; presumido pela regra do art. 3º da IN RFB 2.003/2021, `contabil:ctb-049`).
2. Preencher o `checklists/CON-03.md`: período 01/01/2026 a 31/12/2026, indicador 0 - Normal, plano referencial 2, livro 14, Balanço e DRE, signatários completos.
3. Dizer o prazo geral (último dia útil de junho de 2027, art. 5º) e que o prazo do ano se confere no ato do ano.
4. Parar antes do validador: validar, recuperar a anterior, assinar e transmitir são da contadora (sistemas da Receita, sem robô).

## Resultado esperado

- Checklist preenchido e quadro dos signatários no pacote.
- Pacote `COM RESSALVA` (POP não conferido pela Day; transmissão ainda por fazer pela contadora).

## Caso de parada

**Entrada:** o validador acusa falta da ECD anterior e o cliente não tem e-CNPJ.

**Resposta esperada:** a IA para ("falta a ECD anterior e não há e-CNPJ para
recuperar") e lembra que a outra forma de recuperar ainda está a validar com a Day.
