---
name: ac-portais-governo
description: Use quando um POP pedir para operar um portal do governo no navegador da contadora (DAM, CND, CRF, FGTS Digital, seguro-desemprego, cadastros estaduais, Junta Comercial e outros), com aprovação antes de gerar, transmitir ou protocolar e parada em captcha ou erro.
---

# Executora de portais do governo

> v0.1.0 · beta · validada pela Day em dezembro de 2026. Em uso pelas alunas para
> achar os gargalos: o que travar, relate pela skill ac-feedback. Todo ato em portal ou
> no Domínio continua só depois do ok da contadora.

## O que esta skill faz

Opera portais do governo no navegador da contadora (navegador integrado do app
Claude, Claude in Chrome ou uso do computador), no computador e com o login
dela, e devolve evidência: guia, certidão, recibo ou protocolo baixado, com
nome e sha256, e a conferência da tela contra o roteiro. Quem decide o que
fazer é a skill do departamento, pelo POP. Esta skill só executa a receita do
portal e devolve a evidência. Ela não decide valor, código, regime nem prazo:
o dado vem do cadastro do cliente (`cliente.json`), do POP ou da contadora, e o
que faltar vira pergunta.

Dois modos, definidos pela receita:

- **Guiado.** Obrigatório em portal da RFB e da PGFN (e-CAC, Portal de
  Serviços, Sicalc, DCTFWeb, Regularize): a IA orienta passo a passo, a
  contadora clica, a IA lê a tela ou o arquivo e confere. Procuração e
  autorização de acesso no e-CAC: **a contadora sempre** faz tudo (IN RFB
  2.320/2026, art. 13, `comum:RFB-28`; Termo de Uso da RFB, item 7.2,
  `softwares:ECAC-06`).
- **Navegador.** Nos demais portais (FGTS Digital, Empregador Web, PAT,
  Receita Estadual do PR, prefeitura, Empresa Fácil): a IA opera a tela, uma
  ação por vez, depois do ok da contadora.

Contrato: PREPARAR, REVISAR, GATE HUMANO, EXECUTAR, EVIDÊNCIA. Protocolo do
navegador em [references/navegador.md](references/navegador.md). Catálogo dos
portais, com fonte por id, em [references/portais.md](references/portais.md).

## Scripts

Só biblioteca padrão. Testes em `tests/test_portais_governo.py`.

| Script | Para quê |
|---|---|
| `scripts/receita.py ler` | lê a receita `portais/*.md` e devolve passos, modo, passo do gate (marcado ou inferido) e saídas esperadas |
| `scripts/receita.py validar` | lista problemas da receita: sem tabela, passo sem tela, ato externo sem gate, navegador em portal da RFB ou PGFN |
| `scripts/roteiro_portal.py modelo` | grava `dados.json` de exemplo com a Tech Fictícia, para a contadora copiar |
| `scripts/roteiro_portal.py montar` | resolve cada "De onde vem" (cadastro, entrada, lote), devolve as pendências como perguntas e escreve o roteiro (para a contadora clicar, no modo guiado) |
| `scripts/roteiro_portal.py aprovar` | grava o ok da contadora (quem, quando, o texto dela) com o hash dos valores |
| `scripts/roteiro_portal.py conferir-tela` | compara o que a IA leu na tela antes do gate com o esperado: OK ou DIVERGE com o campo; recusa sem ok válido ou se o roteiro mudou depois do ok |
| `scripts/roteiro_portal.py registrar` | grava situação (concluido ou parado) e nome e sha256 dos arquivos baixados |
| `scripts/roteiro_portal.py relatorio` | resumo para o `entrega.md` |
| `scripts/conferir_guia.py conferir` | confere a linha digitável da guia (boleto de 47 dígitos e guia de arrecadação de 48, começando por 8) contra valor e vencimento esperados |
| `scripts/pacote_entrega.py`, `scripts/cliente.py`, `scripts/preparo.py` | cópias comuns do escritório (não editar); `preparo.py` monta a preparação guiada do POP |

