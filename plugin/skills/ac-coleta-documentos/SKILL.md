---
name: ac-coleta-documentos
description: Use quando a contadora pedir para saber, por cliente e competência, o que chegou, o que falta e o pedido pronto para mandar ao cliente, organizando os arquivos na pasta do escritório.
---

# Coleta de documentos por cliente e competência

> v0.1.0 · beta · validada pela Day em dezembro de 2026. Em uso pelas alunas para
> achar os gargalos: o que travar, relate pela skill ac-feedback. Todo ato em portal ou
> no Domínio continua só depois do ok da contadora.

## O que esta skill faz

Pede, recebe e controla os documentos que os clientes mandam. Serve a todo o
escritório: ela lê as `entradas` da ficha de cada POP que roda para o cliente
no mês, junta tudo num pedido único sem repetição, escreve a mensagem pronta,
controla o que chegou e prepara a cobrança do que falta.

Regra central: **ela serve todos os POPs pelas entradas da ficha.** Não existe
uma lista de documentos escrita nesta skill. Mudou a ficha de um POP, mudou o
pedido.

Mandar mensagem ao cliente é ato externo: só com o ok da contadora. A skill
nunca envia sozinha; quem envia é a contadora, ou a IA pelo conector que ela
liberou, depois do ok.

Contrato: PREPARAR, REVISAR, GATE HUMANO, EXECUTAR, EVIDÊNCIA.

## Scripts

Só biblioteca padrão. Testes em `tests/test_coleta_documentos.py`.

| Script | Para quê |
|---|---|
| `scripts/montar_pedido.py montar` | pedido.json: documentos do cliente, sem repetição, obrigatórios primeiro, com o POP a que cada um serve, mais a mensagem de WhatsApp e de e-mail |
| `scripts/montar_pedido.py aprovar` | grava o ok da contadora (quem, quando, texto dela, hash do pedido) |
| `scripts/montar_pedido.py marcar-enviado` | registra o envio; recusa sem ok válido ou se o pedido mudou depois do ok |
| `scripts/conferir_recebidos.py conferir` | lista os arquivos da pasta (sha256, tamanho) e dá a situação de cada documento: recebido, ilegivel, faltando ou extra |
| `scripts/conferir_recebidos.py cobranca` | mensagem de cobrança só do que falta ou veio ilegível (mesmo ok do pedido) |
| `scripts/conferir_recebidos.py registrar-no-pacote` | copia para `entradas/` do pacote do POP os arquivos recebidos daquele POP |
| `scripts/pacote_entrega.py` | cópia comum: abre e valida o pacote de entrega |
| `scripts/preparo.py` | cópia comum: monta a preparação guiada do POP (o que conferir e como orientar a contadora) |

Como a IA descobre os POPs do mês: pelo calendário do assistente do escritório
(`../ac-assistente-escritorio/scripts/calendario_mes.py`), pela lista que a
contadora disser (`--pops FIS-63,DP-11`) ou por um JSON (`--lista`) com
códigos, objetos `{"codigo": ...}` ou `{"pop": ...}`.

## Contrato de entrega

Os POPs que esta skill executa: SOC-21 (checklist de atendimento, na
`ac-societario`) e a coleta mensal de documentos de todos os outros POPs, pelas
entradas. Siga [references/contrato-entrega.md](references/contrato-entrega.md):

1. Leia primeiro a ficha do POP (bloco `ficha:` no topo do arquivo do POP).
   Campo listado em `a_conferir` é proposta ainda não conferida pela Day:
   diga isso uma vez na entrega.
2. Peça de uma vez só as `entradas` que faltam e as perguntas da `entrevista`
   (no máximo três). Se algo de `pare_se` acontecer, pare e diga o motivo.
3. Cite cada regra pelo id da fonte, no formato `pasta:id`. Sem fonte oficial
   vigente, escreva `LACUNA DE FONTE OFICIAL`. Esta skill não cria regra fiscal:
   ela só pede o que a ficha manda pedir.
4. Número calculado só sai de script. A skill não calcula valor; só conta
   documentos e confere hash.
5. O aviso de legislação no topo do POP manda no passo a passo antigo.
6. Com `ato_externo: true` (ou ao mandar pedido ou cobrança), pare no gate
   humano: mostre a mensagem e a lista e espere o ok explícito da contadora.
