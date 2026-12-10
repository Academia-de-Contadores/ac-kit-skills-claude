# FIS-33 · Checklist do DARF no Sicalc (PIS, Cofins, CSLL, IRPJ e retenções de PJ a PJ)

> Meio do POP FIS-33 (nível A). Enquanto não houver contrato do Integra Contador
> (Serpro), quem faz o ato no sistema da Receita é a contadora, com o login dela
> (ou o cliente, com o dele). A IA prepara, confere antes e depois e monta o
> pacote. Ela não abre o Sicalc, não clica, não digita e não lê tela logada:
> sistemas da Receita Federal ficam sem automação (IN RFB 2.320/2026, art. 13,
> `comum:RFB-28`; Termo de Uso da RFB, item 7.2.2, `softwares:ECAC-06`).
> A IA nunca pede, lê, digita ou guarda senha, código de acesso ou certificado.

## O que pedir antes

| O que | De onde vem | Obrigatório |
|---|---|---|
| nota fiscal de serviço (PDF ou XML) com número, data e valor | cliente ou portal da prefeitura | sim |
| CNPJ do contribuinte | cadastro do cliente | sim |
| tributo e código de receita | apuração do mês (Domínio) ou retenção destacada na nota | sim |
| período de apuração e valor principal já calculado | apuração do mês (Domínio) | sim |

## Passos

1. **IA:** Conferir na nota o valor da retenção ou a base usada na apuração.
2. **IA:** Conferir o código de receita contra a lista do POP: PIS 8109-02, Cofins 2172-01, CSLL 2372-01, contribuições de PJ a PJ 5952-07. O código 1708-06 é do IRRF sobre serviços prestados por PJ, não do IRPJ (o POP foi corrigido em 10/12/2026): a IA só usa esse código para a retenção do IRRF, com a contadora conferindo.
   Pagamento a partir de 01/01/2027: não há mais retenção de PIS e Cofins, só CSLL de 1% e o IRRF (LC 214/2025, art. 509, `fiscal:FIS-KB-112`); o código da CSLL retida sozinha ainda não está na base (LACUNA DE FONTE OFICIAL): parar e a contadora confere. Retenção com fato gerador desde jan/2024 vai no R-4020 da EFD-Reinf e o DARF sai da DCTFWeb.
3. **IA:** Conferir que o valor é de no mínimo R$ 10,00 (aviso do Sicalc no POP); abaixo disso, a contadora decide se acumula.
4. **IA:** Montar a observação do DARF: `DARF REF NFS <número da nota>`.
5. **IA:** Lembrar a contadora de olhar se o débito não está em Dívida Ativa (aviso do Sicalc no POP) antes do cálculo no Sicalc.
6. **Contadora:** Abre o Sicalc, marca Pessoa Jurídica e informa o CNPJ {cnpj} ({razao_social}) (o Sicalc pede a verificação Sou humano).
7. **Contadora:** Preenche observação, código de receita, período {competencia_br} e valor principal; clica em Calcular.
8. **Contadora (ato externo, gate):** Seleciona a guia, clica em Emitir Darf e salva como `DARF REF NFS <número>`.
9. **IA, depois do ato:** Ler o PDF: CNPJ, código de receita, período, valor principal e vencimento batem com o pedido.
10. **IA, depois do ato:** Registrar a guia na lista de pagamentos do mês do cliente.
11. **IA, depois do ato:** Mensagem ao cliente só depois do ok da contadora.

## Evidência que vai para o pacote

- PDF do DARF salvo com o nome padronizado
- linha na lista de guias do mês com código, período e valor

## Pare se

- código de receita em dúvida (inclusive o 1708-06 do POP)
- valor abaixo de R$ 10,00
- débito em Dívida Ativa
- o Sicalc pede captcha ou mostra tela diferente (a contadora resolve)

## Quando houver contrato do Integra Contador

Serviço SICALC da API (`fiscal:FIS-KB-019`). Até lá, este checklist é o meio. A troca para a API só entra com o ok da
AC (contrato, certificado e procuração por serviço: `softwares:IC-02`).
