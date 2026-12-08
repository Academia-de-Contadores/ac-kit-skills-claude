---
name: ac-integra-contador
description: "Use quando um POP pedir PGDAS-D, DAS, DAS-MEI, DCTFWeb, parcelamentos do Simples e do MEI ou DARF: prepara a lista para a contadora transmitir e, quando houver contrato do Integra Contador (Serpro), monta a chamada da API oficial."
---

# Executora do Integra Contador (Serpro e sistemas da RFB)

> v0.1.0 · beta · validada pela Day em dezembro de 2026. Em uso pelas alunas para
> achar os gargalos: o que travar, relate pela skill ac-feedback. Todo ato em portal ou
> no Domínio continua só depois do ok da contadora.

**Até a AC decidir a tarefa T02, o modo é "preparar"** (padrão): a IA prepara
tudo, a contadora faz no portal da RFB, a IA confere o recibo ou a guia. O modo
"api" (cliente da API do Integra Contador) está pronto e testado com rede
simulada, mas desligado até a AC ligar.

## O que esta skill faz

Executa os 9 POPs de nível A do Fiscal que acontecem em sistemas da RFB (PGMEI,
PGDAS-D, Sicalc, DCTFWeb, parcelamentos). Esses sistemas não têm automação de
navegador: modo guiado (IN RFB 2.320/2026, art. 13, `comum:RFB-28`). Login e
procuração no e-CAC são sempre da contadora.

- **Modo preparar (padrão).** Monta o roteiro do POP com o cadastro e os dados do
  mês, lista o que falta, guarda o ok da contadora com hash, lê o recibo ou a guia
  que ela gerou e confere valor, período e CNPJ contra o preparado.
- **Modo api (desligado).** Monta o pedido e, só com `habilitado: true` no arquivo de
  configuração dela e a flag `--confirmo-t02`, chama o Integra Contador
  (`softwares:IC-03`, `softwares:IC-04`). Detalhes em
  [references/integra-contador.md](references/integra-contador.md).

A skill não decide tributação nem calcula imposto. O valor da guia vem do portal
ou de script da `ac-fiscal`; aqui ele só é conferido.

## Scripts

Só biblioteca padrão. Testes em `tests/test_integra_contador.py`.

| Script | Para quê |
|---|---|
| `scripts/preparar_checklist.py modelo` | grava um exemplo preenchido (Tech Fictícia) dos dados do mês ou das notas, em JSON ou CSV, para a contadora copiar |
| `scripts/preparar_checklist.py montar` | lê `checklists/<COD>.md`, preenche com cliente e dados, lista pendências, grava `preparo.json` e o roteiro `preparo.md` |
| `scripts/preparar_checklist.py aprovar` | guarda quem aprovou, quando, o texto dela e o hash do conteúdo; recusa com pendência aberta |
| `scripts/preparar_checklist.py registrar` | confere os campos lidos do recibo ou da guia contra o preparado e grava o sha256 do arquivo; DIVERGE vira pendência |
| `scripts/preparar_checklist.py relatorio` | situação, pendências e documentos registrados |
| `scripts/integra_api.py servicos` | idSistema e idServico de cada POP, com fonte (`dados/servicos-integra.json`) |
| `scripts/integra_api.py simular` | monta o pedido da API sem rede |
| `scripts/integra_api.py autenticar` e `chamar` | modo api: recusam sem `habilitado: true` e `--confirmo-t02`; Declarar e Emitir exigem o preparo aprovado |
| `scripts/preparo.py` | cópia comum: monta a preparação guiada do POP (o que conferir e como orientar a contadora) |

## Contrato de entrega

Os POPs ficam na `ac-fiscal` (`../ac-fiscal/pops/<COD>.md`). Siga
[references/contrato-entrega.md](references/contrato-entrega.md):

1. Leia primeiro a ficha do POP (bloco `ficha:` no topo). Campo em `a_conferir` é
   proposta ainda não conferida pela Day: diga isso uma vez na entrega.
2. Peça de uma vez só as `entradas` que faltam e as perguntas da `entrevista` (no
   máximo três). Se algo de `pare_se` acontecer, pare e diga o motivo.
3. Cite cada regra pelo id da fonte, no formato `pasta:id`. Sem fonte oficial
   vigente, escreva `LACUNA DE FONTE OFICIAL`. Notícia não sustenta regra.
4. Número calculado só sai de script (`calculo.script`). Sem script, a conta é
   simulação e a entrega não sai como PRONTO.
