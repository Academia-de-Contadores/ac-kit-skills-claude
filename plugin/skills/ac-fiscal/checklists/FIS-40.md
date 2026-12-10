# Checklist FIS-40: autorização de acesso (antiga procuração eletrônica) no e-CAC

**Fora de qualquer automação.** Outorgar, alterar ou revogar autorização de
acesso por robô, script, automação de navegador ou intermediação é vedado (IN
RFB 2.320/2026, art. 13, `comum:RFB-28`; Termo de Uso da RFB, item 7.2.2,
`softwares:ECAC-06`). A IA não clica, não preenche e não valida nada no portal:
explica cada passo, a contadora ou o cliente fazem tudo, e a IA só confere o
resultado que mostrarem.

A IN 2.320/2026 trocou a "procuração eletrônica" pela **Autorização de
Acesso** (com gov.br prata ou ouro) e pela **Solicitação de Procuração Digital**
(sem prata ou ouro, com documentos). Guia do usuário: `comum:RFB-29`; serviço
gov.br: `softwares:ECAC-08`. Os passos do POP da Day (tela antiga) ficam como
referência até a Day conferir a tela nova.

Antes: a IA preenche a ficha a partir do modelo `modelos/FIS-40-pedido-autorizacao.exemplo.csv` (outorgante, procurador, vigência, serviços, nível do gov.br do outorgante) e confere com o cadastro do cliente {cliente.cnpj}.

1. **IA:** confere quem é o outorgante ({cliente.razao_social}, {cliente.cnpj}) e quem é o procurador (CPF ou CNPJ da ficha). Dúvida: parar.
2. **IA:** confere como o outorgante entra: gov.br prata ou ouro (Autorização de Acesso) ou certificado digital. Sem nenhum dos dois, o caminho é a Solicitação de Procuração Digital, com documentos (guia `comum:RFB-29`).
3. **IA:** deixa pronta a mensagem ao cliente com a instrução de como entrar com o gov.br ou o certificado dele; a mensagem só vai com o ok da contadora. Ninguém manda senha ou arquivo de certificado.
4. **Outorgante ou contadora:** abre o serviço "Cadastrar autorização de acesso" (a contadora só com o certificado do outorgante) e informa o procurador da ficha.
5. **Outorgante ou contadora:** vigência da ficha (até 5 anos, `comum:RFB-28`) e serviços da ficha.
6. **IA:** quem está na tela lê o resumo (outorgante, procurador, vigência, serviços); a IA confere com a ficha.
7. **Contadora ou outorgante (ato externo, gate):** com o ok da contadora, confirma o cadastro e conclui ao assinar com o gov.br ou o certificado. A pergunta com a opção "Não" do POP antigo está A VALIDAR: se aparecer, a contadora decide.
8. **Contadora:** consulta a autorização (por outorgante) e salva o comprovante em `Clientes/<cliente>/FIS-40/`.
9. **IA, depois do ato:** confere no comprovante o procurador, a vigência e os serviços.
10. **Contadora (escritório como representante):** valida a autorização na aplicação da Receita em até 30 dias da concessão (IN RFB 2.320/2026, art. 7º, § 2º, `comum:RFB-28`) e salva o comprovante da validação. A IA só lembra o prazo e confere o comprovante.

Pare se: o outorgante não tem gov.br prata ou ouro nem certificado; o procurador da ficha está errado; alguém pedir senha ou arquivo de certificado; a tela estiver diferente; houver autorização antiga ativa (a contadora decide se cancela).
