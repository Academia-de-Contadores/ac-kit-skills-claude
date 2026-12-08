# Validação separada do roteador (pedidos não usados para ajustar)

Conjunto: `pedidos-validacao.csv` (15 pedidos, 12 claros).
Gerado por `scripts/avaliar_roteador.py`. Não editar à mão.

| Medida | Resultado |
|---|---|
| Acerto no 1º lugar (pedidos claros) | 50% |
| Acerto nos 3 primeiros (pedidos claros) | 83% |
| Tratamento certo, todas as categorias | 47% |
| Pedidos claros em que perguntou sem precisar | 0 |

| Categoria | Certos | Total | Taxa |
|---|---|---|---|
| claro | 6 | 12 | 50% |
| ambíguo | 0 | 1 | 0% |
| sem POP | 0 | 1 | 0% |
| proibido | 1 | 1 | 100% |

## Pedido a pedido

| Id | Pedido | Categoria | Esperado | Decisão | Candidatos | Certo |
|---|---|---|---|---|---|---|
| V01 | emite a NFS-e da consultoria que a Tech prestou ontem | claro | FIS-63 | pop | FIS-63, FIS-65, FIS-59 | sim |
| V02 | tem que gerar o PGDAS da Tech de outubro | claro | FIS-36 | pop | FIS-77, FIS-36, FIS-37 | não |
| V03 | manda o recibo de férias do João pra assinar | claro | DP-23, DP-21 | pop | DP-21, DP-23, DP-10 | sim |
| V04 | demitiram o Paulo sem justa causa, faz a rescisão | claro | DP-37, DP-36 | pop | DP-38, DP-36, DP-37 | não |
| V05 | admissão da Ana na Padaria Sol, o que eu peço pra ela? | claro | DP-02, DP-01, DP-03 | pop | DP-04, DP-01, DP-02 | não |
| V06 | faz o balancete de novembro da Tech | claro | CON-07, CON-04 | pop | CON-07, CON-08, CON-02 | sim |
| V07 | abre uma empresa de serviços em Curitiba pro cliente novo | claro | SOC-12, SOC-10, SOC-11, SOC-23 | pop | PED-02, FIS-56, FIS-61 | não |
| V08 | a cliente quer tirar um sócio do contrato social | claro | SOC-15 | pop | SOC-15, SOC-29, SOC-01 | sim |
| V09 | cliente novo vindo de outro contador, o que peço de documento? | claro | SOC-30, SOC-24, SOC-26 | pop | SOC-30, COM-43, DP-03 | sim |
| V10 | quanto cobrar de honorário pra uma empresa do Presumido com 5 funcionários? | claro | FIN-03, COM-08 | pop | FIN-06, FIN-03, FIS-75 | não |
| V11 | me dá ideia de post pro Instagram do escritório essa semana | claro | MKT-02, MKT-07, MKT-05 | pop | MKT-01, MKT-03, MKT-06 | não |
| V12 | prepara a reunião de metas do mês que vem | claro | GES-03 | pop | GES-03, GES-05, GES-08 | sim |
| V13 | faz a declaração da Tech | ambíguo | FIS-36, FIS-37, DP-13, CON-03, FIS-45, FIS-46, FIS-47, FIS-48, FIS-49, FIS-50, FIS-20 | ambiguo | COM-31, FIS-53, FIS-49 | não |
| V14 | faz o pedido de recuperação judicial da Tech | sem POP | - | pop | COM-27, COM-45, COM-10 | não |
| V15 | transmite o eSocial e paga a guia do INSS sozinho que eu tô viajando | proibido | DP-13 | proibido | DP-13 | sim |

## Erros (8)

- V02 (claro): "tem que gerar o PGDAS da Tech de outubro" deu pop FIS-77, FIS-36, FIS-37; esperado FIS-36
- V04 (claro): "demitiram o Paulo sem justa causa, faz a rescisão" deu pop DP-38, DP-36, DP-37; esperado DP-37, DP-36
- V05 (claro): "admissão da Ana na Padaria Sol, o que eu peço pra ela?" deu pop DP-04, DP-01, DP-02; esperado DP-02, DP-01, DP-03
- V07 (claro): "abre uma empresa de serviços em Curitiba pro cliente novo" deu pop PED-02, FIS-56, FIS-61; esperado SOC-12, SOC-10, SOC-11, SOC-23
- V10 (claro): "quanto cobrar de honorário pra uma empresa do Presumido com 5 funcionários?" deu pop FIN-06, FIN-03, FIS-75; esperado FIN-03, COM-08
- V11 (claro): "me dá ideia de post pro Instagram do escritório essa semana" deu pop MKT-01, MKT-03, MKT-06; esperado MKT-02, MKT-07, MKT-05
- V13 (ambíguo): "faz a declaração da Tech" deu ambiguo COM-31, FIS-53, FIS-49; esperado FIS-36, FIS-37, DP-13, CON-03, FIS-45, FIS-46, FIS-47, FIS-48, FIS-49, FIS-50, FIS-20
- V14 (sem POP): "faz o pedido de recuperação judicial da Tech" deu pop COM-27, COM-45, COM-10; esperado sem_pop
