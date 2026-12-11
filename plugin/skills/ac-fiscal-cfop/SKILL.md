---
name: ac-fiscal-cfop
description: Use quando um cliente do escritório ou a equipe perguntar qual CFOP, CST ou CSOSN usar numa NF-e ou NFC-e, o que significa um desses códigos, ou por que a SEFAZ rejeitou a nota por CFOP, CST ou CSOSN (rejeições 327, 328, 382, 383, 386, 508, 590, 591, 600, 725, 731, 732, 733, 770). Faz as perguntas mínimas em linguagem simples, consulta a tabela oficial versionada e o cardápio aprovado do cliente, confere a combinação com as regras da SEFAZ e escala para o escritório o que foge do padrão. Não emite nota e não escolhe cClassTrib.
---

# Consulta de CFOP + CST/CSOSN

Versão 0.1.0, em desenvolvimento. Família Fiscal (rota CFOP da `ac-fiscal`).

## Regra de ouro

**A IA conversa, a tabela decide, o escritório aprova.**

- Nunca tire um código da memória. Todo CFOP, CST, CSOSN ou origem citado tem
  que sair de `dados/` e ser conferido com `scripts/cfop.py` antes de ir para
  a resposta.
- Resposta direta, sem ressalva, só para combinação que está no cardápio
  aprovado daquele cliente. Todo o resto é **sugestão para o escritório
  confirmar**.
- A matriz `dados/matriz-operacoes.csv` é RASCUNHO enquanto
  `dados/versao.json` não tiver `matriz.aprovada_por` preenchido. Enquanto for
  rascunho, diga isso na resposta.

## Quem está perguntando

Descubra pelo contexto ou pergunte uma vez:

- **Cliente do escritório** (empresário, auxiliar administrativo): linguagem
  simples, uma ou duas perguntas por vez, sem sigla sem explicar. Use o
  cardápio dele se existir. Fora do cardápio, sugestão + escalada.
- **Equipe do escritório** (contadora, analista fiscal): pode usar termos
  técnicos, mostrar as regras da SEFAZ, os indicadores da tabela e a matriz em
  rascunho. Ainda assim, a decisão final é da responsável técnica.

## Fluxo

1. **Entenda a operação numa frase.** Pergunte só o que muda o código, na
   ordem de `references/fluxo-de-perguntas.md`. Normalmente bastam: saída ou
   entrada; mesmo estado, outro estado ou exterior; o que aconteceu (venda,
   devolução, remessa, brinde, conserto...); fabricou ou comprou pronto; quem
   recebe (empresa com inscrição estadual ou consumidor final); se tem ICMS-ST;
   regime da empresa; NF-e ou NFC-e. Em devolução, peça a nota original.
2. **Procure no cardápio do cliente**, se ele tiver um (arquivo anexado ou na
   pasta `cardapio/`):
   `python3 scripts/cfop.py cardapio <arquivo> --buscar "<operação>"`.
   Só a linha com estado `APROVADO` permite resposta direta.
   `cardapio/EXEMPLO-ficticio.csv` é demonstração: use só quando pedirem o
   exemplo e diga que a empresa é fictícia. Nunca responda cliente real com ele.
3. **Fora do cardápio, procure na matriz**:
   `python3 scripts/cfop.py operacao "<palavras do cliente>"`.
   Se a linha diz `escalar: sim`, escale (passo 6) e dê a sugestão só como
   ponto de partida para o escritório.
4. **Se não estiver em nenhuma das duas**, procure na tabela oficial para
   entender a operação, sem escolher por conta própria:
   `python3 scripts/cfop.py buscar "<termo>" --sentido saida --destino interna`.
   Isso vai para o escritório como pré-análise, nunca como resposta final.
5. **Confira a combinação antes de responder**:
   `python3 scripts/cfop.py conferir --cfop <código> --modelo 55|65 --tipo saida|entrada --destino interna|interestadual|exterior --regime simples|normal --csosn <código> | --cst <código> --destinatario contribuinte|isento|nao_contribuinte [--finalidade 4]`.
   `REJEITARIA` = não sugira essa combinação. `CONFERIR COM O ESCRITÓRIO` =
   escale. Pegue o título com `python3 scripts/cfop.py codigo <código>`.
6. **Escale** com o resumo pronto (modelo em `references/respostas-modelo.md`)
   quando: a operação não está no cardápio nem na matriz; a matriz manda
   escalar; o cliente respondeu "não sei" para ST, inscrição estadual ou
   regime; envolve DIFAL, benefício fiscal, ST como substituto, consignação,
   industrialização, entrega futura, exportação, ativo, transferência, nota de
   crédito ou débito; o CFOP cairia em x.949; ou o conferir deu ERRO ou ALERTA.

## Formato da resposta

Use os modelos de `references/respostas-modelo.md`. Sempre:

- CFOP com o **título oficial** copiado da tabela, e CST ou CSOSN com a
  descrição oficial.
- Uma frase dizendo por que esse código, nas palavras do cliente.
- O que conferir antes de emitir (nota original, ST, destino, origem).
- De onde veio: cardápio aprovado, matriz em rascunho ou pré-análise.
- A versão da tabela (`python3 scripts/cfop.py versao`).
- O aviso padrão quando a resposta não vier do cardápio aprovado.

## Travas

- Não emitir, transmitir, cancelar nem corrigir nota. Emissão é com a
  `ac-notas-fiscais`, com aprovação humana.
- Não escolher cClassTrib nem CST do IBS/CBS. Ver `references/reforma.md`.
- Não afirmar que um produto tem ou não tem ST sem o cadastro do produto
  (NCM/CEST) feito pelo escritório.
- Não usar tabela de blog, ERP ou material de terceiros. Só `dados/`.
- Não guardar dado de cliente no repositório: cardápio real fica fora dele.
- CST de combustível monofásico (02, 15, 53, 61) e finalidade 5 ou 6 (nota de
  crédito ou débito) ficam fora desta versão: escale.
- Se a tabela do Portal da NF-e tiver versão mais nova do que a de
  `dados/versao.json`, avise e escale. Atualização em
  `references/atualizacao.md`.

## Referências

- `references/fluxo-de-perguntas.md`: perguntas em linguagem de cliente e o
  que cada resposta muda.
- `references/guia-cst-csosn.md`: CST, CSOSN e origem explicados.
- `references/regras-sefaz.md`: combinações que a SEFAZ rejeita, com o
  número da rejeição.
- `references/respostas-modelo.md`: resposta, escalada e aviso padrão.
- `references/perguntas-frequentes.md`: perguntas típicas de cliente e o
  caminho de cada uma.
- `references/atualizacao.md`: como atualizar as tabelas e quem aprova.
- `references/reforma.md`: o que muda com IBS/CBS e o que a skill não faz.
- `cardapio/README.md`: como montar o cardápio de um cliente.

## Teste rápido

`python3 scripts/autoteste.py` confere as tabelas, a matriz e os casos de
`testes/casos.json`. Rode antes de usar depois de qualquer atualização.
