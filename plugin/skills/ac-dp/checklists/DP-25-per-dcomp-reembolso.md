# Checklist DP-25: pedido de reembolso pelo PER/DCOMP

> Meio de execução do POP DP-25 (nível E1). A IA prepara e confere; quem clica, transmite, envia ou paga é a contadora. A IA nunca pede, lê, digita ou guarda senha, token ou certificado.

PER/DCOMP é sistema da RFB: nenhuma automação (IN RFB 2.320/2026, art. 13). O material do POP é de 2021: conferir se o pedido vai pelo PER/DCOMP Web (`dp:dp-151`).

## 1. O que pedir antes de começar

- [ ] Planilha de controle de créditos (modelo `DP-25-creditos.exemplo.csv`).
- [ ] Dados bancários da conta PJ, no nome da empresa.
- [ ] Sócio responsável perante a RFB (na dúvida, a contadora confere no e-CAC com o login dela) e responsável pelo preenchimento (nome, CPF, CRC, UF, telefone e e-mail).
- [ ] No salário-maternidade: segurada, PIS, motivo e datas do afastamento, remuneração e valor pago.

## 2. O que a IA confere

- [ ] Saldo de cada competência = crédito pago menos o já compensado na DCTFWeb ou na GFIP (script).
- [ ] Competência com saldo zero não entra no pedido.
- [ ] Conta bancária no nome da empresa (CNPJ).
- [ ] Tipo de documento e tipo de crédito [A VALIDAR: o texto do POP diz Pedido de Restituição e Contribuição previdenciária indevida ou a maior; os prints mostram Pedido de Reembolso e Salário-Família/Salário-Maternidade]: a contadora decide.
- [ ] eSocial e DCTFWeb da competência já retificados, quando for o caso (dp:dp-151).
- [ ] Pedido da pessoa jurídica feito pela matriz (dp:dp-151).

## 3. Contas (só por script)

`python3 scripts/calculo_eventos.py saldo-reembolso --credito AAAA-MM=valor --compensado AAAA-MM=valor` (repita por competência). O script para se o compensado passar do crédito.

## 4. Onde a contadora age (gate)

- [ ] A contadora abre o PER/DCOMP no computador dela (programa atualizado ou PER/DCOMP Web) e cria o documento.
- [ ] Ela digita Cadastro, Crédito, Compensações e Detalhamento a partir do quadro conferido.
- [ ] Verificar Pendências e Gravar Documento para Entrega.
- [ ] Transmitir: só com o ok dela naquele momento (gate). Sistema da RFB: nenhuma automação.

## 5. Evidência para o pacote

- [ ] Quadro do pedido e saída do script na pasta do pacote.
- [ ] Recibo de transmissão em PDF e número do pedido.
- [ ] Acompanhamento no e-CAC, em Restituição e Compensação, feito pela contadora.

## 6. Pare se

- tipo de documento ou de crédito sem decisão da contadora ([A VALIDAR])
- saldo da planilha que não bate com o script
- compensado maior que o crédito ou compensação em competência sem crédito
- conta bancária que não é da empresa
- programa PER/DCOMP desatualizado ou tela diferente

## 7. Fontes

- `dp:dp-151`: PER/DCOMP: restituição de contribuições previdenciárias; depende de retificar eSocial e DCTFWeb; pedido da PJ pela matriz
- `dp:dp-029`: página oficial da DCTFWeb (IN RFB 2.237/2024): manuais da declaração em que o crédito é compensado
- `comum:RFB-28`: IN RFB 2.320/2026, art. 13: nenhuma automação nos serviços digitais da RFB; a contadora faz o ato
