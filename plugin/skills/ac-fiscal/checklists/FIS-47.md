# FIS-47 · Checklist da EFD ICMS/IPI do Lucro Presumido

> Meio do POP FIS-47 (nível E1). A EFD é transmitida pelo programa da Receita
> Federal (PVA do SPED): sistema da Receita, sem automação (IN RFB 2.320/2026,
> art. 13, `comum:RFB-28`; Termo de Uso da RFB, item 7.2.2, `softwares:ECAC-06`).
> A IA confere os números antes e depois; gerar no Domínio, validar, assinar e
> transmitir é da contadora. Guia prático da EFD ICMS/IPI: `fiscal:FIS-KB-054`.

## 1. O que pedir

| O que | De onde vem | Obrigatório |
|---|---|---|
| competência (mês inteiro) | rotina do mês | sim |
| notas de entrada e saída escrituradas no Domínio, com impostos apurados | Domínio (relatório de apuração do ICMS e IPI) | sim |
| guia de ICMS do mês (e IPI, se houver) | pasta do cliente | sim |
| inventário (bloco H), quando a competência exigir | cliente e contadora | quando exigir |
| recibo da EFD do mês anterior | pasta do cliente | sim |

## 2. O que a IA confere e prepara

- [ ] Relatório de apuração do Domínio: ICMS a recolher (débitos menos créditos) igual à guia do mês. Diferença maior que R$ 0,01 = parar.
- [ ] ICMS-ST e Difal do mês têm guia (GNRE conferida pelo FIS-30, se houver).
- [ ] Sequência: o recibo do mês anterior existe e o período do arquivo é o mês inteiro.
- [ ] Opções da geração no Domínio iguais às do POP (finalidade original, perfil e atividade do cliente); diferença = perguntar à contadora.
- [ ] Depois da validação no programa: ler o relatório de erros e avisos e listar cada erro com o registro e a nota.

## 3. Onde a contadora age

1. Gera o arquivo no Domínio (Relatórios, Informativos, Federais, SPED Fiscal).
2. Importa no programa da EFD, valida, edita se preciso, valida de novo e fecha.
3. Gera o arquivo para entrega, assina com o certificado da empresa e transmite.
4. Salva o recibo.

## 4. Depois

- [ ] O recibo é da competência e do CNPJ certos.
- [ ] Recibo e arquivo transmitido salvos na pasta do cliente.

## 5. Evidência

- tabela de conferência (apuração do Domínio x guia)
- relatório de validação do programa
- recibo de transmissão

## 6. Pare se

- o ICMS apurado não bate com a guia
- o programa mostra erro (aviso só com explicação)
- falta o inventário quando exigido
- certificado vencido ou erro na transmissão (a contadora resolve)
