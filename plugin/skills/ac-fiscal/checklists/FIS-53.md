# Checklist FIS-53: cópia da declaração do IRPF no e-CAC

**Sistema da Receita Federal: a contadora faz tudo.** A IA não entra no e-CAC
(IN RFB 2.320/2026, art. 13, `comum:RFB-28`; Termo de Uso da RFB, item 7.2.2,
`softwares:ECAC-06`). Serviço "Cópia de Declaração" pelo nome na lista do e-CAC
(`softwares:ECAC-04`). A IA confere o pedido, lê os passos, renomeia o PDF e
redige a mensagem ao cliente.

Antes: a IA preenche o pedido a partir do modelo `modelos/FIS-53-pedido-copia-irpf.exemplo.csv` (CPF, nome, ano-calendário, exercício, finalidade, acesso) e confere se há procuração ativa ou e-CPF.

1. **Contadora:** entra no e-CAC com o certificado dela e muda o perfil para o CPF do cliente (procuração), ou o cliente entra com o e-CPF dele.
2. **Contadora:** abre **Meu Imposto de Renda (Extrato da DIRPF)**.
3. **Contadora:** escolhe a aba do exercício pedido ({dados.exercicio}) e lê para a IA a situação da declaração.
4. **IA:** situação diferente de processada, ou declaração com pendência: parar; a contadora decide.
5. **Contadora:** clica **Cópia da Declaração** (em **Declarações** ou no grupo **Documentos**) e salva o PDF.
6. **IA, depois do ato:** confere no PDF o CPF, o nome e o exercício, renomeia como `IRPF-{dados.exercicio}-copia-<nome do cliente>.pdf` e deixa pronta a mensagem ao cliente.
7. **Contadora (ato externo, gate):** revê o arquivo e a mensagem e decide enviar ao cliente.

Pare se: não há procuração nem e-CPF (pedir a autorização de acesso, FIS-40); a declaração do ano não aparece; alguém pedir a senha do gov.br do cliente.
