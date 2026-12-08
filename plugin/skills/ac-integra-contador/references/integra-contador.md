# Integra Contador (Serpro): o que é e como ligar o modo api

Fontes: `softwares:IC-01` (catálogo de serviços), `softwares:IC-02` (serviços x
procurações), `softwares:IC-03` (autenticação), `softwares:IC-04` (visão geral da
API), `softwares:IC-05` (Loja Serpro), `softwares:IC-07` e `softwares:IC-08`
(custo), `softwares:IC-09` (contratação), `comum:RFB-28` (IN RFB 2.320/2026).
A base guarda resumo e link, não o texto das páginas. Tudo o que a base não
traz está marcado LACUNA DE FONTE OFICIAL e fica configurável.

## O que é

API REST/JSON (método POST) do Serpro com a Receita Federal para escritório
transmitir declarações, emitir guias, consultar e monitorar o contribuinte, sem
robô sobre o e-CAC. É o caminho oficial de automação (`comum:RFB-28`, art. 13).
Exige contrato pago e certificado e-CNPJ ICP-Brasil. O catálogo não traz o pedido
de novo parcelamento: esse pedido é sempre no portal.

## Contratação

- Serpro direto, pela Loja Serpro (`softwares:IC-05`, passo a passo de terceiro em
  `softwares:IC-09`): área do cliente, leitura do e-CNPJ, pedido, contrato
  assinado com e-CNPJ, chaves em "Chaves de Acesso".
- O contratante é um CNPJ só (`softwares:IC-04`). Revenda ou software do escritório
  (Domínio, Omie): a contratação segue sendo do escritório; veja o guia do software.
- Custo: por chamada, em faixas de volume. A tabela oficial da Loja não foi lida.
  Valor só de terceiro e como exemplo datado (`softwares:IC-08`). Preço oficial:
  LACUNA DE FONTE OFICIAL. Nunca afirme preço; mande a contadora à Loja Serpro.
  Consulta repetida custa: não faça laço de consulta.

## Procuração

A procuração (autorização de acesso) é sempre feita pela contadora no e-CAC, com
o código do serviço (IN RFB 2.320/2026, art. 13, `comum:RFB-28`). Esta skill não a
cria, não a testa e não a automatiza. Códigos por serviço: `dados/servicos-integra.json`
(campo `procuracao`) e `softwares:IC-02`. Códigos de parcelamento e a MIT: LACUNA.

## Autenticação e chamada (o que a base comprova)

| Item | Valor | Fonte |
|---|---|---|
| Autenticação | POST `https://autenticacao.sapi.serpro.gov.br/authenticate` | `softwares:IC-03` |
| Cabeçalho | `role-type: TERCEIROS` | `softwares:IC-03` |
| Credenciais | Consumer Key e Consumer Secret + certificado e-CNPJ | `softwares:IC-03` |
| Resposta | `access_token` e `jwt_token` temporários; HTTP 401 pede novo | `softwares:IC-03` |
| Base URL | `https://gateway.apiserpro.serpro.gov.br/integra-contador/v1/` | `softwares:IC-04` |
| Caminhos | Apoiar, Consultar, Declarar, Emitir, Monitorar (POST) | `softwares:IC-04` |
| Corpo | `contratante`, `autorPedidoDados`, `contribuinte` (cada um com `numero` e `tipo`) e `pedidoDados` (`idSistema`, `idServico`, `versaoSistema`, `dados` como texto JSON) | `softwares:IC-04` |
| Tipo do contratante | só 2 (CNPJ) | `softwares:IC-04` |

LACUNAS, a contadora preenche olhando a página oficial (links em `softwares:IC-03`
e `softwares:IC-04`) e põe no arquivo de configuração:
- como a Key e o Secret seguem no POST de autenticação, o corpo e o content-type
  (`autenticacao.modo_credenciais`, `autenticacao.corpo`, `autenticacao.content_type`);
- nome do cabeçalho do `jwt_token` nas chamadas (`chamada.cabecalho_jwt`);
- `versaoSistema` de cada serviço (`versao_sistema` ou `integra.versao` no checklist);
- se o gateway pede o certificado na conexão (`chamada.certificado_no_gateway`);
- código de tipo para CPF; formato do campo `dados` de cada serviço;
- situação em produção de cada serviço (o catálogo marca por cor).
Antes de qualquer chamada confira o rodapé de data das páginas (catálogo, procurações,
autenticação) e o campo de versão (`softwares:IC-01`).

## Como ligar o modo api depois da T02

1. A AC decide a T02 e contrata no Serpro (CNPJ do escritório).
2. A contadora converte o e-CNPJ de .pfx para dois arquivos PEM (certificado e chave
   sem senha, ou com a senha em uma variável de ambiente) e guarda em pasta fora do
   repositório.
3. Cria o arquivo de configuração fora do repositório (modelo abaixo), com `chmod 600`.
4. Confere cada serviço em `dados/servicos-integra.json`; o que estiver null precisa de
   fonte (página IC-01 aberta pela contadora) antes de usar.
5. Faz a procuração no e-CAC para o cliente, com o código do serviço.
6. Testa com `integra_api.py simular` e depois com uma consulta (Consultar), que não
   transmite nada.
7. Só então muda `habilitado` para true e usa `--confirmo-t02`. Declarar e Emitir seguem
   exigindo o `preparo.json` aprovado com hash.

O script recusa configuração dentro de repositório git, nunca grava token em disco e
troca qualquer segredo por `***` na saída.

## Modelo do arquivo de configuração (valores de exemplo)

```json
{
  "habilitado": false,
  "consumer_key": "COLE_AQUI",
  "consumer_secret": "COLE_AQUI",
  "certificado": {"cert_pem": "caminho/cert.pem", "chave_pem": "caminho/chave.pem", "senha_env": "NOME_DA_VARIAVEL"},
  "contratante": {"numero": "CNPJ do escritório"},
  "versao_sistema": "LACUNA: ver página do serviço",
  "autenticacao": {"modo_credenciais": "basic", "corpo": "LACUNA: ver IC-03", "content_type": "LACUNA: ver IC-03"},
  "chamada": {"cabecalho_jwt": "LACUNA: ver IC-03"}
}
```