7. Abra o pacote com `python3 scripts/pacote_entrega.py novo` e termine com
   `python3 scripts/pacote_entrega.py validar <pasta do pacote>`. Nunca declare
   estado melhor que o permitido (PRONTO, COM RESSALVA ou BLOQUEADO).

## Preparação guiada

Antes de executar, rode `python3 scripts/preparo.py <arquivo do POP>` (por
exemplo `python3 scripts/preparo.py ../ac-societario/pops/SOC-21.md`) e siga a
mensagem: ela diz o que conferir e como orientar a contadora, pelo catálogo
comum `references/preparacao.json`. Na coleta do mês, rode para cada POP da
lista. Item que falta: peça com os passos do `orientar` do catálogo, um item
por vez, e só siga quando a contadora confirmar e você conseguir conferir.

Se o POP ainda não tem `ficha.preparo` (o script avisa), confira pelo menos os
itens abaixo. Se faltar dado, ofereça o modelo.

| Item do catálogo | O que é | Como a IA confere | O que pedir à contadora se faltar |
|---|---|---|---|
| `pasta_escritorio` | Pasta do escritório e do mês | existe `Clientes/<cliente>/<AAAA-MM>/entradas/` (ou a contadora indicou outra pasta) | "Preciso da pasta do escritório. Me diga onde ela está, ou crie `Clientes/<cliente>/<AAAA-MM>/entradas/` e coloque lá o que o cliente mandou. Se for pelo chat, anexe os arquivos aqui." |
| `cadastro_cliente` | cliente.json válido, com contato e canal | `python3 scripts/cliente.py validar Clientes/<cliente>/cliente.json` e `contato.nome` e `contato.canal` (whatsapp ou email) preenchidos | "O cadastro do cliente está incompleto: falta [campo]. Copie `references/cliente.modelo.json` para `Clientes/<cliente>/cliente.json`, preencha e me avise. Em `contato`, ponha o nome de quem recebe e o canal (whatsapp ou email). Senha nunca vai no cadastro." |
| `dado` | Lista de POPs do mês | veio do calendário ou da contadora; `montar` avisa POP que não existe ou sem entradas | "Quais POPs rodam para esse cliente neste mês? Se tiver o calendário do escritório, eu leio dele. Senão, me diga os códigos (ex.: FIS-63, DP-11) ou rode `montar_pedido.py modelo` para ver o formato do arquivo." |
| `dado` | Prazo do pedido | `--prazo AAAA-MM-DD` informado | "Até que dia o cliente deve mandar? Sem data, a mensagem sai com 'o quanto antes'." |
| `drive`, `email` | Drive ou e-mail conectado (só se ela quiser que a IA leia o que chegou) | conector de Drive ou Gmail disponível na sessão | "Para eu ler o que o cliente mandou, conecte o Google Drive (ou o e-mail) em Configurações, Conectores, e diga qual pasta usar. Se preferir, baixe você mesma os arquivos para `entradas/` e eu trabalho dali." |
| `uso_do_computador`, `navegador` | Uso do computador ou navegador (só para baixar de Drive, e-mail ou WhatsApp Web) | a IA não consegue abrir a tela necessária | "Libere o uso do computador (ou o navegador) nesta sessão e deixe aberta a conta de e-mail ou o WhatsApp Web, já com login feito por você. Eu não peço nem digito senha, código ou certificado." |
| desta executora | Modelo da mensagem para ela aprovar | `pedido.md` gerado com a mensagem | "Esta é a mensagem para o cliente: [texto]. Posso mandar assim? Diga 'ok' para eu gravar a aprovação, ou me diga o que mudar. Eu não envio nada antes do seu ok." |
| desta executora | Mapa dos arquivos que chegaram | arquivo com nome genérico (`scan001.pdf`, `IMG_...`) na pasta | "Alguns arquivos têm nome genérico. Vou abrir cada um e anotar em `recebidos.json` a que documento pertence; os que eu casar só pelo nome ficam marcados 'conferir'." |

## Fluxo

1. **PREPARAR.** Confira a Preparação guiada. Identifique o cliente, a competência
   e os POPs do mês. Monte o pedido:
   `python3 scripts/montar_pedido.py montar --cliente Clientes/<cliente>/cliente.json --competencia AAAA-MM --pops FIS-63,DP-11 --prazo AAAA-MM-DD --saida pedido.json --md pedido.md`
   Lista em arquivo: troque `--pops` por `--lista pops.json`. A pasta de skills
   padrão é a que fica ao lado desta skill; use `--skills <pasta>` se for outra.
