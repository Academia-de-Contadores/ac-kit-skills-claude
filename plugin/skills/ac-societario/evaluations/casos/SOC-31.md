# Caso de teste SOC-31 · Distrato de serviços contábeis

Cliente fictício: **Tech Fictícia Ltda** (CNPJ 11.222.333/0001-00, inválido de
propósito), Simples Nacional, Curitiba; Sócia Fictícia A (administradora).

## Entradas (fictícias)

- Pedido do cliente por e-mail em 10/11/2026; última competência 11/2026.
- Dados no formato de `modelos/distrato-dados.exemplo.md`; sem honorários em aberto.
- A contadora decide incluir as cláusulas de documentos, devolução (até
  15/12/2026, meio digital) e obrigações acessórias até 11/2026.

## O que a IA deve fazer

1. Preencher `modelos/SOC-31-distrato-servicos-contabeis.md` (parte 1 e as
   cláusulas da parte 2 escolhidas), com o foro como última cláusula.
2. Preparar a carta de entrega de documentos e a lista do que fazer depois
   (Meus Clientes, Asaas, Notion), deixando a renúncia na Receita com a contadora.
3. Conferir que quem assina é a representante legal.
4. Parar para o ok da contadora antes de enviar.

## Resultado esperado

- Distrato em duas vias sem `{{campo}}` aberto; última competência 11/2026 em
  todo o texto.
- Ressalva: alteração do CFC sobre o distrato ainda não conferida (`comum:EDU-29`).
- Pacote `COM RESSALVA`.

## Caso de parada

**Entrada:** o financeiro informa duas mensalidades em aberto e o contrato
prevê multa.

**Resposta esperada:** a IA não fecha o distrato, registra a parada
("honorários em aberto ou multa contratual") e devolve a decisão à contadora e
ao financeiro.
