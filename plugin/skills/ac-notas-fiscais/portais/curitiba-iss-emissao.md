---
portal: "Prefeitura de Curitiba, sistema antigo de NFS-e (histórico, não automatizar)"
url: "https://www.curitiba.pr.gov.br"
modo: guiado
login: senha_contadora
saidas: ["XML da NFS-e emitida pela contadora (só no caso de exceção)"]
---
# Receita: emissão no sistema antigo de NFS-e de Curitiba (POP FIS-61, histórico)

> **Não automatizar (30/11/2026).** Curitiba é aderente ao Emissor Nacional com
> convênio ativo (`fiscal:FIS-KB-024`), migrou a emissão para ele (aviso do
> POP) e o Simples emite só pelo Emissor Nacional desde 01/11/2026 (Res. CGSN
> 191/2026, `comum:RFB-23`). **Nota nova segue o FIS-63** (`emissor-nacional.md`).
> Esta receita existe para a IA reconhecer o pedido, redirecionar e, se a
> contadora confirmar um caso que ainda exige o sistema municipal, preparar o
> quadro para ela emitir sozinha.

Base: POP FIS-61 "Emissão de notas fiscais de serviço em Curitiba" (Central de
Processos, Controle Pronto; Aula 13). Legislação do ISS de Curitiba:
`fiscal:FIS-KB-010` (índice da página de legislação tributária).

## Quem opera

**Ninguém pela IA.** A tela tem "Não sou um robô" (captcha) e o POP diz para
não automatizar. A IA:

1. responde que a emissão nova é pelo Emissor Nacional e oferece o FIS-63;
2. se a contadora disser que o caso exige o sistema municipal, monta o quadro
   abaixo com os dados do pedido e do cadastro e ela emite.

A IA nunca pede, lê, digita ou guarda usuário, senha ou captcha.

## Quadro para a contadora (modo manual)

| Passo | Tela / campo | O que preencher | De onde vem |
|---|---|---|---|
| 1 | https://www.curitiba.pr.gov.br → **Acesso ao Sistema** | Usuário, Senha, caracteres de validação, **Entrar** | contadora |
| 2 | **NFS-e** (aba ao lado de "Dedução") | clicar | — |
| 3 | **Emitir NFS-e** | clicar | — |
| 4 | **Definir Tomador** | **Tomador Identificado** ou **Tomador Não Identificado** → **Próximo** | entrada.pedido |
| 5 | **Dados Reservado de Tomador** | escolher o tomador (campo **Pesquisar**) ou adicionar novo | entrada.pedido |
| 6 | **Alíquota**, **Discriminação do Serviço**, atividade (**Alterar Atividade**) | alíquota e atividade decididas pela contadora; descrição do pedido | contadora, entrada.pedido |
| 7 | **Definir Valores e Impostos** → **Valor do Serviço** | valor; **Desconto Incondicionado** e **Impostos Federais Retidos na Fonte** só com decisão da contadora | entrada.pedido, contadora |
| 8 | **Não sou um robô** → **Emitir NFS-e** | a contadora, depois do ok dela no resumo | gate |

## Pare se

- o cliente for do Simples ou MEI (Emissor Nacional: FIS-63 ou FIS-59);
- a contadora não confirmar por escrito que o caso exige o sistema municipal;
- o portal recusar a emissão ou mostrar aviso de migração.

## Critério de conclusão (do POP)

A NFS-e foi emitida. Para a skill: na regra, o pedido foi redirecionado ao
FIS-63; no caso de exceção, a contadora emitiu e salvou o XML na pasta do
cliente.
