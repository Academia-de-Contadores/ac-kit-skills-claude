---
portal: "Prefeitura de São José dos Pinhais, ISS Online (histórico, não automatizar)"
url: "https://nfe.sjp.pr.gov.br/servicos/issOnline2/"
modo: guiado
login: senha_contadora
saidas: ["XML da NFS-e emitida pela contadora (só no caso de exceção)"]
---
# Receita: emissão no ISS Online de São José dos Pinhais (POP FIS-62, histórico)

> **Não automatizar (30/11/2026).** São José dos Pinhais é aderente ao Emissor
> Nacional com convênio ativo desde 31/12/2025 (`fiscal:FIS-KB-024`) e o
> Simples emite só pelo Emissor Nacional desde 01/11/2026 (Res. CGSN 191/2026,
> `comum:RFB-23`). **Nota nova segue o FIS-63** (`emissor-nacional.md`). Esta
> receita existe para a IA reconhecer o pedido, redirecionar e, se a contadora
> confirmar um caso que ainda exige o sistema municipal, preparar o quadro para
> ela emitir sozinha.

Base: POP FIS-62 "Emissão de notas fiscais de serviço em São José dos Pinhais"
(Central de Processos, Controle Pronto; Aula 13). Legislação e manual do ISS
de São José dos Pinhais ainda não estão na base (`fiscal:FIS-KB-049` não aberta).

## Quem opera

**Ninguém pela IA.** O POP diz para não automatizar. A IA:

1. responde que a emissão nova é pelo Emissor Nacional e oferece o FIS-63;
2. se a contadora disser que o caso exige o ISS Online, monta o quadro abaixo
   com os dados do pedido e do cadastro e ela emite.

A IA nunca pede, lê, digita ou guarda inscrição e senha de acesso.

## Quadro para a contadora (modo manual)

| Passo | Tela / campo | O que preencher | De onde vem |
|---|---|---|---|
| 1 | https://nfe.sjp.pr.gov.br/servicos/issOnline2/ | **Tipo de Acesso** "Inscrição Municipal - IM", **Inscrição Municipal**, **Senha**, **Entrar** | contadora |
| 2 | menu **Nota Fiscal** → **Emitir NFS-e** | clicar | — |
| 3 | **Selecione o Tomador de Serviços** | **Tipo** e documento → **Buscar Tomador** | entrada.pedido |
| 4 | **Dados do Tomador Selecionado** | conferir razão social, CNPJ, IE, IM, endereço, telefone, e-mail | entrada.pedido, cliente.cnpj |
| 5 | **Lista de Atividades da Empresa** | atividade do serviço, decidida pela contadora | contadora |
| 6 | **Discriminação da Prestação de Serviço** | descrição do pedido | entrada.pedido |
| 7 | **Valores da Nota** → **Vlr Serviços R$** | valor; deduções e retenções só com decisão da contadora | entrada.pedido, contadora |
| 8 | **Totalizadores da Nota** → **Alíquota** | alíquota decidida pela contadora | contadora |
| 9 | **Confirmar a Nota Fiscal** | a contadora, depois do ok dela no resumo | gate |

## Pare se

- o cliente for do Simples ou MEI (Emissor Nacional: FIS-63 ou FIS-59);
- o cliente não tiver serviço no cadastro (não há o que emitir);
- a contadora não confirmar por escrito que o caso exige o ISS Online;
- o portal recusar a emissão ou mostrar aviso de migração.

## Critério de conclusão (do POP)

A nota fiscal foi confirmada (emitida). Para a skill: na regra, o pedido foi
redirecionado ao FIS-63; no caso de exceção, a contadora emitiu e salvou o XML
na pasta do cliente.
