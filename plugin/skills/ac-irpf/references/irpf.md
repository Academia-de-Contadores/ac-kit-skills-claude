# IRPF 2026 (ano-calendário 2025): o processo blindado em passos curtos

Serve ao POP FIS-20 e aos POPs que o alimentam (FIS-51, FIS-52, COM-31). Cada
passo diz o que a IA faz e o que a contadora faz. Toda regra leva o id da
fonte na base. Sem fonte na base: `LACUNA DE FONTE OFICIAL`, e a IA não conclui.

## Fontes

| Id | O que sustenta |
|---|---|
| `fiscal:FIS-KB-022` | Lei 9.250/1995 (IRPF), texto compilado, já com a Lei 15.270 |
| `fiscal:FIS-KB-014` | Lei 15.270/2025 (redução do IR, tributação mínima, dividendos) |
| `fiscal:FIS-KB-036` | Perguntas e respostas da Receita sobre a DIRPF (fonte a abrir para limites e prazos) |
| `comum:dp-013` | Texto da Lei 15.270 já convertido na base (mesmo ato da FIS-KB-014) |
| `dp:dp-034` | Tabelas de 2026 da Receita: valem para o exercício 2027, não para esta declaração |
| `softwares:ECAC-04` | Serviços do e-CAC (cópia de declaração entregue) |
| `comum:RFB-28` | IN RFB 2.320/2026, art. 13: autorização de acesso nunca é automatizada |
| `softwares:ECAC-06` | Termo de uso da Receita: sem robô nem contornar acesso |

## O que a base confirma e o que ela não tem

Confirmado (dados/irpf-2026.json, com fonte):
- A redução anual do art. 11-A, a tributação mínima do art. 16-A e a retenção
  de 10% sobre dividendos acima do limite mensal (art. 6-A) valem a partir de
  2026 e do exercício 2027. NÃO se aplicam à declaração 2026 (`fiscal:FIS-KB-014`).
  Por isso a IA nunca aplica redutor da Lei 15.270 nesta declaração.
- Teto do desconto simplificado até o ano-calendário 2025 (Lei 9.250, art. 10,
  IX, redação da Lei 15.270): valor no JSON de dados (`fiscal:FIS-KB-014`).

LACUNA DE FONTE OFICIAL (a base não traz o texto; a contadora confere em
`fiscal:FIS-KB-036` e `fiscal:FIS-KB-022` no site da Receita):
- limites de obrigatoriedade de declarar (rendimentos tributáveis, isentos,
  bens, receita rural) e os fatos que obrigam (ganho de capital, bolsa,
  exterior, mudança de residência, venda de imóvel com reinvestimento);
- dedução por dependente, limite de instrução e tabela progressiva anual do
  ano-calendário 2025 (a base só tem as do exercício 2027, `dp:dp-034`);
- prazo de entrega do exercício 2026 (as datas do POP FIS-51 vêm do kit da AC).

Os valores que o POP FIS-51 traz no slide "Quem precisa declarar" são do
material do kit e não estão em fonte da base: use só depois que a contadora
confirmar e preencher o arquivo de limites com fonte e data.

## Passos

| # | Passo | A IA faz | A contadora faz |
|---|---|---|---|
| 1 | Preparar a temporada | Confere a Preparação guiada do SKILL.md e pede o que faltar | Abre a pasta do escritório, confere limites e prazo no site da Receita (`fiscal:FIS-KB-036`) |
| 2 | Política e LGPD | Lembra que o cliente precisa aceitar a política e autorizar o uso de IA (campo `autorizou_uso_de_ia`) | Valida o texto da política com advogado e envia ao cliente |
| 3 | Triagem | `triagem_irpf.py triar`: perfil, obrigatoriedade com regra e fonte, classe de complexidade | Lê as lacunas, preenche o arquivo de limites com a fonte, decide o pacote e o preço (COM-31, FIN-03) |
| 4 | Lista de documentos | A mesma triagem traz a lista por perfil, sem item repetido (FIS-52) | Aprova e envia a lista ao cliente. Nunca pedir senha do gov.br |
| 5 | Receber e conferir | Registra cada arquivo no pacote; marca o que veio, o que falta e o que diverge | Cobra o cliente; prazo só conta com a documentação completa (FIS-20) |
| 6 | Pré-preenchida e ano anterior | Lê a cópia da declaração anterior e a pré-preenchida quando a contadora entrega o arquivo | Baixa a pré-preenchida logada no e-CAC ou no Meu Imposto de Renda (`softwares:ECAC-04`); procuração e autorização de acesso são só dela (`comum:RFB-28`) |
| 7 | Preencher | Monta o rascunho dos dados a lançar e as perguntas ao cliente | Preenche no programa da Receita ou no Meu Imposto de Renda; o imposto sai do programa |
| 8 | Anti-malha | `conferir_informes.py conferir`: informes x declaração, achado por achado com gravidade e ação | Resolve cada achado que bloqueia ou registra a decisão; casos complexos ela revisa inteiros |
| 9 | Resumo e ok | `pacote_irpf.py resumo` e `aprovar` (hash da declaração, da conferência e do resumo) | Confere com a declaração aberta e dá o ok escrito |
| 10 | Transmitir | Nada. Espera | Transmite ela mesma, logada, no programa ou no Meu Imposto de Renda |
| 11 | Recibo | `pacote_irpf.py registrar`: confere CPF, ano e resultado com o aprovado e grava o sha256 | Salva o recibo na pasta e atualiza a Planilha de Controle de Entregas |
| 12 | Pós-envio | Lembra de acompanhar a situação da declaração e de pedir indicação (COM-31) | Acompanha a malha no e-CAC, logada; a IA nunca faz isso |

## Anti-malha: o que o script confere

| Tipo | Gravidade | O que fazer |
|---|---|---|
| Fonte pagadora com informe e fora da declaração | bloqueia | Incluir a fonte |
| Rendimento declarado menor que o informe | bloqueia | Corrigir para o informe |
| IR retido ou previdência declarados acima do informe | bloqueia | Corrigir para o informe |
| IR retido ou previdência abaixo do informe | pergunta | Ver se há outro informe |
| Despesa médica sem comprovante | bloqueia | Pedir o recibo ou retirar a despesa |
| Despesa maior que os recibos | bloqueia | Corrigir para o comprovado |
| Prestador sem CPF ou CNPJ | bloqueia | Pedir o recibo completo |
| Prestador com CPF de dígitos errados | pergunta | Conferir no recibo |
| Dependente repetido, sem CPF ou declarado por outra pessoa (quando o cliente informa) | bloqueia | Combinar com o cliente quem fica com ele |
| Saldo do informe sem bem na declaração, ou declarado menor | bloqueia | Lançar ou corrigir o bem |
| Bem que diminuiu sem baixa | pergunta | Houve venda? Pedir documentos |
| Aumento de bens maior que a renda líquida declarada | aviso | Explicar a origem; é checagem de coerência da IA, não regra da Receita |

A conferência guarda o sha256 dos informes e da declaração. Se a declaração
mudar depois, o `aprovar` recusa e é preciso conferir de novo.

## Formatos dos arquivos

- `questionario.json`: `triagem_irpf.py modelo --saida questionario.json` (cliente fictício, CPF inválido de propósito).
- `limites.json`: `triagem_irpf.py modelo --tipo limites --saida limites.json`. Só vale com `fonte` e `verificado_em` escritos.
- `informes.json` e `declaracao.json`: `conferir_informes.py modelo ...`.
- `campos-recibo.json`: `pacote_irpf.py modelo --saida campos-recibo.json` (a IA lê o recibo e preenche).
