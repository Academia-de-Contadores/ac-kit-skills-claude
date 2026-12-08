# Contrato de entrega

Vale para todo POP executado por uma skill de departamento. A cópia desta
skill é gerada a partir de `escritorio/comum/contrato-entrega.md` no ac-skills.
Não edite a cópia.

O objetivo é devolver o serviço feito e conferível, não um checklist. Todo
serviço passa por cinco estados e termina num pacote de entrega.

## 1. Preparar

Antes de tudo, faça a **preparação guiada**: rode
`python3 scripts/preparo.py <arquivo do POP>` (ou leia `ficha.preparo` com o
catálogo `references/preparacao.json`). Ela diz o que conferir antes de
executar (navegador, uso do computador, Drive, pasta do escritório, login no
portal com certificado ou gov.br, Domínio aberto, cadastro do cliente, dados
do mês) e o que dizer à contadora quando algo falta, com o modelo de exemplo
para preencher. Confira cada item, peça o que falta de uma vez só e espere o
"pronto" dela. Nunca peça senha, PIN ou código. Item obrigatório que não pode
ser atendido: siga pelo caminho de reserva do catálogo e diga isso na entrega;
sem caminho de reserva, pare e registre BLOQUEADO.

1. Abra `pops/<CÓDIGO>.md` e leia primeiro a ficha (bloco `ficha:` no topo do
   arquivo). Depois leia o aviso de legislação, se houver, e o passo a passo.
2. Campos listados em `ficha.a_conferir` são proposta, ainda não conferida pela
   Day. Use como ponto de partida e diga isso uma vez na entrega. Com
   `conferido_por: pendente`, o melhor estado possível é COM RESSALVA.
3. Peça de uma vez só, numa lista numerada, os documentos de `entradas` que
   faltam e as perguntas de `entrevista` ainda sem resposta (no máximo três
   perguntas). Lista vazia: monte a lista pelo passo a passo e avise que ela
   não foi conferida pela Day.
4. Se algo de `pare_se` acontecer, pare, diga o motivo e não entregue como
   pronto.
5. Crie o pacote e guarde as entradas:
   `python3 scripts/pacote_entrega.py novo --raiz <pasta do escritório> --cliente "<cliente>" --competencia AAAA-MM --pop <CÓDIGO>`
   e, para cada arquivo recebido,
   `python3 scripts/pacote_entrega.py registrar-entrada <pasta do pacote> <arquivo> --documento "<documento da ficha>"`.
6. Faça o trabalho até o fim: memória de cálculo, minuta, planilha, arquivo de
   importação, dados da nota, o que `ficha.entrega` descreve.

## 2. Revisar

Confira o próprio trabalho contra a ficha: cada entrada usada, cada `pare_se`,
cada número, cada fonte e o `reverificar_em`. Liste pendências e divergências.

## 3. Gate humano

Se `ficha.ato_externo` for true (emitir, transmitir, protocolar, pagar, enviar
ao cliente ou a órgão), mostre o resumo com sistema, cliente, competência e
valores exatos e pare. Só siga com um ok explícito da contadora para aquele
ato. Aprovar o plano não é aprovar o envio.

## 4. Executar

Só depois do ok, no computador da contadora, com o navegador e o login dela.
Captcha, dois fatores, certificado ou tela diferente da receita: pare e chame
a contadora. Nunca peça, leia ou guarde senha, token ou certificado.

**e-CAC e Portal de Serviços da RFB: nenhuma automação** (IN RFB 2.320/2026,
art. 13, e Termo de Uso da RFB). A IA prepara, a contadora clica. Sem
executora pronta, entregue tudo pronto para ela fazer e diga que essa parte é
manual.

## 5. Evidência

Grave no `entrega.md` do pacote o que foi produzido, as conferências, as
fontes, as pendências e o que a contadora decide. Depois rode:

`python3 scripts/pacote_entrega.py validar <pasta do pacote>`

O validador calcula o melhor estado permitido. Nunca declare um estado melhor
que esse. Termine dizendo o estado e, em até cinco linhas, o que conferir.

## Pacote de entrega

Pasta `Clientes/<cliente>/<AAAA-MM>/<CÓDIGO>/` na pasta do escritório da
contadora (nunca no GitHub nem no kit), com `entrega.md`, `entradas/` e os
arquivos produzidos. O `entrega.md` tem frontmatter (`pop`,
`pop_conferido_por`, `skill`, `cliente`, `competencia`, `gerado_em`, `estado`,
`entradas` com `sha256`, `produzidos`, `fontes` com `id`, `vigencia` e
`verificado_em`, `reverificar_em`, `ressalvas`, `bloqueios`) e estas seções,
nesta ordem: Entradas, O que foi produzido, Conferências, Fontes, Pendências e
lacunas, Para a contadora decidir, Estado final.

Sem acesso à pasta (chat): gere o `entrega.md` e os arquivos para baixar. Se
não conseguir rodar o validador, diga que o pacote não foi validado.

## Estados finais

| Estado | Quando |
|---|---|
| BLOQUEADO | Há bloqueio; falta entrada obrigatória que muda o resultado; caiu num `pare_se`; ou há `LACUNA DE FONTE OFICIAL` sem ressalva que a trate |
| COM RESSALVA | Há ressalva (divergência, documento faltando que não muda o resultado, decisão da contadora); POP com `conferido_por: pendente`; `reverificar_em` do POP ou do pacote já passou; ou fonte sem data de verificação |
| PRONTO | Nada acima. A contadora só confere |

O validador só enxerga o frontmatter e o corpo: registre cada `pare_se` que
aconteceu em `bloqueios` e cada divergência ou falta que não muda o resultado
em `ressalvas`. Cada ressalva vira um item numerado em "Para a contadora
decidir".

## Quatro regras

1. **O aviso de legislação no topo do POP manda no passo a passo antigo.** Se
   o aviso diz que a regra mudou, siga o aviso, mesmo que o texto da Day
   embaixo ainda não tenha mudado, e diga isso na entrega.
2. **Notícia não sustenta regra.** Toda regra cita a fonte pelo id da base, no
   formato `pasta:id` (por exemplo `dp:dp-034`), de preferência entre as
   `fontes` da ficha. Sem fonte oficial vigente, escreva
   `LACUNA DE FONTE OFICIAL` e não preencha por plausibilidade. O título, o
   link, a vigência e o `verificado_em` de cada id citado nas fichas estão em
   `fontes-oficiais.json`, na raiz da skill: use esse arquivo para preencher
   `fontes` no `entrega.md`.
3. **Número só de script.** Valor calculado sai do script de
   `ficha.calculo.script` com a tabela datada de `ficha.calculo.dados`. Sem
   script, mostre a memória de cálculo linha a linha marcada como simulação,
   registre a ressalva "conta feita sem script" e não entregue como PRONTO.
4. **No kit público, citar e não copiar.** Fonte com licença restrita (gov.br
   CC BY-ND, livro pago, Econet, Bravy e similares) entra só por id e link,
   nunca pelo texto. Ato oficial (lei, decreto, IN, portaria) pode ser citado.

Dado de cliente fica na pasta do escritório e na conversa da contadora. Nunca
vai para o GitHub, para o kit ou para exemplo.
