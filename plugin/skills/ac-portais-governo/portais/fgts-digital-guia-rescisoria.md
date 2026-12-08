---
portal: "FGTS Digital"
url: "https://www.gov.br/trabalho-e-emprego/pt-br/servicos/empregador/fgtsdigital"
modo: navegador
login: govbr
saidas: ["guia rescisória em PDF", "relatório da guia em PDF"]
---

# Receita: guia rescisória no FGTS Digital (DP-40)

Base: POP DP-40 da Day. Página do serviço pelo `dp:dp-026`; a tela de entrada
que o POP cita (https://fgtsdigital.sistema.gov.br/portal/login) não tem fonte na
base (LACUNA DE FONTE OFICIAL): a contadora abre o sistema e confirma. A guia rescisória vence até 10 dias do desligamento
(`dp:dp-028`). A multa (40% sem justa causa, 20% no acordo) é conferida antes
com `skills/ac-dp/scripts/calculo_eventos.py rescisao --saldo-fgts`. Competência
até 02/2024 não passa por aqui (SEFIP e GRRF, DP-16 e DP-39).

Login: a contadora entra no FGTS Digital pelo gov.br e deixa a tela inicial
aberta. A IA trabalha no navegador dela, com o login dela.

## Passo a passo

| Passo | Tela / campo | O que preencher | De onde vem |
|---|---|---|---|
| 1 | Tela inicial, Remunerações para fins rescisórios | abrir | contadora |
| 2 | Período de Desligamento | competência do desligamento (MM/AAAA) | entrada.desligamento enviado ao eSocial |
| 3 | Pesquisar, resultado | conferir o empregado e o status Concluído Completo [A VALIDAR: o print mostra 'Concluído, Saldo Rescisório'] | contadora |
| 4 | Editar guia (lápis), valores | comparar com a rescisão do Domínio e com a multa do script | script |
| 5 | Concluir e Enviar para Gestão de Guias | só se os valores baterem | gate |
| 6 | Gestão de Guias, Emissão de Guia Parametrizada | opção Rescisório | contadora |
| 7 | Pesquisar, selecionar o empregado, Adicionar guia | o empregado da rescisão | entrada.rescisão calculada no Domínio |
| 8 | Conferir valores, Avançar | igual ao passo 4 | script |
| 9 | Emitir a guia | com o ok da contadora neste momento | gate |
| 10 | Imprimir relatório em PDF | salvar na pasta do pacote | contadora |

## Depois do ato

Baixar a guia e o relatório em PDF para `Clientes/<cliente>/<AAAA-MM>/DP-40/`. A mensagem ao cliente com valor e vencimento só sai com o ok da contadora.

## Pare se

- S-2299 não validado
- status diferente do esperado (passo 3)
- competência até 02/2024
- valores da guia diferentes do Domínio ou do script
- captcha, login, certificado ou dois fatores

A IA nunca pede, lê, digita ou guarda senha, token ou certificado. Captcha,
login, dois fatores, certificado, erro ou tela diferente da descrita: pare e
chame a contadora.
