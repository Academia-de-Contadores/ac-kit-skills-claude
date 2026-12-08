---
portal: "Empresa Fácil Paraná (JUCEPAR)"
url: "https://www.empresafacil.pr.gov.br/"
modo: navegador
login: govbr
saidas: ["número do PRP e resultado da viabilidade", "recibo da FCN", "guia da taxa da Junta em PDF", "número do protocolo", "contrato social registrado em PDF"]
---

# Receita: abertura de LTDA no Empresa Fácil Paraná (SOC-12)

> **Fontes (conferidas em 30/11/2026):** portal Empresa Fácil PR (`societario:PR-16`, aplicação com login gov.br; a página inicial não devolve texto, então as telas abaixo vêm do POP SOC-12 da Day); Manual de protocolo de processos no Empresa Fácil, sistema até fev/2026 (`societario:PR-07`); natodigital e assinatura eletrônica (`societario:PR-03`); regime e CNPJ no MAT depois do deferimento (`societario:RFB-11`). Telas não descritas no POP nem nessas fontes: **conferir na primeira execução** com a contadora e atualizar esta receita.

## Quem opera o portal

Depois do ok da contadora, **a IA preenche o Empresa Fácil pelo navegador da
contadora** (navegador integrado do app Claude ou Claude in Chrome), no
computador dela e com o login dela, seguindo o dossiê gerado por
`skills/ac-societario/scripts/montar_abertura.py` (`dossie-abertura.md`,
`minuta-contrato-social.md`, `abertura.json`).

- **Login:** gov.br da contadora ou certificado digital da contabilidade ou da contadora. A IA nunca pede, lê, digita ou guarda senha, código de dois fatores, token ou certificado.
- **Atos que saem do escritório** (salvar a viabilidade, transmitir a FCN, gerar a taxa, salvar o contrato para assinatura, protocolar): cada um só com o ok da contadora naquele momento, depois de conferir a tela com o dossiê.
- **Assinatura:** quem assina é cada sócio, com o gov.br dele (prata ou ouro) ou com o certificado dele (SOC-13). A IA não assina por ninguém.
- **Portais da Receita Federal** (CNPJ no MAT, e-CAC): só a contadora, sem robô (`softwares:ECAC-06`, item 7.2.2; `comum:RFB-28`, art. 13). Esta receita para no deferimento da Junta.
- **Modo manual de reserva:** o próprio dossiê serve de roteiro para a contadora digitar sozinha, na mesma ordem desta tabela.

Endereço: https://www.empresafacil.pr.gov.br/

## Login (a contadora faz)

A contadora entra com o gov.br dela ou com o certificado digital. A IA só
começa quando a tela inicial com **Eventos Integrados** estiver aberta.

## Abrir a empresa, campo a campo

