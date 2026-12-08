# Modelo DP-17: formulário de adesão ao PAT (empresa beneficiária)

> Meio do POP DP-17 (nível E1). A IA preenche o quadro das três telas com os
> dados do cliente; a contadora confere e digita no sistema do PAT com o login
> dela. O material do POP é antigo (PAT 4.0) e o MTE fez o Novo PAT com
> recadastro (`dp:dp-049`): se a tela for diferente, pare. A IA nunca pede,
> lê ou digita senha nem código de segurança.

## 1ª tela: Dados da Empresa

| Campo | Valor | De onde vem |
|---|---|---|
| CNPJ da matriz | {{cnpj_matriz}} | cliente.cnpj |
| Razão social, endereço e contato | {{dados_empresa}} | cartão CNPJ |
| Participante do Simples | {{simples}} | cliente.regime |

## 2ª tela: Execução do Programa (uma linha por CNPJ)

| CNPJ | Matriz ou filial | Trabalhadores beneficiados | Até 5 SM | Acima de 5 SM | Modalidade | Fornecedora (registro no PAT) | Refeições por dia | Almoço ou jantar |
|---|---|---|---|---|---|---|---|---|
| {{cnpj}} | {{tipo}} | {{trabalhadores}} | {{ate_5_sm}} | {{acima_5_sm}} | {{modalidade}} | {{fornecedora}} ({{registro}}) | {{refeicoes_dia}} | {{refeicao}} |

Conferências: a soma das faixas é igual ao total de beneficiados de cada CNPJ; toda
fornecedora tem registro no PAT; todas as modalidades são refeição principal (almoço ou
jantar).

## 3ª tela: Responsável da Empresa

| Campo | Valor | De onde vem |
|---|---|---|
| Nome, CPF e e-mail do responsável | preenchidos pelo sistema com o login | contadora |
| Termo de Responsabilidade | a contadora lê e aceita | contadora |
| Código de segurança e Incluir Inscrição | a contadora digita e inclui, com o ok dela | gate |

Depois: imprimir o comprovante em PDF e guardar na pasta do cliente. O comprovante fica
também na empresa (matriz e filiais), à disposição da fiscalização.

## De onde vem cada campo

| Campo | Origem |
|---|---|
| `cnpj_matriz`, `dados_empresa` | cartão CNPJ do cliente |
| `trabalhadores`, `ate_5_sm`, `acima_5_sm` | planilha do cliente (modelo DP-17-pat-trabalhadores) |
| `modalidade`, `fornecedora`, `registro`, `refeicoes_dia`, `refeicao` | contrato do cliente com a fornecedora |
