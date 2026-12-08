---
name: ac-notas-fiscais
description: Use quando a contadora pedir para emitir, cancelar ou substituir NFS-e (Emissor Nacional ou MEI) ou baixar o XML das notas do mês de um ou mais clientes, operando o portal no navegador dela com aprovação do lote antes de emitir e conferência do XML contra o lote depois.
---

# Notas fiscais (executora)

> v0.1.0 · beta · validada pela Day em dezembro de 2026. Em uso pelas alunas para
> achar os gargalos: o que travar, relate pela skill ac-feedback. Todo ato em portal ou
> no Domínio continua só depois do ok da contadora.

## O que esta skill faz

Opera o portal de notas no navegador da contadora (navegador integrado do app
Claude ou Claude in Chrome), no computador e com o login dela, e devolve
evidência: número da nota, XML, DANFS-e e a conferência XML x lote. Não decide
tributação: código de tributação nacional, NBS, alíquota e retenção vêm da
ficha do cliente ou da `ac-fiscal`. Sem esses dados a nota não entra no lote.

Automação pelo navegador no Emissor Nacional: decisão da AC de 30/11/2026,
ciente do Termo de Uso da RFB, item 7.2.2 (`softwares:ECAC-06`,
`fiscal:FIS-KB-150`; sanção prevista: bloqueio do acesso). Procurações e
autorizações de acesso no e-CAC ficam fora de qualquer automação (IN RFB
2.320/2026, art. 13, `comum:RFB-28`).

Contrato: PREPARAR → REVISAR → GATE HUMANO → EXECUTAR → EVIDÊNCIA.

Scripts (só biblioteca padrão, testes em `tests/test_notas_fiscais.py`, `tests/test_listagem_notas.py`,
`tests/test_inventario_xml.py`, `tests/test_ler_nfe.py` e `tests/test_nota_mei.py`):

| Script | Para quê |
|---|---|
| `scripts/montar_lote.py montar` | lote.json: cada nota `pronta`, `pergunta` ou `fora`, com o motivo e a origem de cada dado |
| `scripts/montar_lote.py aprovar` | guarda o ok da contadora (quem, quando, o texto dela); só linha `pronta` |
| `scripts/montar_lote.py roteiro` | quadro campo a campo das notas com ok: o que a IA preenche e o modo manual de reserva |
| `scripts/montar_lote.py conferir-tela` | confere o resumo da tela com a linha aprovada antes de clicar em Emitir |
| `scripts/montar_lote.py registrar` | registra emitida (número e chave lidos do XML), cancelada ou parada |
| `scripts/ler_nfse_nacional.py conferir` | lê o XML nacional e devolve OK ou DIVERGE por nota contra o lote |
| `scripts/montar_lote.py relatorio` | "N emitidas, M paradas (motivo)", aguardando ok, perguntas e fora |
| `scripts/listagem_notas.py conferir` | confere a listagem do mês (FIS-55) e gera o pedido do lote do FIS-63 só com as linhas prontas |
| `scripts/inventario_xml.py` | inventário do XML baixado de portal municipal (FIS-56 e FIS-57): sha256, quantidade e CNPJ, sem ler o leiaute |
| `scripts/ler_nfe.py conferir` | lê NF-e e NFC-e (FIS-58 e FIS-60): emitente, competência, canceladas, inutilizadas, buracos e total |
| `scripts/nota_mei.py` | NFS-e do MEI (FIS-59): teto do ano, rascunho da nota e ok da contadora |

## Contrato de entrega

Os POPs desta executora ficam na `ac-fiscal` (`../ac-fiscal/pops/FIS-63.md` no
Emissor Nacional, `../ac-fiscal/pops/FIS-59.md` no MEI e FIS-55 a FIS-62 para
listagem, XML e portais municipais e estadual). Siga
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
   PRONTO.
5. O aviso de legislação no topo do POP manda no passo a passo antigo.
6. Com `ato_externo: true`, pare no gate humano: mostre o resumo com cliente,
   competência e valores e espere o ok explícito da contadora. e-CAC e Portal
   de Serviços da RFB: a IA prepara, a contadora clica.
7. Abra o pacote com `python3 scripts/pacote_entrega.py novo` e termine com
   `python3 scripts/pacote_entrega.py validar <pasta do pacote>`. Nunca declare
   estado melhor que o permitido (PRONTO, COM RESSALVA ou BLOQUEADO).

## Antes de começar

1. Rode no computador da contadora, onde o certificado está. Nunca em navegador
   na nuvem.
2. Confirme que ela já entrou no portal na aba aberta (gov.br, certificado ou
   CNPJ e senha). Nunca peça, leia, digite ou guarde senha, token ou certificado.
