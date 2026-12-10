---
name: ac-irpf
description: Use na temporada do IRPF quando um POP pedir comunicado, lista de documentos, análise contra malha, DARF de quota ou cópia da declaração de um cliente pessoa física.
---

# IRPF do escritório (executora)

> v0.1.0 · beta · validada pela Day em dezembro de 2026. Em uso pelas alunas para
> achar os gargalos: o que travar, relate pela skill ac-feedback. Todo ato em portal ou
> no Domínio continua só depois do ok da contadora.

## O que esta skill faz

Faz a parte operacional do IRPF de um cliente pessoa física: triagem, lista de
documentos por perfil, conferência anti-malha entre informes e declaração e o
pacote para a contadora transmitir. A transmissão é sempre da contadora, no
programa da Receita ou no Meu Imposto de Renda. A IA não opera sistema da RFB,
não entra no e-CAC e não decide regra: limite, prazo e valor só valem com fonte
por id da base. Sem fonte, vale `LACUNA DE FONTE OFICIAL` e a IA pede a
conferência da contadora. Imposto e restituição saem do programa da Receita,
nunca de conta da IA.

Regras e passos em [references/irpf.md](references/irpf.md); tabela de regras
em `dados/irpf-2026.json` (ano-calendário 2025) e `dados/irpf-2027.json`
(ano-calendário 2026, com a Lei 15.270; prazo e limites ainda LACUNA DE FONTE
OFICIAL). A triagem escolhe pelo ano do questionário.

## Scripts

Só biblioteca padrão, testes em `tests/test_irpf.py`.

| Script | Para quê |
|---|---|
| `scripts/triagem_irpf.py modelo` | grava o questionário de exemplo (ou `--tipo limites`) para a contadora copiar |
| `scripts/triagem_irpf.py triar` | perfil, obrigatoriedade com regra e fonte, lista de documentos sem duplicar, classe de complexidade (preço não é calculado) |
| `scripts/conferir_informes.py modelo` | grava informes e declaração de exemplo |
| `scripts/conferir_informes.py conferir` | anti-malha: achados `bloqueia`, `pergunta` ou `aviso`, cada um com o que fazer |
| `scripts/pacote_irpf.py resumo` | resumo final para a contadora conferir |
| `scripts/pacote_irpf.py aprovar` | guarda o ok dela com o hash da declaração conferida, da conferência e do resumo |
| `scripts/pacote_irpf.py registrar` | confere CPF, ano e resultado do recibo com o aprovado e grava o sha256 |
| `scripts/preparo.py` | cópia comum: monta a preparação guiada do POP (o que conferir e como orientar a contadora) |

## Contrato de entrega

Os POPs desta executora ficam em `../ac-fiscal/pops/` (FIS-20, FIS-51, FIS-52)
e `../ac-comercial/pops/` (COM-31). Siga
[references/contrato-entrega.md](references/contrato-entrega.md):

1. Leia primeiro a ficha do POP (bloco `ficha:` no topo). Campo em `a_conferir` é proposta ainda não conferida pela Day: diga isso uma vez.
2. Peça de uma vez só as `entradas` que faltam e as perguntas da `entrevista` (no máximo três). Se algo de `pare_se` acontecer, pare e diga o motivo.
3. Cite cada regra pelo id da fonte (`pasta:id`). Sem fonte oficial vigente: `LACUNA DE FONTE OFICIAL`. Notícia não sustenta regra.
4. Número calculado só sai de script. Sem script, é simulação e a entrega não sai como PRONTO.
5. O aviso de legislação no topo do POP manda no passo a passo antigo (os valores do kit são de 2026 e precisam de conferência).
6. Com `ato_externo: true`, pare no gate humano: resumo com cliente, ano e resultado, e espere o ok escrito da contadora. e-CAC e Meu Imposto de Renda: a IA prepara, a contadora clica.
7. Abra o pacote com `python3 scripts/pacote_entrega.py novo --raiz <pasta do escritório> --cliente "<cliente>" --competencia AAAA-MM --pop <CÓDIGO>` e termine com `python3 scripts/pacote_entrega.py validar <pasta do pacote>`. Nunca declare estado melhor que o permitido.

