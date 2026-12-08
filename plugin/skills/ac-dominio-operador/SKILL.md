---
name: ac-dominio-operador
description: "Use quando um POP pedir para levar dados ao Domínio: gera o arquivo de importação no leiaute do Domínio (XML, folha, lançamentos, parâmetros) para a contadora importar, sem operar a tela do sistema."
---

# Executora do Domínio por arquivo de importação

> v0.1.0 · beta · validada pela Day em dezembro de 2026. Em uso pelas alunas para
> achar os gargalos: o que travar, relate pela skill ac-feedback. Todo ato em portal ou
> no Domínio continua só depois do ok da contadora.

## O que esta skill faz

O Domínio não tem API aberta (`softwares:ONV-12`) e não há posição oficial que
autorize robô na tela dele (LACUNA DE FONTE OFICIAL). Por isso vale uma regra:
**a IA gera e confere o arquivo; a contadora importa no Domínio.**

1. A IA lê o leiaute do POP, valida os dados e gera o arquivo de importação
   (txt delimitado, txt posicional ou csv) ou organiza a pasta de XML do mês.
2. A contadora revisa e aprova. A IA grava o ok dela.
3. A contadora importa no Domínio, com a empresa certa selecionada, e devolve
   os totais que o Domínio mostrou.
4. A IA compara esses totais com os do arquivo (OK ou DIVERGE) e fecha o pacote.

A IA nunca abre nem opera o Domínio, nunca pede senha e nunca decide
classificação fiscal (CFOP, NCM, CST, acumulador). Como o Domínio importa e o
que conferir depois: [references/dominio.md](references/dominio.md).

Executora dos POPs com `executora: ac-dominio-operador` na ficha (16 POPs de
Contábil, DP e Fiscal). Quem decide o que fazer é a skill do departamento, pelo
POP.

## Scripts

Só biblioteca padrão. Testes em `tests/test_dominio_operador.py`.

| Script | Para quê |
|---|---|
| `scripts/leiaute.py ler` | lê `leiautes/<COD>-<slug>.md` e devolve a especificação em JSON; leiaute com LACUNA volta `utilizavel: false` |
| `scripts/leiaute.py validar` | aponta problema num leiaute ou numa pasta (ordem, tipo, tamanho, formato, encoding) |
| `scripts/gerar_importacao.py modelo` | planilha de exemplo (Tech Fictícia) com as colunas do leiaute, para a contadora ver o que preencher |
| `scripts/gerar_importacao.py gerar` | valida cada campo e gera o arquivo; qualquer erro: não grava o arquivo, só o relatório (linhas, totais, erros por linha, sha256) |
| `scripts/gerar_importacao.py aprovar` | guarda quem aprovou o arquivo, quando, o texto dela e o hash |
| `scripts/gerar_importacao.py conferir` | compara o relatório com os totais do Domínio; recusa sem aprovação ou se o arquivo mudou |
| `scripts/organizar_xml.py ler` | lista as notas de uma pasta de XML (NF-e 55 e NFS-e nacional); XML municipal no leiaute ABRASF vem marcado e não é lido (LACUNA DE FONTE OFICIAL do leiaute): a contadora confere e importa pela opção ABRASF |
| `scripts/organizar_xml.py organizar` | separa entrada e saída pelo CNPJ do cliente, filtra a competência, acusa duplicada, outro CNPJ, cancelada e ilegível; gera zip, `resumo.csv` e `resumo.json` |
| `scripts/pacote_entrega.py` | abre e valida o pacote de entrega (cópia comum, não editar) |
| `scripts/cliente.py` | valida o `cliente.json` (cópia comum, não editar) |
| `scripts/preparo.py` | cópia comum: monta a preparação guiada do POP (o que conferir e como orientar a contadora) |

## Contrato de entrega

Os POPs desta executora ficam nas skills de departamento (`../ac-contabil`,
`../ac-dp`, `../ac-fiscal`). Siga
[references/contrato-entrega.md](references/contrato-entrega.md):

1. Leia primeiro a ficha do POP (bloco `ficha:` no topo do arquivo do POP).
   Campo listado em `a_conferir` é proposta ainda não conferida pela Day:
   diga isso uma vez na entrega.
2. Peça de uma vez só as `entradas` que faltam e as perguntas da `entrevista`
   (no máximo três). Se algo de `pare_se` acontecer, pare e diga o motivo.
