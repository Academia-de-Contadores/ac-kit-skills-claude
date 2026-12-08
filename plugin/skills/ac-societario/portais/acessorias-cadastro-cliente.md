---
portal: "Acessórias (sistema do escritório)"
url: "https://acessorias.com/"
modo: navegador
login: senha_contadora
saidas: ["lista filtrada das tarefas agendadas", "print do processo recorrente", "confirmação do acesso do cliente"]
---

# Receita: cadastro do cliente no Acessórias (SOC-19)

> **Fontes (conferidas em 30/11/2026):** Acessórias, aplicativo com a marca do escritório e Área VIP (`softwares:ACE-11`) e gestão de processos (`softwares:ACE-05`). As duas são páginas comerciais (licença proprietária: só link e resumo) e **não há central de ajuda aberta** (`softwares/guias/acessorias.md` da base). As telas abaixo vêm do POP SOC-19 da Day. Tela não descrita aqui: **conferir na primeira execução** com a contadora e atualizar esta receita.

## Quem opera

O Acessórias é o sistema do escritório. Depois do ok da contadora, **a IA
preenche o cadastro pelo navegador da contadora** (navegador integrado do app
Claude ou Claude in Chrome), com o login dela, seguindo a ficha de configuração
aprovada.

- **Login:** a contadora entra. A IA nunca pede, lê, digita ou guarda senha, nem a dela nem a do cliente.
- **Senha padrão da Área VIP:** quem passa ao cliente é a contadora, por outro canal. A IA não escreve a senha em mensagem, ficha ou pacote.
- **Atos que saem do escritório** (liberar o aplicativo e mandar a mensagem de boas-vindas ao cliente): só com o ok da contadora.
- **Acessórias MCP (beta, `softwares:ACE-14`):** usa o token da API do escritório, que vale como senha. Fora desta receita até a AC decidir.

## Ficha de configuração (a IA prepara antes)

| Bloco | O que entra | De onde vem |
|---|---|---|
| Documentos a anexar | contrato social, alvará (ou dispensa), cartão CNPJ, inscrição estadual | pasta do cliente |
| Tarefas agendadas | nome, departamento, dia, mês e "lembrar em" de cada vencimento que se repete todo ano | entrevista e documentos (validade do certificado, licenças) |
| Processo recorrente | processo, dia de início, gestor, criar no mês atual, para quem (empresa ou tag) | contadora |
| Aplicativo | Área VIP, Android ou Apple; e-mail de cadastro do cliente | cliente |

Data de vencimento sem documento que a comprove: a linha fica "a confirmar" e a
tarefa não é criada.

## Cadastrar, campo a campo

| Passo | Tela / campo | O que preencher | De onde vem |
|---|---|---|---|
| 1 | Cadastro da empresa → ícone **Clips** | anexar cada documento → **Anexar** → **Salvar** | entrada.arquivos da empresa para anexar |
| 2 | **Empresa** → procurar a empresa → **Filtrar** | abrir a empresa | cliente.razao_social |
| 3 | Ícone amarelo de tarefa agendada → aba **Tarefas agendadas** | uma tarefa por vencimento | entrada.datas de vencimento recorrentes |
| 4 | **Nome da tarefa** | ex.: Renovação de certificado digital | entrada.datas de vencimento recorrentes |
| 5 | **Tempo** | **0** (repete todo ano) | - |
| 6 | **Departamento** | o da tarefa (ex.: Certificado Digital) | entrada.datas de vencimento recorrentes |
| 7 | **Dia** e **Mês** | dia e mês do vencimento | entrada.datas de vencimento recorrentes |
| 8 | **Ano** | **0, todos** | - |
| 9 | **Lembrar em** | dias antes, decididos pela contadora (o POP dá 20 como exemplo) | contadora |
| 10 | Conferência | filtro **Somente tarefas agendadas** → **Filtrar**: comparar a lista com a ficha | - |
| 11 | **Gestão de processos** → **(+)** → setas em círculo | abrir a configuração de processo recorrente | - |
| 12 | **Processo a ser configurado** | Rotina Contábil | - |
| 13 | **Qual dia inicia** | dia da ficha (o POP usa todo dia 15) | contadora |
| 14 | **Gestor do processo** | colaborador responsável | entrada.nome do gestor do processo e a tag do cliente |
| 15 | **Criar no mês atual** | Sim | - |
| 16 | **Configurar para** | a empresa ou a tag do cliente | entrada.nome do gestor do processo e a tag do cliente |
| 17 | **Sistema** → **Aplicativo e Área VIP** → **Área VIP e App** | conferir os links personalizados do escritório (não mexer sem pedido) | - |
| 18 | E-mail do cliente no cadastro da empresa | conferir que é o da ficha | entrada.e-mail de cadastro do cliente |
| 19 | Conferência antes de liberar | resumo do cadastro (documentos, tarefas, processo, e-mail) ao lado da ficha | gate |
| 20 | Mensagem de boas-vindas | montar com o modelo abaixo e esperar o ok | gate |

App Apple: o POP diz que tem taxa anual em dólar e que precisa ser ativado
pelo escritório. Decisão da contadora; a IA não ativa.

## Modelo da mensagem de boas-vindas

```
Olá, {{nome_contato}}! A {{razao_social}} já está no nosso aplicativo.

Pelo computador: {{link_area_vip_do_escritorio}}
Entre com o seu e-mail {{email_cadastro}}. A senha inicial a gente te passa
separadamente, e no primeiro acesso o sistema pede para você criar a sua.

No calendário você vê os documentos que enviamos e as guias com vencimento;
pela aba Solicitações você fala com a gente (as solicitações ficam no
aplicativo, não vão por e-mail).
```

`link_area_vip_do_escritorio` vem do cadastro do escritório (aba **Área VIP e
App**), nunca de um exemplo.

## Evidência

Na pasta do pacote (`Clientes/<cliente>/<AAAA-MM>/SOC-19/`): ficha de
configuração aprovada, lista das tarefas agendadas filtrada, print do processo
recorrente e confirmação de que o cliente acessou.

## Quando parar e chamar a contadora

- login, dois fatores ou qualquer pedido de senha;
- falta o e-mail do cliente;
- data de vencimento sem documento ou duvidosa;
- documento da empresa vencido ou ilegível;
- tela, campo ou botão diferente desta receita;
- empresa já cadastrada com dados diferentes (cliente com várias empresas).