## Preparação guiada

Antes de executar, rode `python3 scripts/preparo.py <arquivo do POP>` (por
exemplo `python3 scripts/preparo.py ../ac-fiscal/pops/FIS-51.md`) e siga a
mensagem: ela diz o que conferir e como orientar a contadora, pelo catálogo
comum `references/preparacao.json`. Item que falta: peça com os passos do
`orientar` do catálogo, um item por vez, e só siga quando a contadora
confirmar e você conseguir conferir.

Se o POP ainda não tem `ficha.preparo` (o script avisa), confira pelo menos os
itens abaixo e, se faltar, diga ao pé da letra a frase da última coluna. Se
faltar dado, ofereça o modelo (`modelo` de cada script).

| Item do catálogo | O que é | Como a IA confere | O que pedir à contadora se faltar |
|---|---|---|---|
| `pasta_escritorio`, `cadastro_cliente` | Pasta do escritório | Existe `Clientes/<cliente>/` com `cliente.json` que passa em `scripts/cliente.py validar` | "Preciso da pasta do escritório no meu acesso. 1) Conecte o Drive ou escolha a pasta no app. 2) Diga qual é a pasta do cliente. 3) Se não houver cliente.json, copio o modelo para você preencher." |
| `dado` | Questionário respondido | Existe `questionario.json` do cliente e `triar` roda sem erro | "Falta o questionário do cliente. 1) Rode ou peça `triagem_irpf.py modelo --saida questionario.json`, que gera um exemplo preenchido com cliente fictício. 2) Copie, troque pelas respostas do cliente (true, false ou null se ele ainda não respondeu). 3) Me devolva o arquivo." |
| desta executora | Autorização de IA do cliente | Campo `autorizou_uso_de_ia` é true | "O cliente ainda não autorizou o uso de IA nos documentos dele. Defina a regra de LGPD e registre o aceite no questionário antes de eu abrir os arquivos." |
| `dado` | Limites e prazo do exercício | `triagem.regras_com_lacuna` vazio, ou arquivo `limites.json` com fonte e data | "A base não tem os limites de obrigatoriedade nem o prazo deste exercício. 1) Abra o site da Receita (perguntas e respostas da DIRPF, `fiscal:FIS-KB-036`). 2) Rode `triagem_irpf.py modelo --tipo limites`. 3) Preencha limite, fonte e data só do que você conferiu e me devolva." |
| `dado` | Informes e comprovantes recebidos | Cada documento essencial da triagem está registrado em `entradas/` do pacote | "Faltam documentos do cliente. Vou pedir pela skill ac-coleta-documentos com a lista da triagem (informes, recibos médicos com CPF ou CNPJ, comprovantes de bens). Você aprova a mensagem antes de eu enviar." |
| `dado` | Cópia da declaração anterior | Arquivo da declaração e do recibo do ano anterior na pasta | "Preciso da declaração do ano anterior. 1) Se foi feita por nós, indique a pasta. 2) Se não, peça ao cliente ou baixe a cópia no e-CAC, logada. Eu não entro no e-CAC." |
| `login_govbr`, `certificado_login` | Programa da Receita ou Meu Imposto de Renda aberto | Só a contadora sabe: peça a confirmação | "Abra o programa do IRPF ou o Meu Imposto de Renda e entre com o seu login (certificado ou gov.br). Avise quando estiver na declaração do cliente. Nunca me passe senha, token ou código." |
| `uso_do_computador`, `navegador` | Uso do computador ou navegador liberado | Só para ler a tela do programa; sem ele a IA trabalha com o arquivo que a contadora enviar | "Se quiser que eu leia a tela, libere o uso do computador ou do navegador no app. Se preferir, tire um print ou exporte o resumo da declaração e me envie." |
| `dado` | Informes e declaração em JSON para o anti-malha | `conferir_informes.py conferir` roda sem erro de entrada | "Para conferir o anti-malha preciso de dois arquivos: informes e declaração. Rode `conferir_informes.py modelo` para ver o formato. Eu monto a partir dos PDFs e da declaração que você exportar; você confere." |

## Fluxo