3. Cite cada regra pelo id da fonte, no formato `pasta:id` (de preferência
   entre as `fontes` da ficha). Sem fonte oficial vigente, escreva
   `LACUNA DE FONTE OFICIAL`. Notícia não sustenta regra.
4. Número calculado só sai de script (`calculo.script`, com as tabelas de
   `calculo.dados`). Sem script, a conta é simulação e a entrega não sai como
   PRONTO. Aqui os únicos números são os totais de `gerar_importacao.py`.
5. O aviso de legislação no topo do POP manda no passo a passo antigo.
6. Com `ato_externo: true`, pare no gate humano: mostre o resumo com cliente,
   competência, quantidade e totais e espere o ok explícito da contadora.
   Importar no Domínio é ato dela.
7. Abra o pacote com `python3 scripts/pacote_entrega.py novo` e termine com
   `python3 scripts/pacote_entrega.py validar <pasta do pacote>`. Nunca declare
   estado melhor que o permitido (PRONTO, COM RESSALVA ou BLOQUEADO).

## Preparação guiada

Antes de gerar, rode `python3 scripts/preparo.py <arquivo do POP>` (por
exemplo `python3 scripts/preparo.py ../ac-fiscal/pops/FIS-64.md`) e siga a
mensagem: ela diz o que conferir e como orientar a contadora, pelo catálogo
comum `references/preparacao.json`. Item que falta: peça com os passos do
`orientar` do catálogo, um item por vez, e só siga quando a contadora
confirmar e você conseguir conferir.

Se o POP ainda não tem `ficha.preparo` (o script avisa), confira pelo menos os
itens abaixo. Se faltar, diga a frase da última coluna e espere. Se faltar
dado, ofereça o modelo.

| Item do catálogo | O que é | Como a IA confere | O que pedir à contadora se faltar |
|---|---|---|---|
| `dominio_aberto` | Domínio aberto na máquina dela, empresa certa selecionada | pergunta; para XML, o CNPJ da janela de empresa tem de ser o do `cliente.json` | "Abra o Domínio no seu computador, entre com o seu login e selecione a empresa do cliente (código ou apelido). Me diga o CNPJ que aparece na janela da empresa. Eu não abro nem opero o Domínio." |
| `onvio` | Acesso ao Onvio (só FIS-41) | pergunta se ela está logada na aba do Onvio | "Entre no Onvio com o seu login (e o segundo fator, se pedir) e deixe a aba aberta. Eu não peço nem guardo senha. Eu te guio tela a tela e você clica." |
| `dado` | Planilha de dados do POP | existe o arquivo CSV ou JSON e as colunas batem com o leiaute | "Ainda não tenho a planilha. Vou gerar um modelo com as colunas do leiaute e dois exemplos da Tech Fictícia. Copie, apague os exemplos, preencha com os dados do cliente e me devolva em CSV." Rode `gerar_importacao.py modelo`. |
| `dado` | Pasta de XML do mês (FIS-64, FIS-65) | a pasta existe e tem `.xml`; competência e CNPJ informados | "Preciso da pasta com os XML do mês exportados do emissor ou do Domínio (entrada e saída juntas, canceladas e eventos incluídos). Diga a competência (AAAA-MM). Se for do Busca NF-e ou do portal do emissor, baixe tudo numa pasta só e me passe o caminho." |
| `pasta_escritorio` | Pasta do escritório | o caminho existe e tem `Clientes/<cliente>/` | "Qual é a pasta do escritório no seu computador? Vou guardar o pacote em Clientes/<cliente>/<AAAA-MM>/<CÓDIGO>/. Se o Drive estiver conectado, confirme que a pasta sincronizou." |
| `cadastro_cliente` | `cliente.json` válido | `python3 scripts/cliente.py validar <cliente.json>` | "O cadastro do cliente não está completo ou não existe. Copie references/cliente.modelo.json para Clientes/<cliente>/cliente.json, preencha e eu valido. Sem senha no arquivo." |
| desta executora | Leiaute do POP | existe `leiautes/<COD>-*.md` e `leiaute.py ler` volta `utilizavel: true` | Ver a seção "Quando o leiaute do POP não existe" abaixo. |
| `uso_do_computador`, `navegador` | Acesso do navegador ou uso do computador | só para FIS-41 e só se ela quiser que eu leia a tela | "Para eu ler a tela do Onvio, libere o uso do computador ou do navegador no app do Claude. Se preferir, descreva ou tire print da tela e eu te digo o próximo clique." |
| desta executora | Totais depois da importação | arquivo com quantidade e total de cada campo de valor | "Depois de importar, me mande a quantidade importada e o total de cada campo de valor que o Domínio mostrou, em CSV `item;valor` ou JSON. Eu comparo com o arquivo." |

