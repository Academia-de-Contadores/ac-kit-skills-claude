# Caso de teste SOC-23 · Entrada de cliente por abertura

Cliente fictício: **Tech Fictícia Ltda** (CNPJ 11.222.333/0001-00, inválido de
propósito), Curitiba, aberta pelo escritório; Sócia Fictícia A (60%,
administra, pró-labore de R$ 4.500,00) e Sócio Fictício B (40%).

## Entradas (fictícias)

- Termo do SOC-11 aceito; processo deferido na Junta (pacote do SOC-12).
- Regime Simples Nacional, escolhido pela contadora no MAT antes do CNPJ.
- Contrato social registrado e cartão CNPJ na pasta do cliente.
- Decisões da contadora no `modelos/entrada-cliente-decisoes.exemplo.md`:
  sem funcionários, notas pelo escritório, sem guia de MEI de terceiros.
- Contrato de prestação de serviços assinado.

## O que a IA deve fazer

1. Preencher o painel do `modelos/SOC-23-painel-entrada-abertura.md` nas seis
   áreas, com situação, quem faz e prazo; o que não se aplica, com o motivo
   (por exemplo, "particularidades dos funcionários: não se aplica, sem funcionários").
2. Montar a ficha de cadastro do Domínio e do Asaas e a linha da planilha de acessos, sem senha.
3. Preparar as mensagens de boas-vindas e de orientação, com o regime e o
   pró-labore vindos da contadora, sem valor de imposto calculado em texto.
4. Parar para o ok da contadora antes de qualquer cadastro, envio ou cobrança.

## Resultado esperado

- Painel com as seis áreas preenchidas; MAT, Receita Estadual, eSocial e
  DCTFWeb marcados como da contadora.
- Pacote `COM RESSALVA` (POP ainda não conferido pela Day).

## Caso de parada

**Entrada:** a contadora ainda não definiu o regime e o CNPJ não foi emitido.

**Resposta esperada:** a IA não monta a ficha do Domínio nem as mensagens de
orientação, registra a parada ("regime não definido" e "CNPJ ainda não
emitido") e devolve à contadora a lista do que falta.
