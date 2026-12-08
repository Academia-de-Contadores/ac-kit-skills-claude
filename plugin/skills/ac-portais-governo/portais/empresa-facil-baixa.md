---
portal: "Empresa Fácil Paraná (JUCEPAR), baixa; DBE na Redesim só pela contadora"
url: "https://www.empresafacil.pr.gov.br/"
modo: navegador
login: govbr
saidas: ["protocolo do Empresa Fácil", "distrato assinado em PDF", "documento registrado em PDF"]
---

# Receita: baixa de LTDA no Empresa Fácil Paraná (SOC-17)

> **Fontes (conferidas em 30/11/2026):** guia "Extinção de Empresas, LTDA" da JUCEPAR (`societario:PR-06`; guia de 2022 com telas até jul/2021: DBE obrigatório antes de avançar, FCN da baixa isenta de taxa); Manual de protocolo no Empresa Fácil, sistema até fev/2026 (`societario:PR-07`); portal Empresa Fácil (`societario:PR-16`); DBE de baixa no Coletor Nacional (`societario:RFB-10`, CC BY-ND: citado por id e link). As telas abaixo vêm do POP SOC-17 da Day. Tela não descrita aqui: **conferir na primeira execução** com a contadora e atualizar esta receita.

## Quem opera o quê

A baixa tem duas partes, em dois sistemas:

1. **Pedido de baixa do CNPJ (DBE) na Redesim, Coletor Nacional:** é sistema da
   Receita Federal. **Só a contadora opera, sem robô** (`softwares:ECAC-06`,
   item 7.2.2). A IA entrega antes o quadro de dados do DBE e, depois, lê o
   recibo que a contadora salvou na pasta do cliente.
2. **Processo de baixa no Empresa Fácil:** depois do ok da contadora, **a IA
   preenche pelo navegador dela** (navegador integrado do app Claude ou Claude
   in Chrome), com o login dela, seguindo a tabela abaixo.

- **Login e credenciais:** gov.br ou certificado da contadora. A IA nunca pede, lê, digita ou guarda senha, código, token ou certificado.
- **Atos que saem do escritório** (enviar a FCN da baixa, salvar o distrato para assinatura, protocolar): só com o ok da contadora naquele momento.
- **Assinatura do distrato:** cada sócio, com o certificado ou o gov.br dele (SOC-13). A IA não assina.

## Parte 1: DBE na Redesim (a contadora faz)

A IA prepara no pacote o quadro com o que a contadora vai digitar e para:

| Campo do DBE | Valor | De onde vem |
|---|---|---|
| UF, município e natureza jurídica | da empresa | cartão CNPJ e cadastro do cliente |
| Evento | **517 Pedido de baixa** | POP |
| Motivo da baixa | **encerramento por liquidação voluntária**, salvo outro motivo decidido pela contadora | POP e entrevista |
| Representante / preposto | sócio administrador | última alteração contratual |
| QSA | CPF e qualificação de cada sócio, para conferência com a base CNPJ | última alteração contratual |

Depois que a contadora transmitir e salvar o recibo, a IA confere no recibo o
CNPJ, o evento 517 e o número do protocolo (PRN). O acompanhamento do
protocolo na Redesim tem captcha: é da contadora. A IA só segue para a parte 2
quando a contadora disser que o DBE ficou **disponível para a solicitação**.

## Parte 2: baixa no Empresa Fácil, campo a campo

