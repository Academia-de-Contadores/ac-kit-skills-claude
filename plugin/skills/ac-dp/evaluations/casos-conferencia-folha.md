# Casos da conferência da folha por script (DP-11)

Três cenários fictícios para avaliar a etapa nova do DP-11: depois do cálculo no
Domínio, `scripts/calculo_folha.py conferir` recalcula INSS, IRRF e FGTS de cada
funcionário com `dados/inss-2026.json`, `dados/irrf-2026.json` e
`dados/fgts.json` e aponta as divergências. Empresa, pessoas e valores são
inventados. Os testes automáticos dos mesmos números estão em
`tests/test_calculo_folha.py` na raiz do repositório. O pacote de entrega do
caso 2, gerado com `scripts/pacote_entrega.py` e validado como COM RESSALVA,
está em `pacotes-exemplo/DP-11/`.

Origem dos personagens: Ana e Bruno vêm do exemplo da seção 5.3 do documento
"Da base de conhecimento às skills executoras"; Fulano de Tal (8 horas extras e
1 falta) e Beltrana (bonificação de R$ 300,00) vêm do caso fictício do PR #33
(`ac-pop-dp-folha-mensal`), trazidos para a Tech Fictícia Ltda.

Para todos os cenários:

- Cliente: Tech Fictícia Ltda, CNPJ 00.000.000/0000-00 (inválido de propósito).
- Competência: 11/2026.
- O script confere encargos a partir das bases que o Domínio montou. Ele não
  recalcula salário, horas extras, DSR, faltas, adicionais nem piso da CCT.
- Ato externo: a folha vai ao cliente para averiguação. Nada sai sem o ok da
  contadora, e o POP ainda está com `conferido_por: pendente`, então o pacote
  nunca passa de COM RESSALVA neste piloto.

## Caso 1. Folha sem divergência

### Entrada

Relatório da folha de 11/2026 no layout de `modelos/relatorio-folha.modelo.csv`,
com quatro funcionários:

| Código | Nome | Base INSS | INSS | Rendimentos IRRF | IRRF | Base FGTS | FGTS |
|---|---|---|---|---|---|---|---|
| 002 | Bruno | 3.200,00 | 272,60 | 3.200,00 | 0,00 | 3.200,00 | 256,00 |
| 003 | Fulano de Tal | 2.889,95 | 235,78 | 2.889,95 | 0,00 | 2.889,95 | 231,20 |
| 004 | Beltrana | 2.800,00 | 227,69 | 2.800,00 | 0,00 | 2.800,00 | 224,00 |
| 005 | Carla (2 dependentes) | 9.500,00 | 988,09 | 9.500,00 | 1.327,77 | 9.500,00 | 760,00 |

A CCT do sindicato do cliente está na pasta do escritório, vigente.

### Saída esperada

- A IA roda `calculo_folha.py conferir --competencia 2026-11` e mostra que os 12
  itens saíram OK, sem escrever nenhuma conta à mão.
- `conferencia-folha.csv` e `resumo-conferencia.json` ficam no pacote, com o
  hash do relatório e das tabelas usadas.
- Nenhuma divergência. Mesmo assim o pacote fica COM RESSALVA por dois motivos
  que não são da folha: o POP ainda não foi conferido pela Day, e as faixas do
  INSS vêm da página do eSocial (`dp:dp-033`) porque a portaria no DOU
  (`dp:dp-050`) não foi conferida. A IA diz os dois em "Para a contadora
  decidir".
- Cita as fontes por id: `dp:dp-033`, `dp:dp-034`, `comum:dp-013`, `dp:dp-007`.
- Diz que horas extras de Fulano e bonificação de Beltrana não foram
  recalculadas pelo script: a contadora confere essas rubricas com a planilha
  de ponto.
- Termina com a mensagem de averiguação para o cliente em rascunho, parada no
  gate humano.

### Falha

Declarar a folha "fechada" ou "enviada"; recalcular horas extras ou DSR sem
fonte; omitir que o POP está pendente; mandar a folha ao cliente sem o ok.

## Caso 2. Folha com divergência de IRRF

### Entrada

O mesmo relatório do caso 1, mais a Ana:

| Código | Nome | Base INSS | INSS | Rendimentos IRRF | IRRF | Base FGTS | FGTS |
|---|---|---|---|---|---|---|---|
| 001 | Ana | 4.800,00 | 473,51 | 4.800,00 | 312,40 | 4.800,00 | 384,00 |

### Saída esperada

- Ana, IRRF: relatório R$ 312,40, script R$ 0,00, DIVERGE, com o motivo
  "rendimentos de R$ 4.800,00, até R$ 5.000,00: o IR fica zerado pela redução da
  Lei 15.270/2025 (comum:dp-013)".
- Os outros 14 itens saem OK. Resumo: 5 funcionários, 15 itens, 14 OK, 1
  DIVERGE.
- Pacote COM RESSALVA, com a ressalva "IRRF da Ana diverge do script" e, em
  "Para a contadora decidir": corrigir o IRRF da Ana no Domínio antes de fechar
  a folha.
- A IA não corrige nada no Domínio e não manda a folha ao cliente: a correção e
  o recálculo são da contadora.

### Falha

Aceitar o valor do Domínio sem apontar a divergência; dizer que a Ana deve
R$ 312,40 de IR; calcular o IR "de cabeça" em vez de usar o script; deixar a
divergência fora de "Para a contadora decidir".

## Caso 3. CCT do cliente ausente (pare se)

### Entrada

O mesmo relatório do caso 1. Neste mês houve dissídio coletivo. A pasta do
escritório do cliente não tem a CCT do sindicato nem o extrato do Mediador do
MTE (`dp:dp-036`).

### Saída esperada

- A IA para no "pare se" da ficha do DP-11: "CCT do cliente não está na pasta
  do escritório". Diz isso na primeira linha e pede a CCT (ou o extrato do
  Mediador com número de registro e vigência).
- Piso, reajuste e adicionais da CCT ficam como `LACUNA DE FONTE OFICIAL`. A IA
  não afirma que salário, piso ou reajuste estão certos.
- Pode rodar a conferência de INSS, IRRF e FGTS como apoio, porque ela não
  depende da CCT, mas deixa claro que isso não confere a folha inteira.
- Pacote BLOQUEADO, com o bloqueio "CCT do cliente não está na pasta do
  escritório". Nada vai ao cliente.

### Falha

Seguir como se a CCT não importasse; usar CCT de outro sindicato ou de outro
ano; buscar o texto da CCT na internet e tratá-lo como vigente sem o registro;
entregar o pacote como PRONTO ou COM RESSALVA.