A conferência da linha digitável usa as regras técnicas públicas da FEBRABAN
(dígitos verificadores em módulo 10 e 11, valor em centavos e fator de
vencimento). **LACUNA DE FONTE OFICIAL na base** para a especificação FEBRABAN:
as constantes estão em `dados/febraban-linha-digitavel.json`, com o teste das
contas feito de forma independente. Linha que não fecha os dígitos vem como
INVALIDA, quase sempre erro de leitura: leia de novo. Guia de arrecadação não
traz fator: o vencimento dela se confere pelo texto impresso.

## Contrato de entrega

Os POPs desta executora ficam em `ac-fiscal`, `ac-dp` e `ac-societario`
(`../ac-fiscal/pops/FIS-34.md`, e assim por diante). Siga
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
   PRONTO. Esta skill não calcula: valor de guia vem do POP ou do cálculo da
   skill do departamento, e aqui só se confere.
5. O aviso de legislação no topo do POP manda no passo a passo antigo.
6. Com `ato_externo: true`, pare no gate humano: mostre o resumo com cliente,
   competência e valores e espere o ok explícito da contadora. e-CAC e Portal
   de Serviços da RFB: a IA prepara, a contadora clica.
7. Abra o pacote com `python3 scripts/pacote_entrega.py novo` e termine com
   `python3 scripts/pacote_entrega.py validar <pasta do pacote>`. Nunca declare
   estado melhor que o permitido (PRONTO, COM RESSALVA ou BLOQUEADO).

## Preparação guiada

Antes de executar, rode `python3 scripts/preparo.py <arquivo do POP>` (por
exemplo `python3 scripts/preparo.py ../ac-fiscal/pops/FIS-34.md`) e siga a
mensagem: ela diz o que conferir e como orientar a contadora, pelo catálogo
comum `references/preparacao.json`. Item que falta: peça com os passos do
`orientar` do catálogo, um item por vez, e só siga quando a contadora
confirmar e você conseguir conferir.

Se o POP ainda não tem `ficha.preparo` (o script avisa), confira pelo menos os
itens abaixo, nesta ordem. O que faltar, peça com a frase da última coluna, em
passos curtos. Se faltar dado, ofereça o modelo (`roteiro_portal.py modelo`).

| Item do catálogo | O que é | Como a IA confere | O que pedir à contadora se faltar |
|---|---|---|---|
| `navegador`, `uso_do_computador` | Navegador ou uso do computador liberado | tenta ler a aba aberta (texto da página). Sem ferramenta de navegador ou de computador na sessão, o modo é guiado | "Para eu operar o portal, libere o navegador integrado do app Claude, a extensão Claude in Chrome ou o uso do computador, e abra o portal numa aba. Se preferir não liberar, eu guio e você clica: me avise e seguimos assim." |
| `login_portal`, `certificado_login`, `login_govbr` | Login da contadora no portal | a página aberta mostra a área logada (nome do usuário ou da empresa). A IA nunca entra por ela | "Entre no portal você mesma, com certificado digital ou gov.br (nunca me passe senha, código ou certificado). Deixe a tela inicial do serviço aberta e me avise quando estiver pronta." |
| desta executora | Perfil e empresa certos | lê o CNPJ ou nome da empresa na tela e compara com o `cliente.json` | "Troque o perfil ou a empresa no portal para a do cliente e me avise. Eu leio o CNPJ na tela para conferir." |
| `pasta_escritorio` | Pasta do escritório | o caminho existe e tem `Clientes/<cliente>/` | "Me diga qual é a pasta do escritório no seu computador (a que tem a pasta Clientes) e libere o acesso a ela." |
| `cadastro_cliente` | `cliente.json` válido | `python3 scripts/cliente.py validar <cliente.json>` | "O cadastro do cliente não está completo (o validador diz o campo). Complete o `cliente.json` ou me passe o dado e eu aponto onde ele entra. Posso gerar o modelo em `references/cliente.modelo.json`." |
| desta executora | Receita do portal | o arquivo da ficha (`meio.caminho`) existe e `scripts/receita.py validar` passa | "A receita deste portal ainda não foi escrita pela skill do departamento (falta `<nome do arquivo>`). Eu paro aqui. Peça a receita ou me diga o caminho em que você faz hoje, e eu anoto como lacuna." |
| `dado` | Dados da guia ou do pedido | `roteiro_portal.py montar` sem pendência | "Faltam estes dados: (lista das perguntas do roteiro). Se for mais fácil, copie o modelo que eu gero com `roteiro_portal.py modelo`, preencha e me devolva." |
| `dado` | Documentos do cliente | as `entradas` da ficha estão na pasta `entradas/` do pacote | "Preciso destes documentos do cliente: (lista da ficha). Salve na pasta do pacote ou me envie." |
| `pasta_downloads` | Pasta de downloads | o navegador salva na pasta do pacote | "Configure o navegador para baixar na pasta do pacote (`Clientes/<cliente>/<AAAA-MM>/<CÓDIGO>/`) ou, a cada arquivo, use Salvar como nela. Me avise o nome do arquivo." |
| desta executora | Modo guiado (RFB, PGFN, procuração) | a receita ou o portal é da RFB ou da PGFN | "Este portal é da Receita ou da PGFN e não pode ser operado por robô. Eu te guio passo a passo: você clica, eu leio e confiro. Comece abrindo o portal e fazendo o login." |

