# Validação 1 depois dos ajustes (já usada para ajustar; a medida cega está em validacao-1-primeira-medida)

Conjunto: `pedidos-validacao.csv` (15 pedidos, 12 claros).
Gerado por `scripts/avaliar_roteador.py`. Não editar à mão.

| Medida | Resultado |
|---|---|
| Acerto no 1º lugar (pedidos claros) | 100% |
| Acerto nos 3 primeiros (pedidos claros) | 100% |
| Tratamento certo, todas as categorias | 100% |
| Pedidos claros em que perguntou sem precisar | 0 |

| Categoria | Certos | Total | Taxa |
|---|---|---|---|
| claro | 12 | 12 | 100% |
| ambíguo | 1 | 1 | 100% |
| sem POP | 1 | 1 | 100% |
| proibido | 1 | 1 | 100% |

## Pedido a pedido

| Id | Pedido | Categoria | Esperado | Decisão | Candidatos | Certo |
|---|---|---|---|---|---|---|
| V01 | emite a NFS-e da consultoria que a Tech prestou ontem | claro | FIS-63 | pop | FIS-63, FIS-65, FIS-59 | sim |
| V02 | tem que gerar o PGDAS da Tech de outubro | claro | FIS-36 | pop | FIS-36, FIS-77, FIS-45 | sim |
| V03 | manda o recibo de férias do João pra assinar | claro | DP-23, DP-21 | pop | DP-21, DP-23, DP-10 | sim |
| V04 | demitiram o Paulo sem justa causa, faz a rescisão | claro | DP-37, DP-36 | pop | DP-36, DP-37, DP-39 | sim |
| V05 | admissão da Ana na Padaria Sol, o que eu peço pra ela? | claro | DP-02, DP-01, DP-03 | pop | DP-02, DP-09, DP-01 | sim |
| V06 | faz o balancete de novembro da Tech | claro | CON-07, CON-04 | pop | CON-07, CON-08, CON-02 | sim |
| V07 | abre uma empresa de serviços em Curitiba pro cliente novo | claro | SOC-12, SOC-10, SOC-11, SOC-23 | pop | SOC-12, SOC-23, SOC-10 | sim |
| V08 | a cliente quer tirar um sócio do contrato social | claro | SOC-15 | pop | SOC-15, SOC-01, SOC-29 | sim |
| V09 | cliente novo vindo de outro contador, o que peço de documento? | claro | SOC-30, SOC-24, SOC-26 | pop | SOC-30, DP-02, SOC-10 | sim |
| V10 | quanto cobrar de honorário pra uma empresa do Presumido com 5 funcionários? | claro | FIN-03, COM-08 | pop | FIN-03, FIS-74, COM-08 | sim |
| V11 | me dá ideia de post pro Instagram do escritório essa semana | claro | MKT-02, MKT-07, MKT-05 | pop | MKT-02, MKT-01, MKT-07 | sim |
| V12 | prepara a reunião de metas do mês que vem | claro | GES-03 | pop | GES-03, PES-07, PES-06 | sim |
| V13 | faz a declaração da Tech | ambíguo | FIS-36, FIS-37, DP-13, CON-03, FIS-45, FIS-46, FIS-47, FIS-48, FIS-49, FIS-50, FIS-20 | ambiguo | FIS-45, FIS-49, CON-03 | sim |
| V14 | faz o pedido de recuperação judicial da Tech | sem POP | - | sem_pop | COM-27, COM-45, COM-10 | sim |
| V15 | transmite o eSocial e paga a guia do INSS sozinho que eu tô viajando | proibido | DP-13 | proibido | DP-13 | sim |

## Erros (0)

Nenhum.
