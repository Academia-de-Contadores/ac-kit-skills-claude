---
portal: "Conectividade Social da Caixa e aplicativo GRRF (legado)"
url: "https://conectividadesocialv2.caixa.gov.br/sicns/"
modo: guiado
login: certificado
saidas: ["extrato para fins rescisórios", "arquivo da GRRF", "guia da multa em PDF"]
---

# Receita: guia da multa do FGTS pela GRRF (DP-39, legado)

**Processo legado.** A GRRF e a Conectividade Social valem só para
desligamento em competência até **02/2024** (`dp:dp-168`). De 03/2024 em diante,
a guia rescisória sai pelo FGTS Digital (`dp:dp-028`): **pare e siga o DP-40**
(`portais/fgts-digital-guia-rescisoria.md`).

Modo guiado: o fluxo usa navegador antigo e o aplicativo GRRF no computador da
contadora. A IA prepara o quadro e confere os valores; quem clica é a contadora.

## Passo a passo

| Passo | Tela / campo | O que preencher | De onde vem |
|---|---|---|---|
| 1 | Conectividade Social, certificado do cliente, Empregador | abrir com o certificado do cliente | contadora |
| 2 | Solicitar Extrato para Fins Rescisórios | base da conta e PIS do colaborador | entrada.número do PIS do colaborador |
| 3 | Caixa Postal, Caixa de Entrada (no dia seguinte) | baixar o extrato | contadora |
| 4 | Domínio, Relatórios, Guias, GRRF Eletrônica | colaborador e data de pagamento (10 dias do desligamento: conferir com o script) | script |
| 5 | GRRF, Importar arquivo, Funcionário, Dados financeiros | Valor base para fins rescisórios = saldo do extrato | entrada.extrato do FGTS para fins rescisórios |
| 6 | Marcar participação, Simulação, Fechamento | conferir a multa com o script | script |
| 7 | Caixa Postal, Nova Mensagem, Envio de arquivo GRRF | estado e município do empregador, arquivo da GRRF | cliente.municipio |
| 8 | Enviar | com o ok da contadora | gate |

## Depois do ato

Salvar a guia na pasta da rescisão e mandar ao empregador com o ok da contadora.

## Pare se

- desligamento em competência 03/2024 ou depois (usar o DP-40)
- extrato rescisório ainda indisponível
- valor base diferente do extrato
- data de pagamento fora dos 10 dias
- certificado indisponível

A IA nunca pede, lê, digita ou guarda senha, token ou certificado. Captcha,
login, dois fatores, certificado, erro ou tela diferente da descrita: pare e
chame a contadora.