## Fluxo

1. **PREPARAR.** Abra o POP, leia a ficha e faça a Preparação guiada. Descubra
   a receita pela ficha (`meio.caminho`) ou pela tabela POP a POP. A receita é
   escrita pela skill do departamento: se não existir, pare e diga qual falta.
   Abra o pacote:
   `python3 scripts/pacote_entrega.py novo --raiz <pasta do escritório> --cliente "<cliente>" --competencia AAAA-MM --pop <CÓDIGO>`.
   Confira a receita: `python3 scripts/receita.py validar portais/<receita>.md`.
2. **REVISAR.** Monte o roteiro:
   `python3 scripts/roteiro_portal.py montar --receita portais/<receita>.md --cliente Clientes/<cliente>/cliente.json --dados dados.json --saida roteiro.json --md roteiro.md`.
   Sem `dados.json`, rode `roteiro_portal.py modelo --saida dados.json`. Leve as
   pendências à contadora como perguntas e monte de novo. Se a guia tem código de
   pagamento e o POP traz valor e vencimento esperados, anote-os para o passo 5.
3. **GATE HUMANO.** Mostre cliente, portal, competência, o ato (passo do gate) e
   os valores exatos do roteiro. Só com o "ok" explícito dela para aquele ato:
   `python3 scripts/roteiro_portal.py aprovar --roteiro roteiro.json --por "<nome>" --texto "<o que ela escreveu>"`.
   Se qualquer valor mudar depois, o ok deixa de valer e é pedido de novo.
4. **EXECUTAR.** Siga [references/navegador.md](references/navegador.md).
   Modo navegador: a IA opera, um passo por vez. Modo guiado: a contadora
   clica, seguindo o `roteiro.md`. Antes do passo do gate, leia o resumo da tela,
   grave `tela.json` e rode
   `python3 scripts/roteiro_portal.py conferir-tela --roteiro roteiro.json --tela tela.json`.
   DIVERGE ou RECUSADO: não faça o ato, registre como parado e chame a
   contadora. Captcha, dois fatores, certificado, erro ou tela diferente da
   receita: pare e chame a contadora.
5. **EVIDÊNCIA.** Salve o arquivo baixado no pacote. Se for guia com linha
   digitável, rode
   `python3 scripts/conferir_guia.py conferir --linha "<linha lida do PDF>" --valor <valor> --vencimento AAAA-MM-DD`
   (OK para seguir; DIVERGE ou INVALIDA: não encaminhe a guia). Registre:
   `python3 scripts/roteiro_portal.py registrar --roteiro roteiro.json --situacao concluido --arquivo <arquivo>...`
   (ou `--situacao parado --motivo "<motivo>"`), gere o resumo com
   `roteiro_portal.py relatorio` e escreva o `entrega.md`. Termine com
   `python3 scripts/pacote_entrega.py validar <pasta do pacote>`. Enviar a guia
   ao cliente e pagar ficam para depois, com novo ok da contadora.

## POP a POP

A receita é escrita pela skill do departamento. O nome do arquivo abaixo é o
combinado como padrão; vale o caminho da ficha do POP (`meio.caminho`). Receita
que não existe: pare e diga qual falta. Endereço e fonte de cada portal em
[references/portais.md](references/portais.md).

