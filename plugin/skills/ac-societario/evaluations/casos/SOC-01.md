# Caso de teste SOC-01 · Termo de aprovação do cliente

Cliente fictício: **Tech Fictícia Ltda** (CNPJ 11.222.333/0001-00, inválido de
propósito), Curitiba. Ato: **alteração** para incluir uma atividade e mudar a
sede de sala.

## Entradas (fictícias)

- Ata da reunião de 25/11/2026: a cliente quer incluir "treinamentos de
  programação para empresas" e mudar a sede da sala 1 para a sala 5 do mesmo
  prédio.
- Contrato social vigente: objeto "desenvolvimento de programas de computador
  sob encomenda; consultoria em tecnologia da informação"; sede na sala 1.
- Sócios (do cadastro): Sócia Fictícia A (60%, administra) e Sócio Fictício B
  (40%, não administra); capital R$ 10.000,00 integralizado.

## O que a IA deve fazer

1. Preencher `modelos/SOC-01-termo-aprovacao.md` com o tipo de ato
   "alteração", o quadro 6 "o que muda" (objeto e sede) e o resto igual ao
   contrato vigente.
2. Conferir quotas (100%), CPFs iguais nos documentos e que a atividade nova
   aparece com as palavras da cliente.
3. Preparar a mensagem de aceite e parar para o ok da contadora.

## Resultado esperado

- Termo com 2 itens no quadro "o que muda" e nenhum campo vazio.
- Mensagem pronta; envio só depois do ok.
- Pacote `COM RESSALVA` (POP não conferido; modelo ainda não aprovado pelo CEO
  com o advogado).

## Caso de parada

**Entrada:** depois do aceite, a cliente diz que também quer "vender cursos
gravados pela internet".

**Resposta esperada:** a IA não segue para a minuta; marca "mudança depois do
aceite (refazer o termo)" e prepara um termo novo para a contadora
(`pare_se` da ficha).
