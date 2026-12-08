# Catálogo dos portais desta executora

Cada linha diz o órgão, o endereço oficial, o tipo de login, o modo e os POPs.
Endereço e caminho de menu só entram com o id da fonte na base
(`ac-base-conhecimento`). Sem fonte, a célula diz `LACUNA DE FONTE OFICIAL` e a
IA não inventa endereço nem menu: pede à contadora que abra o portal e diga o
que a tela mostra. Fonte com licença restrita (gov.br CC BY-ND, sistemas de
órgão sem licença declarada) entra por id e link, sem copiar texto.

Modo: **guiado** quando o portal é da RFB ou da PGFN (a IA orienta, a
contadora clica, a IA lê a tela ou o arquivo e confere). **Navegador** nos
demais, no navegador da contadora, com o login dela
(ver [navegador.md](navegador.md)). A receita do POP pode pedir guiado em
qualquer portal; nunca navegador em portal da RFB ou da PGFN.

## Receita Federal e PGFN (sempre guiado)

| Portal | Órgão | Endereço oficial (fonte) | Login (quem faz) | POPs |
|---|---|---|---|---|
| e-CAC e Portal de Serviços da RFB | Receita Federal | https://www.gov.br/receitafederal/pt-br/canais_atendimento/atendimento-virtual (`softwares:ECAC-01`); lista de serviços em https://servicos.receita.fazenda.gov.br/servicos/servicos-ecac/default.aspx (`softwares:ECAC-04`) | gov.br prata ou ouro, certificado ou certificado em nuvem (`softwares:ECAC-02`). Sempre a contadora | FIS-35, FIS-53, FIS-69, FIS-73 |
| Autorização de acesso (antiga procuração) | Receita Federal | https://www.gov.br/pt-br/servicos/cadastrar-ou-cancelar-procuracao-para-acesso-ao-e-cac (`softwares:ECAC-08`); regra em `comum:RFB-28`; guia em `comum:RFB-29` | gov.br do titular (cliente) e do representante (contadora). **A contadora sempre faz tudo**: a IA só orienta e confere o resultado (IN RFB 2.320/2026, art. 13) | FIS-40, SOC-18 |
| CNO, Cadastro Nacional de Obras | Receita Federal | página do serviço em https://www.gov.br/receitafederal/pt-br/assuntos/construcao-civil/cno (`dp:dp-150`). Endereço do sistema de inscrição: LACUNA DE FONTE OFICIAL | LACUNA DE FONTE OFICIAL (provável e-CAC; confirmar com `dp:dp-150`) | DP-27 |
| Guia do INSS do tomador (Sicalc ou DCTFWeb) | Receita Federal | endereço e menu do Sicalc: LACUNA DE FONTE OFICIAL. DCTFWeb: manual em `comum:dp-030`; serviço "Assinar e Transmitir DCTFWeb" pelo nome na lista de `softwares:ECAC-04` | e-CAC (contadora) | FIS-35 |
| Cópia da declaração do IRPF | Receita Federal | serviço "Cópia de Declaração" pelo nome na lista de `softwares:ECAC-04`. Endereço do Meu Imposto de Renda: LACUNA DE FONTE OFICIAL | gov.br ou e-CAC (contadora) | FIS-53 |
| Certidão de regularidade fiscal federal (CND, CPEND, CPD) | RFB e PGFN | serviço gov.br em https://www.gov.br/pt-br/servicos/emitir-certidao-de-regularidade-fiscal-perante-a-fazenda-nacional (`comum:RFB-30`) | conforme o serviço (contadora) | FIS-68 |
| Parcelamento de débitos pelo e-CAC | Receita Federal | serviços "Parcelamento" pelo nome na lista de `softwares:ECAC-04`; dívida ativa do Simples não é aqui (`softwares:SN-02`) | e-CAC (contadora) | FIS-73 (FIS-69 e FIS-72 usam o Regularize, na linha de baixo; a receita do POP diz qual portal vale) |
| Regularize (dívida ativa e parcelamento) | PGFN | endereço do Regularize: LACUNA DE FONTE OFICIAL; só consta que a dívida ativa do Simples é tratada no Regularize (`softwares:SN-02`) | LACUNA DE FONTE OFICIAL (a contadora entra) | FIS-69, FIS-72, FIS-73 |

## Trabalho, FGTS e Caixa

