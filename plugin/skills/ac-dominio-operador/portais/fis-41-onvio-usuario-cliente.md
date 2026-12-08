---
portal: "Onvio, Portal do Cliente (Configurações > Usuários de Clientes)"
url: "https://onvio.com.br/staff/#/dashboard-core-center"
modo: guiado
login: senha_contadora
saidas: ["registro do usuário e do convite (print ou anotação na ficha do cliente)"]
---
# Receita: usuário do cliente no Portal do Cliente Onvio (POP FIS-41)

Base: POP FIS-41 "Cadastro do cliente no Portal do Cliente Onvio". Soluções
do Onvio: cadastrar usuário de cliente (`softwares:ONV-20`), habilitar empresa
no Portal do Cliente (`softwares:ONV-17`), usuário com e-mail já usado
(`softwares:ONV-38`) e dois fatores (`softwares:ONV-35`), vistas só pelo
título na base. A tela do Onvio não é automatizada (sem API aberta e termos de
uso não lidos: LACUNA DE FONTE OFICIAL, ver `references/dominio.md`).

## Quem opera

**Modo guiado: a contadora clica**, com o login dela no Onvio e o segundo
fator. A IA prepara a ficha do usuário, lê o passo a passo, confere o que a
contadora mostra e redige o aviso ao cliente. A IA nunca pede, lê, digita ou
guarda senha ou código.

## Antes de entrar (a IA prepara)

| O que | De onde vem |
|---|---|
| Nome, CPF, telefone e e-mail do responsável | entrada.usuario (modelo `modelos/FIS-41-usuario-portal.exemplo.csv` da ac-fiscal) |
| Empresa (razão social e CNPJ) já cadastrada no Domínio com o Portal do Cliente | cliente.razao_social, cliente.cnpj |
| Departamentos a liberar (o POP marca A VALIDAR) | contadora |

## Cadastrar, passo a passo (a contadora clica)

| Passo | Tela / campo | O que preencher | De onde vem |
|---|---|---|---|
| 1 | Onvio (login e segundo fator) | a contadora entra | contadora |
| 2 | menu (barrinhas) → **Minhas aplicações** → **Portal do Cliente** | a contadora clica | contadora |
| 3 | **Configurações** → **Usuários de Clientes** → **Novo Usuário** | a contadora clica | contadora |
| 4 | aba **1 Geral**: **Nome**, **CPF**, **Telefone**, **E-mail de contato** | dados do responsável | entrada.usuario |
| 5 | **Acesso ao Portal do Cliente** → **Ativar** | a contadora clica | contadora |
| 6 | aba **2 Departamentos** | os departamentos que a contadora definiu | contadora |
| 7 | aba **3 Clientes** | só a empresa do cliente | cliente.razao_social |
| 8 | aba **4 Permissões** | só **Habilitar a Manifestação de NF-e** → **Avançar** | — |
| 9 | aba **5 Notificações** | as duas primeiras (trâmites e documentos publicados); CND e BOX-e desligadas | — |
| 10 | gate | a contadora revê a ficha e decide mandar o convite | gate |
| 11 | **Enviar um convite** → **Envie agora** (ou **Concluir**) | a contadora clica | contadora |
| 12 | aviso ao cliente | mandar a mensagem que a IA redigiu, depois do ok | contadora |

## Evidência

- Ficha do usuário (sem senha), data do convite e print ou anotação na ficha
  do cliente.

## Pare se

- a empresa não está no Domínio com o Portal do Cliente marcado (FIS-39);
- o e-mail ou o CPF estão em dúvida, ou o e-mail já é usado por outro usuário;
- os departamentos não estão definidos;
- a tela pedir segundo fator ou estiver diferente desta receita (a contadora resolve).

## Critério de conclusão (do POP)

Cadastro concluído e cliente avisado de que vai receber o e-mail para acessar
o portal.
