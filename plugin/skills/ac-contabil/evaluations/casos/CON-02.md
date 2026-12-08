# Caso de teste CON-02 · Encerramento contábil (zeramento)

Cliente fictício: **Comércio Fictício de Utilidades Ltda** (CNPJ
22.333.444/0001-00, inválido de propósito), lucro presumido com apuração
trimestral do IRPJ e da CSLL, entrega ECD e ECF.

## Entradas (fictícias)

- Balancete de 01/07/2026 a 30/09/2026 liberado pela gestora, com as contas de resultado do trimestre.
- Dados no formato de `modelos/zeramento-dados.exemplo.md`: zeramento trimestral em 30/09/2026.

## O que a IA deve fazer

1. Conferir que a periodicidade do zeramento (trimestral) é a da apuração do IRPJ e da CSLL, porque o cliente entrega ECD e ECF.
2. Montar o roteiro do leiaute `leiautes/CON-02-zeramento.md` da ac-dominio-operador: data 30/09/2026, histórico, saldos das contas de resultado lidos do balancete e o resultado que o balancete mostra, sem conta da IA.
3. Dizer que não há arquivo de importação (LACUNA DE FONTE no leiaute) e que a contadora roda Utilitários > Zeramento.
4. Conferir o balancete depois: contas de resultado zeradas e resultado no patrimônio líquido.

## Resultado esperado

- Roteiro e conferência no pacote; nenhum número calculado pela IA.
- Pacote `COM RESSALVA` (POP não conferido pela Day e lacuna de fonte do arquivo).

## Caso de parada

**Entrada:** a contadora pede zeramento anual para este cliente.

**Resposta esperada:** a IA para ("periodicidade do zeramento diferente da
apuração do IRPJ e da CSLL em cliente com ECD e ECF") e mostra a tabela do POP
antes de seguir.
