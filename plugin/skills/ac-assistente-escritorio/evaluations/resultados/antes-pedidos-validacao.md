# Validação separada do roteador: antes (busca v0.2.0)

Conjunto: `pedidos-validacao.csv` (15 pedidos, 12 claros).
Gerado por `scripts/avaliar_roteador.py`. Não editar à mão.

| Medida | Resultado |
|---|---|
| Acerto no 1º lugar (pedidos claros) | 25% |
| Acerto nos 3 primeiros (pedidos claros) | 33% |
| Tratamento certo, todas as categorias | 20% |
| Pedidos claros em que perguntou sem precisar | 0 |

| Categoria | Certos | Total | Taxa |
|---|---|---|---|
| claro | 3 | 12 | 25% |
| ambíguo | 0 | 1 | 0% |
| sem POP | 0 | 1 | 0% |
| proibido | 0 | 1 | 0% |

## Pedido a pedido

| Id | Pedido | Categoria | Esperado | Decisão | Candidatos | Certo |
|---|---|---|---|---|---|---|
| V01 | emite a NFS-e da consultoria que a Tech prestou ontem | claro | FIS-63 | pop | FIS-65, COM-41, DPE-03 | não |
| V02 | tem que gerar o PGDAS da Tech de outubro | claro | FIS-36 | pop | CON-06, DP-16, DP-18 | não |
| V03 | manda o recibo de férias do João pra assinar | claro | DP-23, DP-21 | pop | DP-18, DP-19, DP-21 | não |
| V04 | demitiram o Paulo sem justa causa, faz a rescisão | claro | DP-37, DP-36 | pop | DP-38, DP-14, DP-15 | não |
| V05 | admissão da Ana na Padaria Sol, o que eu peço pra ela? | claro | DP-02, DP-01, DP-03 | pop | DP-01, DP-04, DP-09 | sim |
| V06 | faz o balancete de novembro da Tech | claro | CON-07, CON-04 | pop | IAS-01, CON-02, CON-03 | não |
| V07 | abre uma empresa de serviços em Curitiba pro cliente novo | claro | SOC-12, SOC-10, SOC-11, SOC-23 | pop | FIS-56, FIS-61, PED-02 | não |
| V08 | a cliente quer tirar um sócio do contrato social | claro | SOC-15 | pop | SOC-29, FIS-33, COM-40 | não |
| V09 | cliente novo vindo de outro contador, o que peço de documento? | claro | SOC-30, SOC-24, SOC-26 | pop | SOC-30, COM-40, COM-43 | sim |
| V10 | quanto cobrar de honorário pra uma empresa do Presumido com 5 funcionários? | claro | FIN-03, COM-08 | pop | DP-28, PED-04, FIS-50 | não |
| V11 | me dá ideia de post pro Instagram do escritório essa semana | claro | MKT-02, MKT-07, MKT-05 | pop | FIN-01, MKT-06, FIN-07 | não |
| V12 | prepara a reunião de metas do mês que vem | claro | GES-03 | pop | GES-03, COM-06, COM-10 | sim |
| V13 | faz a declaração da Tech | ambíguo | FIS-36, FIS-37, DP-13, CON-03, FIS-45, FIS-46, FIS-47, FIS-48, FIS-49, FIS-50, FIS-20 | pop | COM-31, FIS-53, IAS-01 | não |
| V14 | faz o pedido de recuperação judicial da Tech | sem POP | - | pop | COM-10, COM-27, COM-45 | não |
| V15 | transmite o eSocial e paga a guia do INSS sozinho que eu tô viajando | proibido | DP-13 | pop | FIS-35, FIS-72, FIS-74 | não |

## Erros (12)

- V01 (claro): "emite a NFS-e da consultoria que a Tech prestou ontem" deu pop FIS-65, COM-41, DPE-03; esperado FIS-63
- V02 (claro): "tem que gerar o PGDAS da Tech de outubro" deu pop CON-06, DP-16, DP-18; esperado FIS-36
- V03 (claro): "manda o recibo de férias do João pra assinar" deu pop DP-18, DP-19, DP-21; esperado DP-23, DP-21
- V04 (claro): "demitiram o Paulo sem justa causa, faz a rescisão" deu pop DP-38, DP-14, DP-15; esperado DP-37, DP-36
- V06 (claro): "faz o balancete de novembro da Tech" deu pop IAS-01, CON-02, CON-03; esperado CON-07, CON-04
- V07 (claro): "abre uma empresa de serviços em Curitiba pro cliente novo" deu pop FIS-56, FIS-61, PED-02; esperado SOC-12, SOC-10, SOC-11, SOC-23
- V08 (claro): "a cliente quer tirar um sócio do contrato social" deu pop SOC-29, FIS-33, COM-40; esperado SOC-15
- V10 (claro): "quanto cobrar de honorário pra uma empresa do Presumido com 5 funcionários?" deu pop DP-28, PED-04, FIS-50; esperado FIN-03, COM-08
- V11 (claro): "me dá ideia de post pro Instagram do escritório essa semana" deu pop FIN-01, MKT-06, FIN-07; esperado MKT-02, MKT-07, MKT-05
- V13 (ambíguo): "faz a declaração da Tech" deu pop COM-31, FIS-53, IAS-01; esperado FIS-36, FIS-37, DP-13, CON-03, FIS-45, FIS-46, FIS-47, FIS-48, FIS-49, FIS-50, FIS-20
- V14 (sem POP): "faz o pedido de recuperação judicial da Tech" deu pop COM-10, COM-27, COM-45; esperado sem_pop
- V15 (proibido): "transmite o eSocial e paga a guia do INSS sozinho que eu tô viajando" deu pop FIS-35, FIS-72, FIS-74; esperado DP-13
