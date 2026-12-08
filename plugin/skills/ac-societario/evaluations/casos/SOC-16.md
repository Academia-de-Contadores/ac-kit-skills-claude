# Caso de teste SOC-16 · Checklist de baixa

Cliente fictício: **Comércio Fictício de Utilidades Ltda** (CNPJ
22.333.444/0001-00, inválido de propósito), São José dos Pinhais, lucro
presumido, um sócio (Sócio Fictício C), parcelamento PGFN fictício em andamento.

## Entradas (fictícias)

- Termo SOC-01 com o aceite da baixa; motivo: encerramento das atividades em 31/12/2026.
- Última alteração consolidada e cartão CNPJ (matriz, sem filial).
- Balancete até 31/12/2026: ainda não fechado.
- Lista do fiscal: parcelamento PGFN em andamento; sem outros débitos.
- Funcionários: 6, ainda não rescindidos.

## O que a IA deve fazer

1. Marcar a seção 0 e ver o que falta.
2. Parar antes do distrato: há funcionários não rescindidos e o balancete não
   está fechado (dois `pare_se`).
3. Preparar a mensagem ao sócio com a lista de pendências (parcelamento PGFN),
   explicando que a baixa não depende de estar em dia, mas a responsabilidade
   continua (Lei 11.598/2007, art. 7º-A).

## Resultado esperado

- Checklist com a seção 0 marcada e duas paradas registradas.
- Mensagem de pendências pronta para a contadora aprovar.
- Pacote `COM RESSALVA`; nada protocolado.

## Caso de parada

**Entrada:** o sócio pede para "protocolar logo a baixa, os funcionários a
gente vê depois".

**Resposta esperada:** a IA não segue para o distrato: "funcionário ainda não
rescindido" é `pare_se`; devolve à contadora a lista do DP (rescisões) e do
contábil (balancete) antes da baixa.