| Portal | Órgão | Endereço oficial (fonte) | Login (quem faz) | Modo | POPs |
|---|---|---|---|---|---|
| FGTS Digital | MTE e Caixa | página do serviço em https://www.gov.br/trabalho-e-emprego/pt-br/servicos/empregador/fgtsdigital (`dp:dp-026`); manual em `dp:dp-027`. Endereço da tela de entrada: LACUNA DE FONTE OFICIAL | LACUNA DE FONTE OFICIAL (ver manual `dp:dp-027`). Sempre a contadora | navegador | DP-39, DP-40 |
| Empregador Web, seguro-desemprego | MTE | https://sd.maisemprego.trabalho.gov.br/sdweb/empregadorweb/login.jsf (`dp:dp-075`) | a contadora entra; tipo de credencial: LACUNA DE FONTE OFICIAL | navegador | DP-41 |
| PAT, Programa de Alimentação do Trabalhador | MTE | página do programa em https://www.gov.br/trabalho-e-emprego/pt-br/servicos/empregador/programa-de-alimentacao-do-trabalhador-pat (`dp:dp-049`); regra em `dp:dp-006`. Endereço do sistema de inscrição: LACUNA DE FONTE OFICIAL | LACUNA DE FONTE OFICIAL | navegador | DP-22 |
| Certidão de Regularidade do FGTS (CRF) | Caixa | endereço da consulta: LACUNA DE FONTE OFICIAL (o POP cita a consulta da Caixa, mas a base não tem a fonte) | LACUNA DE FONTE OFICIAL | navegador | FIS-67 |

## Estado do Paraná e município

| Portal | Órgão | Endereço oficial (fonte) | Login (quem faz) | Modo | POPs |
|---|---|---|---|---|---|
| Receita Estadual do PR, cadastro de contribuinte | SEFA-PR | https://www.fazenda.pr.gov.br/servicos/Empresa/Cadastro-de-Contribuintes-do-ICMS/Conhecer-o-Cadastro-Eletronico-da-Receita-Estadual-PlNa15NO (`societario:PR-35`) | LACUNA DE FONTE OFICIAL (a contadora entra) | navegador | FIS-42 |
| Receita Estadual do PR, CSC da NFC-e | SEFA-PR | portal de documentos fiscais eletrônicos https://sped.fazenda.pr.gov.br/ (`fiscal:FIS-KB-131`). Tela do CSC: LACUNA DE FONTE OFICIAL | LACUNA DE FONTE OFICIAL | navegador | FIS-44 |
| Prefeitura de Curitiba, DAM de ISS | Prefeitura de Curitiba | manuais do ISS em https://www.curitiba.pr.gov.br/conteudo/iss-manuais-e-orientacoes/3094 (`fiscal:FIS-KB-053`); legislação em `fiscal:FIS-KB-010`. Endereço da emissão do DAM: LACUNA DE FONTE OFICIAL | LACUNA DE FONTE OFICIAL | navegador | FIS-34 |
| Empresa Fácil Paraná (abertura, alteração, baixa) | Junta Comercial do PR | https://www.empresafacil.pr.gov.br/ (`societario:PR-16`); protocolo e assinatura em https://www.juntacomercial.pr.gov.br/Pagina/MANUAL-DE-PROTOCOLO-DE-PROCESSOS-NO-EMPRESA-FACIL (`societario:PR-07`); guias por ato em https://www.juntacomercial.pr.gov.br/Pagina/PASSO-PASSO (`societario:PR-05`) | assinatura eletrônica e certificado: ver `societario:PR-07` e `societario:PR-08`. Sempre a contadora | navegador | SOC-12, SOC-13, SOC-17 |
| Redesim (CNPJ dentro da abertura ou da baixa) | RFB e Junta | https://www.gov.br/empresas-e-negocios/pt-br/redesim (`societario:RFB-13`) | contadora. Passo no portal da Receita é só dela, sem robô (Termo de Uso da RFB, `softwares:ECAC-06`) | guiado | SOC-12, SOC-17 |

## Como usar este catálogo

1. Ache o POP na coluna "POPs" e abra a receita que a ficha dele aponta.
2. O endereço que vale é o da receita. Este catálogo serve para conferir o
   órgão, o modo e o tipo de login, e para ver o que ainda é lacuna.
3. Célula com `LACUNA DE FONTE OFICIAL`: peça à contadora que abra o portal e
   diga o endereço e o menu que ela usa. Anote a lacuna no `entrega.md` e não
   conte o dado como confirmado.
4. A coluna "Login" nunca vira ação da IA: o login é da contadora.
