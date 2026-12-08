# FIS-48 · Checklist da EFD-Reinf do prestador (INSS retido na construção civil)

> Meio do POP FIS-48 (nível E1). O envio da EFD-Reinf vai para a Receita
> Federal: o clique em Enviar no Domínio é da contadora, depois da conferência.
> A IA não opera o Domínio neste POP. Manuais da EFD-Reinf: `fiscal:FIS-KB-055`
> (não convertidos na base) e página do SPED (`fiscal:FIS-KB-065`).

## 1. O que pedir

| O que | De onde vem | Obrigatório |
|---|---|---|
| competência (mês e ano) | rotina do mês | sim |
| notas de serviço de construção civil com INSS retido, escrituradas no Domínio | Domínio e notas emitidas | sim |
| número do CNO de cada obra | contrato da obra ou tomador | sim |
| valor do INSS retido e base de cada nota | notas emitidas | sim |

## 2. O que a IA confere e prepara

- [ ] Tabela por obra: CNO, notas, base, INSS retido. Somar e comparar com o que o Domínio importou (diferença maior que R$ 0,01 = parar).
- [ ] Cada nota tem o CNO da obra certa (o CNO vem do contrato, não da memória).
- [ ] Nota sem destaque de retenção ou com retenção fora do padrão: marcar para a contadora (a retenção depende da descrição do serviço; consulta no FIS-82).
- [ ] Preparar o lembrete de consultar o envio 5 minutos depois.

## 3. Onde a contadora age

1. Domínio Fiscal, EFD-Reinf, Enviar Arquivos, competência, INSS-RET Construção Civil.
2. Serviços Prestados, Importar, preenche o CNO, OK e Enviar.
3. Depois de 5 minutos, Consultar Envio.

## 4. Depois

- [ ] Os eventos (R-2020 e o fechamento R-2099) aparecem com situação Sucesso.
- [ ] Erro em algum evento: copiar a mensagem e parar.

## 5. Evidência

- tabela por obra (CNO, notas, base, INSS retido)
- tela ou relatório de Consultar Envio com Sucesso, salvo na pasta do cliente

## 6. Pare se

- falta o CNO de alguma obra
- o INSS retido das notas não bate com o importado
- a consulta mostra erro em algum evento