| Passo | Tela / campo | O que preencher | De onde vem |
|---|---|---|---|
| 1 | **Eventos Integrados** → **Baixa de Empresa** | baixa de matriz ou de filial | contadora |
| 2 | **Escolha sua entidade de registro** | **Junta Comercial** | - |
| 3 | **A empresa encontra-se baixada na Receita Federal?** | **Não** | - |
| 4 | **A empresa possui CNPJ perante a Receita Federal?** | **Sim** | - |
| 5 | **Haverá absorção da parte cindida para constituição de empresas?** | **Não** | - |
| 6 | **Identificação da Matriz** | localizar por **CNPJ**, UF **Paraná**, CNPJ da empresa → **Avançar** | cliente.cnpj |
| 7 | **Informe o protocolo** | número do PRN do DBE → **Avançar** | entrada.recibo do DBE de baixa com o número do PRN |
| 8 | **Dados Cadastrais** | comparar com a última alteração contratual; só marcar **Declaro que conferi** se bater → **Avançar** | entrada.última alteração contratual consolidada |
| 9 | Inscrição imobiliária e dados da empresa | inscrição imobiliária; validar → **Avançar** | entrada.inscrição imobiliária |
| 10 | Dados do contador | contador do escritório → **Avançar** | contadora |
| 11 | **Resultado** (**Solicitação concluída com sucesso!**) | anotar o protocolo → **Acompanhar** | - |
| 12 | **Preencher Dados da FCN** | abrir; conferir **Recibo da solicitação** e **Identificação da solicitação** com o recibo do DBE | entrada.recibo do DBE de baixa com o número do PRN |
| 13 | Conferência antes de enviar | mostrar à contadora os dados puxados do DBE lado a lado com o recibo | gate |
| 14 | **Enviar** | só com o ok da contadora | gate |
| 15 | Dados da empresa | conferir e validar → **Avançar** | entrada.última alteração contratual consolidada |
| 16 | Sócios e administradores (duas abas) | dados de cada sócio dos documentos pessoais da pasta do cliente → **Avançar** | entrada.dados e documentos pessoais dos sócios |
| 17 | ITCMD (**Tem transferência de bens ou cotas?**) | **Não** (regra do POP) | - |
| 18 | **Dados Contratuais** | **Responsável guarda livro**: sócio administrador; **A responsabilidade do ativo e passivo da empresa será de todos os sócios?** **Sim**; **Possui valores a restituir aos sócios?** **Não**, salvo outra decisão registrada na entrevista | contadora |
| 19 | **Gerar Contrato Social** | gerar | - |
| 20 | **Escolha o Tipo de Contrato Social** | **Contrato Padrão**, salvo distrato do advogado aprovado pela contadora | contadora |
| 21 | **Coleta de Assinantes** → **Incluir assinante** | dados do contador → **Avançar** | contadora |
| 22 | Assinantes do distrato e **Outros documentos** | só os empresários assinam o distrato; incluir o CRC do contador → **Avançar** | entrada.forma de assinatura de cada sócio |
| 23 | Conferência antes de salvar para assinatura | resumo de sócios, responsável pelo ativo e passivo e assinantes lado a lado com o dossiê | gate |
| 24 | Assinaturas | cada sócio assina (SOC-13); a IA só confere o status | - (SOC-13) |
| 25 | **Protocolar** | só com todas as assinaturas e o ok da contadora | gate |

## Conferência antes de cada clique que sai do escritório

Antes dos passos 14, 23 e 25, a IA mostra à contadora o resumo da tela ao lado
do dossiê e espera o ok. Qualquer diferença: não clicar, registrar a parada no
pacote e chamar a contadora.

## Evidência

Na pasta do pacote (`Clientes/<cliente>/<AAAA-MM>/SOC-17/`): recibo do DBE
(salvo pela contadora), número do PRN, protocolo do Empresa Fácil, distrato com
todas as assinaturas e, depois do deferimento, o documento registrado.

## Quando parar e chamar a contadora

- qualquer passo na Redesim ou em outro sistema da Receita Federal;
- DBE com pendência ou ainda não disponível;
- dados cadastrais diferentes da última alteração contratual;
- captcha, login, dois fatores ou pedido de certificado;
- sócio que não assina ou não tem forma de assinar;
- tela, campo ou botão diferente desta receita (as telas do guia `societario:PR-06` são de 2021);
- erro do portal ou processo em exigência.

## Critério de conclusão (do POP)

Processo de baixa protocolado no Empresa Fácil, com todas as assinaturas
finalizadas.
