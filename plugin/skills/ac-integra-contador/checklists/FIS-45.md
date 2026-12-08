# FIS-45 · Checklist da DCTF com movimento (só retificação até 12/2024)

> Meio do POP FIS-45 (nível A). Enquanto não houver contrato do Integra Contador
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
| arquivo da DCTF original e recibo | pasta do cliente | sim |
| pagamentos da competência (consulta no e-CAC feita pela contadora) | contadora | sim |

## Passos

1. **IA:** Conferir a competência: fato gerador a partir de janeiro de 2025 não vai para a DCTF mensal (extinta); o caso vai para a DCTFWeb com o MIT (`fiscal:FIS-KB-012`, `dp:dp-169`).
2. **IA:** Conferir que existe DCTF original e recibo do período a retificar ({competencia_br}).
3. **IA:** Montar o quadro de débitos (tributo, código, período, valor) contra os pagamentos que a contadora levantou.
4. **IA:** Montar o resumo para a contadora conferir na tela Resumo do programa.
5. **Contadora:** Gera o arquivo do CNPJ {cnpj} ({razao_social}) no Domínio e importa no programa DCTF Mensal.
6. **Contadora:** Consulta os pagamentos no e-CAC e vincula no programa.
7. **Contadora (ato externo, gate):** Confere o Resumo, grava, assina e transmite (é ato dela).
8. **IA, depois do ato:** Ler o recibo da retificação e comparar com o quadro de débitos.
9. **IA, depois do ato:** Salvar recibo e declaração na pasta do cliente.

## Evidência que vai para o pacote

- recibo da DCTF retificadora
- quadro de débitos e pagamentos

## Pare se

- competência de 2025 em diante (usar DCTFWeb e MIT)
- sem a DCTF original
- pagamento não localizado
- certificado, erro ou tela diferente (a contadora resolve)

## Quando houver contrato do Integra Contador

Para 2025 em diante, serviços DCTFWEB e MIT da API (`fiscal:FIS-KB-019`). Até lá, este checklist é o meio. A troca para a API só entra com o ok da
AC (contrato, certificado e procuração por serviço: `softwares:IC-02`).
