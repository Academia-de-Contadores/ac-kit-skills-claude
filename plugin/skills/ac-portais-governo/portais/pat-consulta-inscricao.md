---
portal: "PAT, Programa de Alimentação do Trabalhador (MTE)"
url: "https://www.gov.br/trabalho-e-emprego/pt-br/servicos/empregador/programa-de-alimentacao-do-trabalhador-pat"
modo: navegador
login: senha_contadora
saidas: ["consulta da inscrição em PDF", "comprovante de inscrição em PDF"]
---

# Receita: consulta e inscrição no PAT (DP-22)

Base: POP DP-22 da Day (material antigo). Página do programa pelo
`dp:dp-049`; o endereço do sistema de inscrição não tem fonte na base
(LACUNA DE FONTE OFICIAL): o POP cita o endereço antigo
http://www.trabalho.gov.br/sistemas/patnet/. O MTE fez o Novo PAT com
recadastro obrigatório das beneficiárias (`dp:dp-049`): se a tela for
diferente desta receita, pare.

Login: a contadora entra com o CPF e a senha cadastrada dela (ou do
responsável) e deixa a tela aberta. A IA não recebe, não lê e não digita a
senha nem o código de segurança.

## Passo a passo

| Passo | Tela / campo | O que preencher | De onde vem |
|---|---|---|---|
| 1 | Tela inicial do sistema do PAT | a contadora entra com o login dela | contadora |
| 2 | Menu Beneficiária, Consultar/Alterar | abrir | contadora |
| 3 | Tipo CNPJ (Matriz), CEI ou CNO; número; Pesquisar | CNPJ da matriz | cliente.cnpj |
| 4 | Resultado da pesquisa | inscrita e ativa, inscrita e inativa ou 'CNPJ ou CNO não inscrito!'; salvar a tela em PDF | contadora |
| 5 | Menu Beneficiária, Inscrição | só se não estiver inscrita e o cliente decidiu inscrever | gate |
| 6 | 1ª tela, Dados da Empresa: CNPJ da matriz, Próximo, OK no aviso | CNPJ da matriz; atualizar os dados que o sistema trouxer | cliente.cnpj |
| 7 | 2ª tela, Execução do Programa: matriz, total de beneficiados, faixas até e acima de 5 SM, modalidade | uma linha por CNPJ | entrada.total de trabalhadores por CNPJ e por faixa salarial |
| 8 | Adicionar Prestadora: registro no PAT, Consultar, Inserir, Qt/dia | fornecedora e refeições por dia (almoço ou jantar) | entrada.fornecedora com registro no PAT |
| 9 | Incluir; filiais, se houver; Próximo | repetir para cada filial | entrada.total de trabalhadores por CNPJ e por faixa salarial |
| 10 | 3ª tela, Responsável da Empresa [A VALIDAR: não está no PDF do POP; o DP-17 mostra termo e código de segurança] | a contadora lê o termo e digita o código de segurança | contadora |
| 11 | Incluir Inscrição | com o ok da contadora naquele momento | gate |
| 12 | Comprovante | imprimir em PDF e salvar na pasta do cliente | contadora |

## Depois do ato

Salvar a consulta ou o comprovante em PDF em `Clientes/<cliente>/<AAAA-MM>/DP-22/`. O comprovante fica também na empresa, à disposição da fiscalização.

## Pare se

- tela ou endereço diferente do material (Novo PAT)
- 3ª tela diferente do DP-17
- CNPJ não inscrito e cliente sem decisão de inscrever
- fornecedora sem registro no PAT
- captcha, código de segurança, login ou dois fatores

A IA nunca pede, lê, digita ou guarda senha, token ou certificado. Captcha,
login, dois fatores, certificado, erro ou tela diferente da descrita: pare e
chame a contadora.