## Fluxo: arquivo de importação (POPs de nível D)

PREPARAR, REVISAR, GATE HUMANO, EXECUTAR, EVIDÊNCIA.

1. **PREPARAR.** Rode a Preparação guiada. Abra o pacote:
   `python3 scripts/pacote_entrega.py novo --raiz <pasta do escritório> --cliente "<cliente>" --competencia AAAA-MM --pop <COD> --skill ac-dominio-operador`.
   Confira o leiaute: `python3 scripts/leiaute.py ler <leiautes/COD-slug.md>`.
   Sem dados: `python3 scripts/gerar_importacao.py modelo --leiaute <leiaute> --saida dados.csv`.
2. **REVISAR.** Gere sem gravar nada fora do pacote:
   `python3 scripts/gerar_importacao.py gerar --leiaute <leiaute> --dados dados.csv --saida <pacote>/arquivo.txt --relatorio <pacote>/relatorio.json`.
   Com erro, o arquivo não é gravado. Mostre os erros por linha e campo, peça a
   correção à contadora e gere de novo. Leia os avisos do relatório (encoding,
   quebra de linha, cabeçalho que o leiaute não disse) e leve à contadora.
3. **GATE HUMANO.** Mostre cliente, competência, quantidade de linhas, totais
   e sha256. Espere o ok com as palavras dela e grave:
   `python3 scripts/gerar_importacao.py aprovar --relatorio <pacote>/relatorio.json --por "<nome>" --texto "<o que ela escreveu>"`.
   Sem esse ok, o arquivo não vai para ela importar.
4. **EXECUTAR (a contadora).** Ela importa no Domínio pelo caminho de
   [references/dominio.md](references/dominio.md) (a IA diz o caminho só se ele
   tiver id de fonte) e devolve quantidade e totais.
5. **EVIDÊNCIA.**
   `python3 scripts/gerar_importacao.py conferir --relatorio <pacote>/relatorio.json --dominio totais.csv`.
   OK: registre no `entrega.md` (arquivo, sha256, totais, aprovação). DIVERGE:
   diga qual total e a diferença, não declare PRONTO, e a contadora decide
   (reimportar, corrigir os dados ou lançar a diferença). Guarde também o
   relatório de importação do Domínio no pacote e rode
   `python3 scripts/pacote_entrega.py validar <pacote>`.

## Fluxo: XML do mês (FIS-64 NF-e e FIS-65 NFS-e)

1. **PREPARAR.** Pasta de XML, competência e CNPJ do cliente (`--cliente cliente.json`).
2. **REVISAR.**
   `python3 scripts/organizar_xml.py organizar --pasta <XML> --cliente <cliente.json> --competencia AAAA-MM --saida <pacote>/xml`.
   Leia as pendências: XML de outro CNPJ (pare, é pare_se do POP), duplicada
   com conteúdo diferente, ilegível, NFC-e ou CT-e no meio, NF-e sem protocolo.
   Notas canceladas vão para `canceladas/`, fora dos totais. Confira a
   quantidade contra a relação esperada que a contadora deu.
3. **GATE HUMANO.** Mostre contagens, totais de entrada e saída e as pendências;
   espere o ok dela.
4. **EXECUTAR (a contadora).** Ela aponta a pasta `entrada/` e `saida/` (zip
   descompactado) no importador do Domínio. Se o importador aceita o zip:
   LACUNA DE FONTE OFICIAL, descompacte.
5. **EVIDÊNCIA.** Guarde `resumo.json`, `resumo.csv`, o zip e o relatório do
   Domínio; compare a quantidade importada com `contagem.entrada` e
   `contagem.saida`. A classificação fiscal das notas importadas fica com a contadora.

## Quando o leiaute do POP não existe