1. **PREPARAR.** Preparação guiada acima. Abra o pacote do POP. Triagem:
   `python3 scripts/triagem_irpf.py triar --questionario questionario.json --saida triagem.json --md triagem.md [--limites limites.json]`.
   Leia as lacunas e os avisos em voz alta para a contadora.
2. **REVISAR.** Depois dos documentos e do preenchimento, rode
   `python3 scripts/conferir_informes.py conferir --informes informes.json --declaracao declaracao.json --saida conferencia.json [--respostas respostas.json]`.
   Achado que bloqueia: mostre à contadora com a ação sugerida. Ela resolve ou
   registra a decisão em `respostas.json`; depois rode de novo.
3. **GATE HUMANO.** `python3 scripts/pacote_irpf.py resumo --declaracao declaracao.json --conferencia conferencia.json --saida resumo.md`
   e mostre o resumo. Só com o ok escrito:
   `python3 scripts/pacote_irpf.py aprovar --declaracao declaracao.json --conferencia conferencia.json --resumo resumo.md --por "<nome>" --texto "<o que ela escreveu>" --saida aprovacao.json`.
   Recusado = a declaração mudou ou há achado aberto: volte ao passo 2.
4. **EXECUTAR.** Quem transmite é a contadora, no programa da Receita ou no
   Meu Imposto de Renda. A IA espera e orienta, se pedida, passo a passo.
5. **EVIDÊNCIA.** Com o recibo salvo na pasta, a IA lê CPF, ano, resultado e
   valor e grava `campos-recibo.json`;
   `python3 scripts/pacote_irpf.py registrar --aprovacao aprovacao.json --recibo <recibo> --campos campos-recibo.json --saida registro.json`.
   DIVERGE: não marque como transmitida, chame a contadora. OK: registre
   "transmitida" na Planilha de Controle de Entregas e termine com
   `pacote_entrega.py validar`.

## POP a POP

| POP | Título | Nível | O que a IA entrega | Meio e modo |
|---|---|---|---|---|
| FIS-20 | IRPF com processo blindado | E2 | triagem, conferência anti-malha, resumo, aprovação e registro do recibo (fluxo completo) | programa da Receita ou Meu Imposto de Renda, e-CAC: guiado, a contadora clica |
| FIS-51 | Apresentação do IRPF 2026 | E0 | texto da apresentação com limites e prazos só dos que têm fonte; o resto marcado `LACUNA DE FONTE OFICIAL` para a contadora conferir | canal do escritório; envio só com ok |
| FIS-52 | Checklist de documentos para o IR | E2 | lista de documentos por perfil, sem duplicar, com o que já veio e o que falta, e a mensagem pronta | e-mail ou WhatsApp do escritório; envio só com ok |
| COM-31 | Vender a declaração por pacote | E1 | classe de complexidade com os motivos, para escolher o pacote; sem preço (vem do COM-31, do FIN-03 e da contadora) | Notion e WhatsApp do escritório; envio só com ok |

## Nunca

- Transmitir a declaração, nem clicar em "Transmitir" ou "Enviar" em lugar da contadora.
- Operar o e-CAC, o Portal de Serviços ou procuração e autorização de acesso (IN RFB 2.320/2026, art. 13, `comum:RFB-28`).
- Pedir, ler, digitar ou guardar senha, token, código de dois fatores ou certificado.
- Inventar regra, limite, prazo ou dedução, ou usar valor de memória, do kit ou de notícia. Sem fonte da base: `LACUNA DE FONTE OFICIAL`.
- Aplicar na declaração de 2026 o que a Lei 15.270 só põe a partir do exercício 2027 (`fiscal:FIS-KB-014`), ou calcular de cabeça o IRPF mínimo de 2027: ele sai do programa da Receita.
- Calcular imposto ou preço de honorário: o imposto sai do programa da Receita e o pacote e o preço vêm da contadora.
- Enviar documento, lista ou mensagem ao cliente sem o ok dela.
- Usar cliente real em teste: só os fictícios de `tests/fixtures/ac-irpf/`.

Ao abrir `pops/<CÓDIGO>.md`, abra também `references/aulas/<CÓDIGO>.md` se existir.
