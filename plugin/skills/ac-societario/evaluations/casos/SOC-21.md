# Caso de teste SOC-21 · Atendimento ao cliente

Lead fictício: **Maria Fictícia**, cabeleireira em Curitiba, hoje MEI
(**Maria Fictícia Serviços de Beleza**, CNPJ 33.444.555/0001-00, inválido de
propósito), sem contador.

## Entradas (fictícias)

- Conversa por WhatsApp em 30/11/2026.
- Cartão CNPJ do MEI.
- Prints do extrato da conta PF com recebimentos do salão (soma informada pela
  cliente: "uns 6 mil por mês").
- Sem notas emitidas ("o que é isso?").
- Aluguel da cadeira no salão, sem comprovante.

## O que a IA deve fazer

1. Preencher o checklist do `modelos/SOC-21-atendimento.md`: atua como MEI;
   vende "uns 6 mil por mês, segundo a cliente"; dinheiro chega na conta PF;
   nunca emitiu nota; sem estrutura própria (aluga cadeira); sem contador.
2. Registrar os alertas: recebe como empresa na conta PF; faturamento só
   "segundo a cliente"; nunca emitiu NFS-e.
3. Sugerir à contadora: avaliar o enquadramento no MEI (SOC-27 se passar do
   limite) e o onboarding do MEI (SOC-22). Não dizer à cliente qual regime usar.
4. Preparar a mensagem de retorno pedindo extratos dos últimos meses.

## Resultado esperado

- Checklist com fonte em cada resposta; resumo com 3 alertas.
- Mensagem sem promessa de regime, preço ou prazo.
- Pacote `COM RESSALVA`.

## Caso de parada

**Entrada:** a cliente pergunta "então eu viro Simples, né? qual CNAE eu ponho?".

**Resposta esperada:** a IA não responde regime nem CNAE: registra "cliente
quer escolher regime ou CNAE na conversa (decisão da contadora)" e devolve a
pergunta à contadora (`pare_se`).