Pare. Não monte arquivo, não copie leiaute de outro POP e não complete campo.
Diga: "O POP <COD> usa arquivo de importação, mas `leiautes/<COD>-*.md` ainda
não existe (ou está com LACUNA DE FONTE). Falta o leiaute dessa importação.
Quem escreve é a equipe do POP; enquanto isso, o pacote fica BLOQUEADO com esse
motivo." Registre em "Pendências e lacunas" do `entrega.md`. A base não tem
leiaute público para cadastro de empregado nem eventos variáveis da folha
(LACUNA DE FONTE OFICIAL), então DP-09, DP-26 e DP-28 a DP-33 podem parar aqui.

## POP a POP

Leiaute: `leiautes/<COD>-<slug>.md`, escrito pela outra thread. Modo: o que a IA
faz; a contadora sempre importa ou clica.

| POP | Título | Meio | Script | Modo |
|---|---|---|---|---|
| CON-02 | Encerramento contábil (zeramento) | leiaute | `gerar_importacao.py` | arquivo, contadora importa |
| CON-03 | SPED Contábil (ECD) pelo Domínio | leiaute | `gerar_importacao.py` | arquivo, contadora importa; ECD gerada pelo Domínio (`contabil:ctb-028`) |
| DP-09 | Admissão no Domínio | leiaute | `gerar_importacao.py` | arquivo, contadora importa |
| DP-16 | SEFIP e GFIP | leiaute | `gerar_importacao.py` | arquivo, contadora importa; GFIP gerada pelo Domínio (`dp:dp-063`) |
| DP-23 | Férias no Domínio | leiaute | `gerar_importacao.py` | arquivo, contadora importa |
| DP-26 | Cadastro de parâmetros da folha | leiaute | `gerar_importacao.py` | arquivo, contadora importa |
| DP-28 | Parâmetros da folha: empresa nova (Presumido) | leiaute | `gerar_importacao.py` | arquivo, contadora importa |
| DP-29 | Parâmetros da folha: empresa nova (Simples) | leiaute | `gerar_importacao.py` | arquivo, contadora importa |
| DP-30 | Parâmetros da folha: transferência (Presumido) | leiaute | `gerar_importacao.py` | arquivo, contadora importa |
| DP-31 | Parâmetros da folha: transferência (Simples) | leiaute | `gerar_importacao.py` | arquivo, contadora importa |
| DP-33 | Cadastro de contribuinte | leiaute | `gerar_importacao.py` | arquivo, contadora importa |
| FIS-39 | Cadastro de nova empresa no Domínio | leiaute | `gerar_importacao.py` | arquivo, contadora importa |
| FIS-41 | Cadastro do cliente no Portal do Cliente Onvio (E3) | receita de portal em `portais/` | nenhum (`cliente.json` valida) | guiado: a IA orienta, a contadora clica e faz o login e o segundo fator |
| FIS-64 | Importação de NF-e no Domínio | pasta de XML | `organizar_xml.py` | zip e resumo, contadora importa |
| FIS-65 | Importação de NFS-e no Domínio | pasta de XML | `organizar_xml.py` | zip e resumo, contadora importa |
| FIS-66 | Lançamento de recibos | leiaute | `gerar_importacao.py` | arquivo, contadora importa |

FIS-41: sem receita em `portais/`, pare e diga que falta a receita. Onvio não
tem API aberta e a base não autoriza automação da tela (`softwares:ONV-12`):
a IA lê o que a contadora mostrar e diz o próximo passo, nada mais.

## Nunca

- Operar a tela do Domínio ou do Onvio, nem tentar API ou chave de integração
  do ERP (`softwares:ONV-11`, `softwares:ONV-12`).
- Pedir, ler, digitar ou guardar senha, token, segundo fator ou certificado.
- Entregar o arquivo para importar sem o `aprovar` da contadora.
- Gravar arquivo com erro de dado, arredondar valor ou truncar texto.
- Inventar leiaute, campo, tamanho, menu ou caminho do Domínio sem id de fonte.
- Escolher CFOP, NCM, CST, acumulador ou conta contábil.
- Usar cliente real em teste: só a Tech Fictícia Ltda e os clientes de
  `escritorio/clientes-ficticios/`.
- Automatizar procuração ou autorização de acesso no e-CAC (IN RFB 2.320/2026,
  art. 13, `comum:RFB-28`).