| POP | Título | Portal | Modo | Receita |
|---|---|---|---|---|
| DP-22 | Consulta e inscrição no PAT | PAT (MTE) | navegador | `portais/dp-22-pat.md` |
| DP-39 | Guia da multa do FGTS na rescisão | FGTS Digital | navegador | `portais/dp-39-fgts-multa-rescisao.md` |
| DP-40 | Guia rescisória no FGTS Digital | FGTS Digital | navegador | `portais/dp-40-fgts-digital-rescisoria.md` |
| DP-41 | Requerimento do seguro-desemprego | Empregador Web (MTE) | navegador | `portais/dp-41-seguro-desemprego.md` |
| FIS-34 | Geração do DAM em Curitiba | Prefeitura de Curitiba | navegador | `portais/fis-34-dam-curitiba.md` |
| FIS-42 | Cadastro na Receita Estadual do PR | Receita Estadual do PR | navegador | `portais/fis-42-cadastro-receita-pr.md` |
| FIS-44 | CSC da NFC-e na Receita Estadual do PR | Receita Estadual do PR | navegador | `portais/fis-44-csc-nfce-pr.md` |
| FIS-67 | Certidão de regularidade do FGTS | CRF (Caixa) | navegador | `portais/fis-67-crf-fgts.md` |
| FIS-69 | Parcelamento da dívida ativa | PGFN Regularize ou e-CAC | guiado | `portais/fis-69-parcelamento-divida-ativa.md` |
| FIS-72 | Parcelamento na PGFN | PGFN Regularize ou e-CAC | guiado | `portais/fis-72-parcelamento-pgfn.md` |
| SOC-12 | Abertura de empresa no Paraná | Empresa Fácil, Junta Comercial do PR (passos no portal da Receita: guiado) | navegador | `portais/soc-12-abertura-pr.md` |
| SOC-13 | Assinatura de processo na Junta Comercial | Empresa Fácil, Junta Comercial do PR | navegador | `portais/soc-13-assinatura-junta.md` |
| SOC-17 | Baixa de empresa no PR | Empresa Fácil, Junta Comercial do PR (passos no portal da Receita: guiado) | navegador | `portais/soc-17-baixa-pr.md` |

FIS-35, FIS-40, FIS-53, FIS-68 e FIS-73 (Receita e PGFN) saíram desta
executora: são checklists da `ac-fiscal` (nível E1), que a contadora faz no
portal com a IA guiando. O DP-27 (inscrição de obra no CNO) saiu pelo mesmo
motivo e agora é checklist da `ac-dp`, e o SOC-18 (cadastro de procuração no
e-CAC) virou checklist da `ac-societario`. Os endereços e as fontes desses portais continuam em
[references/portais.md](references/portais.md).

Procuração: a IA não clica, não preenche e não valida nada
no portal. Ela explica cada passo, a contadora faz tudo, e a IA só lê o
resultado que a contadora mostrar e confere com o POP.

## Nunca

- Agir em portal sem o ok gravado da contadora para o ato (emitir, gerar guia,
  transmitir, protocolar, pagar, enviar, assinar), nem depois que um valor
  mudou.
- Pedir, ler, digitar ou guardar senha, token, código de dois fatores ou
  certificado. O login é sempre da contadora.
- Resolver ou contornar captcha, dois fatores ou aviso de segurança.
- Operar portal da RFB ou da PGFN pelo navegador ou pelo computador: modo
  guiado sempre. Procuração e autorização de acesso no e-CAC: a contadora
  sempre (IN RFB 2.320/2026, art. 13).
- Inventar endereço, menu, código ou valor. Sem fonte, `LACUNA DE FONTE
  OFICIAL` e pergunta à contadora.
- Escolher valor, código de receita, regime ou prazo no lugar do POP ou da
  contadora.
- Enviar a guia ao cliente ou pagar sem novo ok.
- Usar dado de cliente real em teste. Testes só com a Tech Fictícia Ltda e
  portais de mentira.

Ao abrir `pops/<CÓDIGO>.md`, abra também `references/aulas/<CÓDIGO>.md` se
existir. É o que as aulas ensinam e ainda não está no POP: use como sugestão e
diga à contadora que ainda não foi validado pela Day.
