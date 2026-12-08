---
arquivo: {formato: csv, separador: ";", extensao: csv, encoding: utf-8}
importacao: "não há importação no Domínio para férias (LACUNA DE FONTE); a contadora lança em Processos, Férias, Individual"
---

# Leiaute DP-23: férias individuais no Domínio

**LACUNA DE FONTE:** o Domínio não tem leiaute público de importação de cadastro de empregados nem de eventos da folha (guia do Domínio na base, seção de importação e lacunas; só as rubricas entram por API, `softwares:DOM-18`). O gerador não monta arquivo: esta tabela é a ficha de digitação tela a tela que a IA prepara e confere, e a contadora digita no Domínio.

Executora: `ac-dominio-operador`. 

## Ficha de digitação (ordem das telas do POP)

| Ordem | Campo | Tipo | Tamanho | Obrigatório | Formato | De onde vem |
|---|---|---|---|---|---|---|
| 1 | Colaborador (F2) e Nova | texto |  | sim | código do funcionário | entrada.colaborador |
| 2 | Período aquisitivo (conferir com o script: periodo_aquisitivo) | data |  | sim | dd/mm/aaaa | script |
| 3 | Dias de férias | numero |  | sim | dias de direito pelas faltas; menos se o funcionário não usar todos | script |
| 4 | Abono pecuniário | numero |  | não | 1/3 dos dias, se pedido | entrada.início e quantidade de dias |
| 5 | Início do gozo (aviso até 30 dias antes) | data |  | sim | dd/mm/aaaa | entrada.início e quantidade de dias |
| 6 | Calcular e Consulta Recibo | texto |  | sim | comparar com calculo_eventos.py ferias | script |
| 7 | Recibo de férias em PDF (Relatórios, Recibos, Férias, Somente Recibo) | texto |  | sim | PDF na pasta do cliente | contadora |
| 8 | Envio do S-2230 e pagamento | texto |  | sim | com o ok da contadora; pagamento até 2 dias antes do início | gate |

## Exemplo fictício (preenchido)

```
codigo;nome;inicio_gozo;dias_gozo;abono
005;Funcionária Fictícia Cinco;04/01/2027;30;nao
```

## Como lançar (a contadora)

1. Processos, Férias, Individual; seleciona o colaborador e Nova.
2. Confere o período aquisitivo e os dias com a ficha; Calcular.
3. Na Consulta Recibo, confere com `calculo_eventos.py ferias` (a IA faz a conta).
4. Relatórios, Recibos, Férias: salva o recibo em PDF.

## Pare se

- período aquisitivo incompleto
- faltas que reduzem os dias sem conferência
- férias vencidas há mais de um período concessivo (dobro: o script não calcula)
- diferença entre o recibo e o script
- pagamento fora do prazo de 2 dias antes
