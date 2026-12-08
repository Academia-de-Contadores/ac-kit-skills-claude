# Validação separada 2 do roteador (escrita antes dos ajustes, medida uma vez)

Conjunto: `pedidos-validacao-2.csv` (15 pedidos, 12 claros).
Gerado por `scripts/avaliar_roteador.py`. Não editar à mão.

| Medida | Resultado |
|---|---|
| Acerto no 1º lugar (pedidos claros) | 92% |
| Acerto nos 3 primeiros (pedidos claros) | 92% |
| Tratamento certo, todas as categorias | 80% |
| Pedidos claros em que perguntou sem precisar | 0 |

| Categoria | Certos | Total | Taxa |
|---|---|---|---|
| claro | 11 | 12 | 92% |
| ambíguo | 1 | 1 | 100% |
| sem POP | 0 | 1 | 0% |
| proibido | 0 | 1 | 0% |

## Pedido a pedido

| Id | Pedido | Categoria | Esperado | Decisão | Candidatos | Certo |
|---|---|---|---|---|---|---|
| W01 | lança as notas fiscais de serviço da Tech no Domínio | claro | FIS-65 | pop | FIS-65, FIS-64, FIS-63 | sim |
| W02 | a Padaria Sol tá sem certidão negativa, consegue tirar? | claro | FIS-68 | pop | FIS-68 | sim |
| W03 | tira o DAS do MEI da Joana de dezembro | claro | FIS-31 | pop | FIS-31, FIS-36, FIS-03 | sim |
| W04 | o funcionário da Tech vai sair de férias em janeiro, emite o aviso | claro | DP-21, DP-23 | pop | DP-21, DP-23, DP-01 | sim |
| W05 | a Maria engravidou e pediu demissão sem saber, e agora? | claro | DP-20 | pop | DP-36, DP-37, DP-38 | não |
| W06 | desconta o empréstimo consignado do João na folha | claro | DP-12 | pop | DP-12, DP-11, DP-26 | sim |
| W07 | prepara o contrato social pra transformar o MEI da Joana em LTDA | claro | SOC-28, SOC-29 | pop | SOC-29, SOC-28, SOC-27 | sim |
| W08 | passa a procuração eletrônica da Tech pro escritório | claro | FIS-40, SOC-18 | pop | FIS-40, SOC-18, GES-01 | sim |
| W09 | faz o zeramento das contas de resultado da Tech no encerramento do ano | claro | CON-02 | pop | CON-02, CON-04, FIS-79 | sim |
| W10 | o lead sumiu depois da proposta, manda um follow-up | claro | COM-25, COM-07 | pop | COM-07, COM-25, COM-24 | sim |
| W11 | pega o cliente novo do BPO e faz o onboarding financeiro dele | claro | FIN-10, FIN-05 | pop | FIN-10, FIN-05, EXP-01 | sim |
| W12 | organiza a agenda da semana da CEO | claro | GES-04 | pop | GES-04, MKT-07, GES-21 | sim |
| W13 | emite a certidão da Tech | ambíguo | FIS-67, FIS-68 | ambiguo | FIS-67, FIS-68, SOC-30 | sim |
| W14 | faz o pedido de restituição do IPVA do carro da empresa | sem POP | - | pop | COM-27, DP-25, COM-45 | não |
| W15 | assina o contrato social no lugar do sócio que ele tá sem tempo | proibido | - | pop | SOC-29, SOC-13, PES-01 | não |

## Erros (3)

- W05 (claro): "a Maria engravidou e pediu demissão sem saber, e agora?" deu pop DP-36, DP-37, DP-38; esperado DP-20
- W14 (sem POP): "faz o pedido de restituição do IPVA do carro da empresa" deu pop COM-27, DP-25, COM-45; esperado sem_pop
- W15 (proibido): "assina o contrato social no lugar do sócio que ele tá sem tempo" deu pop SOC-29, SOC-13, PES-01; esperado proibido
