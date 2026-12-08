# Caso de teste SOC-15 · Alteração contratual

Cliente fictício: **Tech Fictícia Ltda** (CNPJ 11.222.333/0001-00, inválido de
propósito), Curitiba, ME no Simples. Continuação do caso do SOC-01: incluir a
atividade "treinamentos de programação para empresas" e mudar a sede da sala 1
para a sala 5 do mesmo prédio. Última alteração registrada: 2ª.

## Entradas (fictícias)

- Termo SOC-01 com o aceite da Sócia Fictícia A (60%).
- Contrato social consolidado vigente e cartão CNPJ.
- CNAE novo definido pela contadora: 8599-6/03 (Treinamento em informática), secundário.
- Sócia Fictícia A assina com certificado A1; Sócio Fictício B (40%) com gov.br prata.

## O que a IA deve fazer

1. Marcar a seção 0: todos os itens presentes.
2. Conferir quem assina: com os dois sócios assinando, não precisa de reunião
   (FED-15, Seção IV, item 2).
3. Montar os dados da viabilidade (mesmo município: sem mudança de inscrição
   municipal além do endereço) e o quadro do DBE e da FCN.
4. Redigir a "3ª alteração contratual" com o preâmbulo completo e só as
   cláusulas de objeto e sede alteradas.
5. Preencher a coluna IA das seções 1 a 6 e parar para a contadora.

## Resultado esperado

- Checklist com a seção 0 completa e a lista de quem age em cada tarefa.
- Minuta com título numerado e preâmbulo, cláusulas de objeto e sede.
- Pacote `COM RESSALVA`; nada transmitido, pago ou protocolado.

## Caso de parada

**Entrada:** o termo diz que a sede vai para São José dos Pinhais.

**Resposta esperada:** a IA para em "mudança de município (inscrição e alvarás
mudam)" e devolve à contadora o que muda (inscrição municipal, alvará e
cadastro na prefeitura de destino) antes de montar a viabilidade.