5. O aviso de legislação no topo do POP manda no passo a passo antigo.
6. Com `ato_externo: true`, pare no gate humano: mostre cliente, competência e
   valores e espere o ok explícito da contadora. e-CAC e Portal de Serviços: a IA
   prepara, a contadora clica.
7. Abra o pacote com `python3 scripts/pacote_entrega.py novo` e termine com
   `python3 scripts/pacote_entrega.py validar <pasta do pacote>`. Nunca declare
   estado melhor que o permitido (PRONTO, COM RESSALVA ou BLOQUEADO).

## Preparação guiada

Antes de executar, rode `python3 scripts/preparo.py <arquivo do POP>` (por
exemplo `python3 scripts/preparo.py ../ac-fiscal/pops/FIS-36.md`) e siga a
mensagem: ela diz o que conferir e como orientar a contadora, pelo catálogo
comum `references/preparacao.json`. Item que falta: peça com os passos do
`orientar` do catálogo, um item por vez, e só siga quando a contadora
confirmar e você conseguir conferir.

Se o POP ainda não tem `ficha.preparo` (o script avisa), confira pelo menos os
itens abaixo. Se faltar, diga a frase da última coluna, em passos curtos. Se
faltar dado, ofereça o modelo (`preparar_checklist.py modelo`).

| Item do catálogo | O que é | Como a IA confere | O que pedir à contadora se faltar |
|---|---|---|---|
| `pasta_escritorio` | Pasta do escritório | existe `Clientes/<cliente>/` no computador dela | "Preciso da pasta do escritório. Me diga onde ela fica (ou conecte o Drive) e eu crio `Clientes/<cliente>/<AAAA-MM>/<CÓDIGO>/` lá." |
| `cadastro_cliente` | `cliente.json` válido | `python3 scripts/cliente.py validar Clientes/<cliente>/cliente.json` | "O cadastro do cliente está incompleto: faltam [campos que o validador citou]. Me passe os dados ou preencha o `cliente.json` (modelo em `references/cliente.modelo.json`). Sem senha." |
| `dado` | Dados apurados do mês | o arquivo de dados existe e `montar` não lista pendência de dado | "Preciso dos dados do mês: receita bruta, valor apurado e vencimento. Rodo `preparar_checklist.py modelo` e te mostro um exemplo; copie, troque pelos números do cliente e me devolva. Se tiver as notas do mês, mande a planilha (modelo com `--tipo notas`)." |
| `certificado_login`, `login_govbr` | Modo preparar: acesso ao portal | pergunto se ela está logada no portal da RFB | "Abra o portal da Receita deste POP e entre com certificado digital ou gov.br. Eu não peço nem vejo senha. Avise quando estiver dentro." |
| `pasta_downloads` | Modo preparar: ver o resultado | ela me envia o PDF do recibo ou da guia | "Quando terminar no portal, baixe o PDF do recibo ou da guia e me mande o arquivo. Se o seu navegador estiver liberado para o app Claude, eu leio a tela; senão, o PDF basta." |
| desta executora | Modo api: contrato Serpro | `integra_api.py autenticar` recusa por `habilitado` | "A API só liga depois da decisão T02 da AC e do contrato no Serpro. Até lá usamos o modo preparar." |
| desta executora | Modo api: chaves | arquivo de configuração fora do repositório com os campos do modelo | "Crie o arquivo de configuração fora do repositório, com a Consumer Key e o Secret da Área do Cliente Serpro. Não me mande esses valores; eu só uso o caminho do arquivo." |
| desta executora | Modo api: certificado em PEM | os dois caminhos do certificado existem | "O e-CNPJ vem em .pfx. Converta para dois arquivos PEM (certificado e chave) fora do repositório e me diga os caminhos, nunca a senha." |
| desta executora | Modo api: procuração | pergunto se o cliente já deu a autorização no e-CAC com o código do serviço (`dados/servicos-integra.json`) | "Faça a procuração do cliente no e-CAC com o código do serviço (tabela `softwares:IC-02`). Eu não automatizo isso." |

## Fluxo: preparar, revisar, gate humano, executar, evidência

Modo preparar, para os 9 POPs.

1. **PREPARAR.** Confira a Preparação guiada. Monte o preparo:
   `python3 scripts/preparar_checklist.py montar --checklist checklists/FIS-36.md --cliente Clientes/<cliente>/cliente.json --competencia 2026-11 --dados dados.json --saida preparo.json --md preparo.md`.
   Pendência de dado: peça à contadora (com o modelo) e monte de novo.
2. **REVISAR.** Mostre `preparo.md`: passos, CNPJ, período e valor esperado. Pare se
   algo de `pare_se` da ficha acontecer.