| Passo | Tela / campo | O que preencher | De onde vem |
|---|---|---|---|
| 1 | **Eventos Integrados** → **Abertura de Empresa** | abrir o evento | - |
| 2 | **Identificação** → entidade de registro | **Junta Comercial** | - |
| 3 | **Esse processo será utilizado somente para atualização de dados cadastrais na Receita Federal do Brasil?** | **Não** | - |
| 4 | **Identificação da Matriz** | município e natureza jurídica (206-2 para LTDA) | script (dossie-abertura.md, seção 1) |
| 5 | Aviso do Balcão Único (dispensa do DBE na abertura) | **Ciente** | - |
| 6 | Dados do solicitante | contador solicitante | script (dossie-abertura.md, seção 2) |
| 7 | Dados da empresa (campos com \*) | ESC: **Não** (o piloto não monta Empresa Simples de Crédito); **Enquadramento** ME, EPP ou Demais; enquadramento em cláusula contratual; autorização para usar o nome; capital de empresa cindida: **Não** | script (dossie-abertura.md, seções 1 e 4) |
| 8 | **Consulta de viabilidade** → CPF do quadro societário | CPF de cada sócio → **Adicionar Sócio** | entrada.ficha da abertura em JSON |
| 9 | **Denominação / Firma social pretendida** | primeira opção de nome → **Verificar disponibilidade**; se não passar, a segunda e a terceira. Pergunta da resolução 61 da CGSIM (CNPJ como nome): como está na ficha (decisão da contadora); sem resposta na ficha, parar | script (dossie-abertura.md, seção 1) |
| 10 | Endereço da empresa | natureza do imóvel, indicação fiscal (**Buscar Sublotes**), CEP, logradouro, número, bairro, complemento, área do imóvel e do estabelecimento, autorização de uso do solo | script (dossie-abertura.md, seção 1) |
| 11 | **Objeto da Empresa** e **Objeto do Estabelecimento** | objeto da minuta, copiado do CNAE (nunca "não especificado anteriormente") | script (minuta-contrato-social.md e dossie-abertura.md, seção 1) |
| 12 | CNAEs e **Exerce atividade no endereço informado?** | principal e secundários da tabela; resposta da ficha | script (dossie-abertura.md, seção 1) |
| 13 | **Tipo de Unidade** e **Forma de Atuação** | os da ficha (definidos pela contadora) | script (dossie-abertura.md, seção 1) |
| 14 | Dados complementares | inócuo ou virtual, residência, pavimentos, pessoas, subsolo, inflamável e GLP | entrada.ficha da abertura em JSON |
| 15 | Perguntas complementares | as 8 respostas da lista "Perguntas complementares da viabilidade" | script (dossie-abertura.md, seção 1) |
| 16 | Conferência antes de salvar | comparar nome, endereço, CNAEs, objeto, tipo de unidade e respostas com o dossiê; divergência = não salvar e chamar a contadora | gate |
| 17 | **Salvar** a viabilidade | só com o ok da contadora; anotar o número do **PRP** | gate |
| 18 | Acompanhar a viabilidade | **Deferida**: seguir. Indeferida ou com exigência: parar e devolver o motivo à contadora | - |
| 19 | **Ficha de Cadastro Nacional (FCN)** → **Preencher Dados da FCN** | abrir | - |
| 20 | Capital e início das atividades | capital, capital integralizado, datas de integralização, quantidade de quotas, data de assinatura, início e término das atividades | script (dossie-abertura.md, seção 2) |
| 21 | Contato | homepage, e-mail e telefone que vão constar no CNPJ; garantia sobre direitos ou bens: **Não**, salvo a ficha | script (dossie-abertura.md, seção 2) |
| 22 | **Quadro de Integrantes** → **Lista de Sócios** | condição, valor, percentual, quotas e data de ingresso de cada sócio → **Salvar Qualificação** → **Salvar** | script (dossie-abertura.md, tabela de sócios) |
| 23 | **Lista de Administradores** → **Adicionar Administrador** | condição, cargo e início do mandato dos sócios que administram | script (dossie-abertura.md, tabela de sócios) |
| 24 | **Avançar** | se o portal voltar com erro, ler o motivo e parar | - |
| 25 | **Responsável legal e Contabilista** | CPF, nome, telefone e e-mail; ITCMD (**Tem transferência de bens ou cotas?**): **Não** (o piloto só monta capital em moeda corrente; bens ou quotas = parar) | script (dossie-abertura.md, seção 2) |
| 26 | **Cláusulas contratuais** | regência supletiva, exclusão por justa causa, foro, fim do exercício, forma de administração, integralização (**Adicionar Valores**), conselho fiscal | script (dossie-abertura.md, seção 2, e minuta-contrato-social.md) |
| 27 | Conferência antes de transmitir | comparar capital, quotas, sócios e cláusulas com o dossiê e a minuta; divergência = parar | gate |
| 28 | Transmitir a FCN | só com o ok da contadora; esperar **Processo Recebido Com Sucesso!** → **Avançar** | gate |
| 29 | **Gerar Taxa** | só com o ok da contadora; comparar o valor da guia com a seção 3 do dossiê; diferença = parar (a regra por ato ou por evento ainda não foi reconferida, `societario:PR-02`) | gate |
| 30 | Tipo de contrato social | **Contrato Padrão** ou **Contrato Próprio**, como está na ficha; contrato próprio: anexar a minuta aprovada em PDF A4, retrato, até 10 MB (`societario:PR-07`) | entrada.ficha da abertura em JSON |
| 31 | **Quadro de Assinantes** | conferir sócios e contador; **Incluir assinante** ou **Editar** só se a ficha pedir | script (dossie-abertura.md, tabela de sócios) |
| 32 | **Documentos levados ao registro** → salvar o contrato e marcar **Sim** para assinatura | só com o ok da contadora | gate |
| 33 | Assinaturas | cada sócio assina pelo link (SOC-13); a IA só confere o status de cada assinante | - (SOC-13) |
| 34 | **Protocolar** | só depois da taxa compensada e de todas as assinaturas, com o ok da contadora | gate |

## Conferência antes de cada clique que sai do escritório

Antes dos passos 17, 28, 29, 32 e 34, a IA mostra à contadora o resumo da tela
lado a lado com o dossiê (campo, valor na tela, valor no dossiê) e espera o ok.
Qualquer diferença: não clicar, registrar a parada no pacote e chamar a
contadora.

## Evidência

Salvar na pasta do pacote (`Clientes/<cliente>/<AAAA-MM>/SOC-12/`):

- número do PRP e resultado da viabilidade (print ou PDF);
- recibo da FCN (**Processo Recebido Com Sucesso!**);
- guia da taxa e comprovante de compensação;
- número do protocolo;
- depois do deferimento: contrato social registrado em PDF.

Registrar no `entrega.md` do pacote o que foi feito, com data e hora, e validar
com `scripts/pacote_entrega.py validar`.

## Quando parar e chamar a contadora

- captcha, login, dois fatores, pedido de certificado ou de assinatura;
- tela, campo ou botão diferente desta receita;
- erro do portal, viabilidade indeferida ou com exigência;
- valor da taxa diferente do dossiê;
- dado da tela que não bate com o dossiê ou com a ficha;
- qualquer passo em portal da Receita Federal (MAT, e-CAC).

## Depois do deferimento (a contadora faz)

Com o processo deferido, a contadora salva o contrato registrado e entra no
MAT pelo gov.br dela para escolher o regime e emitir o CNPJ
(`societario:RFB-11`). A IA não opera portal da Receita Federal.

## Critério de conclusão (do POP)

Abertura deferida e registrada, contrato social registrado salvo e CNPJ
emitido; depois, as regularizações nos órgãos.