2. **REVISAR.** Leia `pedido.md` e os `avisos`: POP que não existe ou sem entradas;
   documento com origem "a definir" na ficha (confira se é do cliente; use
   `--sem-a-definir` para deixá-lo fora da mensagem); sem prazo.
   Documentos iguais de POPs diferentes já saem juntos, com o obrigatório primeiro.
3. **GATE HUMANO.** Mostre a mensagem e a lista à contadora. Só com o "ok":
   `python3 scripts/montar_pedido.py aprovar --pedido pedido.json --por "<nome>" --texto "<o que ela escreveu>"`
   Mudou qualquer coisa depois (lista, prazo, texto)? Aprove de novo.
4. **EXECUTAR.** A contadora envia (ou a IA, pelo conector liberado, depois do ok) e
   registra: `python3 scripts/montar_pedido.py marcar-enviado --pedido pedido.json --canal whatsapp --via contadora`.
   Quando os arquivos chegarem, abra cada um, anote em `recebidos.json` (modelo:
   `conferir_recebidos.py modelo`) o documento, se está legível e a observação, e rode:
   `python3 scripts/conferir_recebidos.py conferir --pedido pedido.json --pasta Clientes/<cliente>/<AAAA-MM>/entradas --mapa recebidos.json --saida controle.json --md controle.md`
   Falta ou veio ilegível: `python3 scripts/conferir_recebidos.py cobranca --controle controle.json --prazo AAAA-MM-DD --md cobranca.md`,
   mesmo gate (`aprovar` e `marcar-enviado` no `cobranca.json`).
5. **EVIDÊNCIA.** Para cada POP que vai rodar, abra o pacote
   (`pacote_entrega.py novo ... --pop <CÓDIGO>`) e entregue os arquivos a ele:
   `python3 scripts/conferir_recebidos.py registrar-no-pacote --controle controle.json --pacote Clientes/<cliente>/<AAAA-MM>/<CÓDIGO>`
   Arquivo casado só pelo nome fica de fora até a contadora conferir
   (`--incluir-casados-pelo-nome`); arquivo ilegível nunca entra. Guarde
   `pedido.json`, `controle.json` e as mensagens no pacote como evidência.

Situações do controle: `recebido`, `ilegivel`, `faltando`, `extra`. Resuma à
contadora em uma linha: "N recebidos, M faltando (obrigatórios: K), P ilegíveis".

## POP a POP

| Código | Título | Entradas que ela usa | Modo |
|---|---|---|---|
| SOC-21 | Checklist de atendimento ao cliente (nível E2) | as 7 entradas da ficha, todas com origem "a definir": pedir ao lead (nome e contato, cartão CNPJ, extratos ou notas, despesas, contratos, notas já emitidas, contador atual). Use `montar --lead "<nome>" --canal whatsapp` quando ainda não há `cliente.json` | pedido e controle; envio só com ok |
| Todos os demais | qualquer POP com `entradas` na ficha | as entradas com origem `cliente` (e "a definir", marcadas para conferir) | pedido único do mês, controle e cobrança |

No SOC-21, a IA também conduz o checklist do passo a passo, anota o que falta
e propõe o próximo passo (MEI, abertura ou transferência) em rascunho; decidir
regime ou CNAE e prometer serviço é da contadora (`pare_se` da ficha).

Canais (Drive, e-mail, WhatsApp), nomes de arquivo e LGPD:
[references/canais.md](references/canais.md).

## Nunca

- Mandar pedido, cobrança ou qualquer mensagem sem o ok da contadora, nem
  marcar como enviado o que ela não aprovou.
- Pedir, ler, digitar ou guardar senha, token, código de dois fatores ou
  certificado; entrar em Drive, e-mail ou WhatsApp com login que não seja o dela.
- Inventar documento: o pedido sai das `entradas` da ficha. Documento que falta
  na ficha vai como pergunta à contadora, não como exigência ao cliente.
- Apagar, mover ou renomear o que o cliente mandou.
- Pôr dado de cliente, arquivo recebido ou mensagem real no GitHub ou em teste.
  Testes só com a Tech Fictícia.
- Tratar arquivo casado pelo nome como conferido: a IA abre e confirma antes.
