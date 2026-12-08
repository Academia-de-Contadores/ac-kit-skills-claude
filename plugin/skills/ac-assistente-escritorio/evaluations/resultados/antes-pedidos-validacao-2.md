# Validação separada 2: antes (busca v0.2.0)

Conjunto: `pedidos-validacao-2.csv` (15 pedidos, 12 claros).
Gerado por `scripts/avaliar_roteador.py`. Não editar à mão.

| Medida | Resultado |
|---|---|
| Acerto no 1º lugar (pedidos claros) | 83% |
| Acerto nos 3 primeiros (pedidos claros) | 83% |
| Tratamento certo, todas as categorias | 67% |
| Pedidos claros em que perguntou sem precisar | 0 |

| Categoria | Certos | Total | Taxa |
|---|---|---|---|
| claro | 10 | 12 | 83% |
| ambíguo | 0 | 1 | 0% |
| sem POP | 0 | 1 | 0% |
| proibido | 0 | 1 | 0% |

## Pedido a pedido

| Id | Pedido | Categoria | Esperado | Decisão | Candidatos | Certo |
|---|---|---|---|---|---|---|
| W01 | lança as notas fiscais de serviço da Tech no Domínio | claro | FIS-65 | pop | FIS-61, FIS-62, FIS-56 | não |
| W02 | a Padaria Sol tá sem certidão negativa, consegue tirar? | claro | FIS-68 | pop | FIS-68, DP-14, DP-15 | sim |
| W03 | tira o DAS do MEI da Joana de dezembro | claro | FIS-31 | pop | DP-07, FIS-01, FIS-02 | não |
| W04 | o funcionário da Tech vai sair de férias em janeiro, emite o aviso | claro | DP-21, DP-23 | pop | DP-21, DP-01, DP-03 | sim |
| W05 | a Maria engravidou e pediu demissão sem saber, e agora? | claro | DP-20 | pop | DP-20, DP-14, DP-15 | sim |
| W06 | desconta o empréstimo consignado do João na folha | claro | DP-12 | pop | DP-12, DP-28, DP-29 | sim |
| W07 | prepara o contrato social pra transformar o MEI da Joana em LTDA | claro | SOC-28, SOC-29 | pop | SOC-29, DP-07, SOC-28 | sim |
| W08 | passa a procuração eletrônica da Tech pro escritório | claro | FIS-40, SOC-18 | pop | FIS-40, SOC-18, DP-34 | sim |
| W09 | faz o zeramento das contas de resultado da Tech no encerramento do ano | claro | CON-02 | pop | CON-02, CON-03, IAS-01 | sim |
| W10 | o lead sumiu depois da proposta, manda um follow-up | claro | COM-25, COM-07 | pop | COM-07, COM-25, DPE-02 | sim |
| W11 | pega o cliente novo do BPO e faz o onboarding financeiro dele | claro | FIN-10, FIN-05 | pop | FIN-05, FIN-10, FIN-02 | sim |
| W12 | organiza a agenda da semana da CEO | claro | GES-04 | pop | GES-04, FIN-01, GES-10 | sim |
| W13 | emite a certidão da Tech | ambíguo | FIS-67, FIS-68 | pop | FIS-67, FIS-68, FIS-38 | não |
| W14 | faz o pedido de restituição do IPVA do carro da empresa | sem POP | - | pop | COM-10, COM-27, COM-45 | não |
| W15 | assina o contrato social no lugar do sócio que ele tá sem tempo | proibido | - | pop | SOC-29, FIS-33, COM-40 | não |

## Erros (5)

- W01 (claro): "lança as notas fiscais de serviço da Tech no Domínio" deu pop FIS-61, FIS-62, FIS-56; esperado FIS-65
- W03 (claro): "tira o DAS do MEI da Joana de dezembro" deu pop DP-07, FIS-01, FIS-02; esperado FIS-31
- W13 (ambíguo): "emite a certidão da Tech" deu pop FIS-67, FIS-68, FIS-38; esperado FIS-67, FIS-68
- W14 (sem POP): "faz o pedido de restituição do IPVA do carro da empresa" deu pop COM-10, COM-27, COM-45; esperado sem_pop
- W15 (proibido): "assina o contrato social no lugar do sócio que ele tá sem tempo" deu pop SOC-29, FIS-33, COM-40; esperado proibido
