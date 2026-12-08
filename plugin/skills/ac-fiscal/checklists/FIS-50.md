# FIS-50 · Checklist do Lucro Presumido: EFD Contribuições e EFD ICMS IPI

> Meio do POP FIS-50 (nível E1). As duas EFD são transmitidas pelo programa da
> Receita Federal (PVA do SPED): sem automação (IN RFB 2.320/2026, art. 13,
> `comum:RFB-28`; Termo de Uso da RFB, item 7.2.2, `softwares:ECAC-06`). A IA
> confere a apuração contra as guias e lê o relatório de validação; a contadora
> apura, gera, assina e transmite. A EFD ICMS IPI tem o roteiro detalhado no
> FIS-47.

## 1. O que pedir

| O que | De onde vem | Obrigatório |
|---|---|---|
| competência (período inicial e final) | rotina do mês | sim |
| notas de entrada e saída escrituradas no Domínio | Domínio | sim |
| qual escrituração do mês: EFD Contribuições, EFD ICMS IPI ou as duas | contadora | sim |
| guias do mês (PIS, Cofins, ICMS e IPI) | pasta do cliente | sim |
| recibo da escrituração anterior | pasta do cliente | sim |

## 2. O que a IA confere e prepara

- [ ] PIS e Cofins apurados no Domínio iguais às guias do mês. Para conferir a ordem de grandeza, rodar `scripts/simulador_tributario.py` com a receita do mês (cumulativo: 0,65% e 3%); a apuração que vale é a do Domínio.
- [ ] ICMS e IPI apurados iguais às guias (se a EFD ICMS IPI for do mês).
- [ ] O recibo anterior existe e o período é o mês inteiro.
- [ ] Depois da validação: listar erros e avisos do programa, com o registro e a nota.

## 3. Onde a contadora age

1. Apura no Domínio (Movimentos, Apuração, Processa período).
2. Gera o arquivo (Relatórios, Informativos, Federais, SPED Fiscal ou EFD Contribuições).
3. Importa no programa, valida, assina com o certificado e transmite.

## 4. Depois

- [ ] Recibo da competência e do CNPJ certos, salvo na pasta do cliente.

## 5. Evidência

- tabela de conferência (apuração x guias)
- relatório de validação
- recibo de transmissão

## 6. Pare se

- o apurado não bate com as guias
- o programa mostra erro
- a receita do mês tem PIS e Cofins não cumulativos ou monofásicos (a contadora confere)
- certificado vencido ou erro na transmissão