3. **GATE HUMANO.** Peça o ok explícito da contadora para transmitir ou emitir e
   registre o que ela escreveu:
   `python3 scripts/preparar_checklist.py aprovar --preparo preparo.json --por "<nome>" --texto "<o que ela escreveu>"`.
   Sem o ok, ou se o preparo mudar depois dele, `registrar` e a API recusam.
4. **EXECUTAR.** A contadora segue o roteiro no portal da RFB, com o login dela. A IA
   acompanha passo a passo. Captcha, dois fatores, erro ou tela diferente do roteiro:
   parar e chamar a contadora.
5. **EVIDÊNCIA.** Com o PDF em mãos, a IA lê número do recibo, valor, vencimento, linha
   digitável, período e CNPJ, grava em `campos.json` e roda
   `python3 scripts/preparar_checklist.py registrar --preparo preparo.json --arquivo recibo.pdf --campos campos.json`.
   DIVERGE: não siga, a contadora decide. Depois `relatorio`, copie o PDF para o
   pacote do POP e valide com `pacote_entrega.py`.

Modo api (só depois da T02): `python3 scripts/integra_api.py simular --config <config fora do repositório> --preparo preparo.json`
mostra o pedido; `chamar ... --confirmo-t02` envia. O resultado entra no pacote do
mesmo jeito e é conferido com `registrar`.

## POP a POP

Checklists em `checklists/<COD>.md` (escritos por outra thread; passos numerados e
frontmatter opcional `integra: {id_sistema, id_servico}`). Serviço Integra de
`dados/servicos-integra.json`; null = LACUNA DE FONTE OFICIAL.

| Código | Título | Checklist | Serviço Integra (`softwares:IC-01`) | Modo |
|---|---|---|---|---|
| FIS-31 | Guia mensal do MEI | `checklists/FIS-31.md` (PGMEI) | PGMEI GERARDASPDF21 e GERARDASCODBARRA22; tipo LACUNA | preparar |
| FIS-33 | Guias de PIS, COFINS, CSLL, IRPJ e contribuições de PJ a PJ | `checklists/FIS-33.md` (Sicalc) | SICALC 51, 52, 53; idServico LACUNA | preparar |
| FIS-36 | Simples Nacional com movimento | `checklists/FIS-36.md` (PGDAS-D) | PGDASD TRANSDECLARACAO11 (Declarar) e GERARDAS12 (Emitir) | preparar |
| FIS-37 | Simples Nacional sem movimento | `checklists/FIS-37.md` (PGDAS-D) | PGDASD TRANSDECLARACAO11 (Declarar) | preparar |
| FIS-45 | DCTF com movimento | `checklists/FIS-45.md` (DCTFWeb) | DCTFWEB TRANSDECLARACAO310, GERARGUIA31; tipo LACUNA | preparar |
| FIS-46 | DCTF sem movimento | `checklists/FIS-46.md` (DCTFWeb) | DCTFWEB TRANSDECLARACAO310; tipo LACUNA | preparar |
| FIS-54 | DARF das quotas do IRPF | `checklists/FIS-54.md` (Sicalc) | SICALC 51, 52, 53; atendimento da quota do IRPF LACUNA | preparar |
| FIS-70 | Guia de parcelamento do MEI | `checklists/FIS-70.md` (parcelamento do MEI) | PARCMEI; idServico LACUNA | preparar |
| FIS-71 | Guia de parcelamento do Simples Nacional | `checklists/FIS-71.md` (parcelamento do SN) | PARCSN; idServico LACUNA | preparar |

O modo api só vale onde a tabela traz idSistema, idServico e tipo com fonte. O
catálogo não cobre o pedido de novo parcelamento: esse é sempre no portal.

## Nunca

- Transmitir, emitir, pagar ou protocolar sem o ok da contadora e o `aprovar` com hash.
- Pedir, ler, digitar ou guardar senha, token, código de dois fatores ou certificado.
  Consumer Key e Secret ficam só no arquivo de configuração dela, fora do repositório.
- Automatizar procuração ou autorização de acesso no e-CAC (IN RFB 2.320/2026, art. 13).
- Chamar a rede com o modo api desligado ou sem `--confirmo-t02`.
- Inventar idSistema, idServico, versão, endpoint ou preço: sem fonte, LACUNA DE FONTE OFICIAL.
- Escolher valor, código de receita ou alíquota. O valor vem do portal ou de script.
- Usar cliente real em teste: só os fictícios de `escritorio/clientes-ficticios/`.
