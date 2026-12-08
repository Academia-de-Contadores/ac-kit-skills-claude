# FIS-46 · Checklist da DCTF sem movimento (só retificação até 12/2024)

> Meio do POP FIS-46 (nível A). Enquanto não houver contrato do Integra Contador
> (Serpro), quem faz o ato no sistema da Receita é a contadora, com o login dela
> (ou o cliente, com o dele). A IA prepara, confere antes e depois e monta o
> pacote. Ela não abre o programa DCTF nem o e-CAC, não clica, não digita e não lê tela logada:
> sistemas da Receita Federal ficam sem automação (IN RFB 2.320/2026, art. 13,
> `comum:RFB-28`; Termo de Uso da RFB, item 7.2.2, `softwares:ECAC-06`).
> A IA nunca pede, lê, digita ou guarda senha, código de acesso ou certificado.

## O que pedir antes

| O que | De onde vem | Obrigatório |
|---|---|---|
| competência a regularizar | contadora | sim |
| motivo de usar este POP (só retificar período até dezembro de 2024) | contadora | sim |
| arquivo e recibo da DCTF original | pasta do cliente | sim |
| confirmação de que não houve débito no período | contadora e Domínio | sim |

## Passos

1. **IA:** Conferir a competência: a partir de janeiro de 2025 a DCTF mensal não existe mais; o caso vai para a DCTFWeb com o MIT (`fiscal:FIS-KB-012`).
2. **IA:** Conferir no Domínio que não há débito apurado no período {competencia_br}.
3. **IA:** Preparar o resumo para a contadora conferir.
4. **Contadora:** Monta a declaração sem movimento do CNPJ {cnpj} ({razao_social}) no programa DCTF.
5. **Contadora (ato externo, gate):** Assina e transmite (é ato dela).
6. **IA, depois do ato:** Ler o recibo e salvar na pasta do cliente.

## Evidência que vai para o pacote

- recibo da DCTF
- print ou relatório do Domínio sem débito no período

## Pare se

- competência de 2025 em diante
- há débito apurado no período (vai para o FIS-45)
- certificado ou erro no programa

## Quando houver contrato do Integra Contador

Para 2025 em diante, serviços DCTFWEB e MIT da API (`fiscal:FIS-KB-019`). Até lá, este checklist é o meio. A troca para a API só entra com o ok da
AC (contrato, certificado e procuração por serviço: `softwares:IC-02`).