3. Descubra o portal pela ficha do cliente e abra só a receita dele:
   - Emissor Nacional (ME/EPP): [portais/emissor-nacional.md](portais/emissor-nacional.md) (POP FIS-63)
   - MEI: [portais/emissor-nacional-mei.md](portais/emissor-nacional-mei.md) (POP FIS-59)
   - Curitiba, notas antigas: [portais/curitiba-iss-emissao.md](portais/curitiba-iss-emissao.md) (POP FIS-61)
   - São José dos Pinhais, notas antigas: [portais/sjp-iss-emissao.md](portais/sjp-iss-emissao.md) (POP FIS-62)
   - NFA-e na Receita Estadual do PR: [portais/receita-pr-nfa-e.md](portais/receita-pr-nfa-e.md) (POP FIS-60)
   - XML: [portais/bling-xml.md](portais/bling-xml.md) (FIS-58), [portais/curitiba-iss-xml.md](portais/curitiba-iss-xml.md) (FIS-56),
     [portais/sjp-iss-xml.md](portais/sjp-iss-xml.md) (FIS-57)
4. Captcha, dois fatores, login, certificado, erro de validação, aviso do
   portal ou tela diferente da receita: pare e chame a contadora. Não contorne.

## Fluxo: emitir (POP FIS-63)

1. **Montar o lote.** Grave o pedido do mês (modelo FIS-55, planilha ou
   e-mail) em `pedido.json` e rode
   `python3 scripts/montar_lote.py montar --ficha ficha-cliente.json --pedido pedido.json --historico <lote do mês anterior> --anexo-viii <CSV do Anexo VIII da base> --saida lote.json`.
   Ficha: [references/ficha-do-cliente.md](references/ficha-do-cliente.md).
   Linha com dado faltando fica `fora`, com o motivo.
2. **Conferir.** O script compara com o mês anterior do mesmo cliente: valor
   fora do padrão, tomador novo, retenção que mudou, local da prestação fora da
   sede (possível ISS retido no município do serviço), alíquota de outra
   competência, NBS fora do Anexo VIII. Cada um vira `pergunta`. A resposta da
   contadora entra no pedido e o lote é montado de novo; retenção de ISS só
   fecha com a decisão escrita (`retencoes.iss`).
3. **Gate humano.** Mostre a tabela das linhas `pronta` e peça um "ok, pode
   emitir" explícito (do lote ou nota a nota). Registre exatamente o que ela
   aprovou:
   `montar_lote.py aprovar --lote lote.json --ids N1,N3 --por "<nome>" --texto "<o que ela escreveu>"`.
   Sem esse ok, nada é emitido.
4. **Emitir nota a nota** seguindo o quadro de
   `montar_lote.py roteiro --lote lote.json --saida roteiro.md`. Antes do botão
   final, leia o resumo na tela, grave em `tela.json` e rode
   `montar_lote.py conferir-tela --lote lote.json --id N1 --tela tela.json`.
   DIVERGE: não clique em Emitir, registre a nota como `parada` com o campo,
   chame a contadora e siga para a próxima.
5. **Evidência.** Baixe XML e DANFS-e de cada nota para o pacote do POP
   (`Clientes/<cliente>/<AAAA-MM>/<CÓDIGO>/notas/`, ver Contrato de entrega).
   Registre com `montar_lote.py registrar --lote lote.json --id N1 --situacao emitida --xml <arquivo>`
   (número e chave saem do XML) e confira tudo com
   `python3 scripts/ler_nfse_nacional.py conferir --xml <pasta> --lote lote.json --saida conferencia-xml.json`.
   DIVERGE depois de emitida: chame a contadora (cancelar ou substituir é
   decisão dela).
6. **Relatório.** `montar_lote.py relatorio`: "N emitidas, M paradas
   (motivo)", e a mensagem pronta para o cliente, sem enviar.

**Modo manual de reserva:** se o navegador não estiver disponível ou a
contadora preferir, entregue o `roteiro.md` e ela emite sozinha; a IA registra
e confere o XML do mesmo jeito.

## Fluxo: cancelar ou substituir

Uma nota por vez, com aprovação explícita para cada uma (`aprovar` recusa
junto com outra). Pelo POP, cancelamento é dentro do mês; fora da competência
da emissão, avise que a apuração do mês anterior precisa ser revista.

## Fluxo: baixar XML do mês

Só leitura. Por cliente e competência, baixe todos os XML, leia com
`ler_nfse_nacional.py ler <pasta>`, confira a contagem contra a listagem do
portal e contra o que o cliente informou, e registre divergência. NF-e e NFC-e
do emissor do cliente: `ler_nfe.py conferir`. Portal municipal antigo (leiaute
sem fonte na base): `inventario_xml.py`, que só conta e guarda o sha256.

## Nunca

- Emitir sem o ok do lote, nem "corrigir" dado da nota por conta própria.
- Automatizar procuração ou autorização de acesso no e-CAC (IN RFB 2.320/2026, art. 13).
- Escolher código de serviço, NBS, alíquota ou retenção.
- Usar cliente real em teste. Testes só com a empresa fictícia de
  [evaluations/casos-teste.md](evaluations/casos-teste.md).

Ao abrir `pops/<CÓDIGO>.md`, abra também `references/aulas/<CÓDIGO>.md` se
existir (índice em `references/aulas/INDEX.md`). É o que as aulas ensinam e
ainda não está no POP: use como sugestão e diga à contadora que ainda não foi
validado pela Day.
