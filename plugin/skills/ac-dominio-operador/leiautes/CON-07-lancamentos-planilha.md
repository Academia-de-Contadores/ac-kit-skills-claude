---
arquivo:
  formato: csv
  separador: ";"
  extensao: csv
  encoding: windows-1252
  quebra_linha: crlf
  cabecalho: sim
importacao:
  menu: "Contabilidade: Utilitários > Importação > Importador > Importar, tipo de arquivo TXT, conjunto Lançamentos Contábeis (Partida Simples/Múltiplas) (3.1) na variante Excel; antes, o conjunto de dados instalado uma vez em Utilitários > Importação > Importador > Conjunto de dados"
---

# Leiaute CON-07 · Baixas e honorários pela planilha de importação (solução 4707)

Para os lançamentos de honorários do CON-07 (valor a pagar no último dia do
mês e pagamento), feitos no POP em Movimentos > Consulta e Lançamentos. As
baixas dos impostos e da folha **não** entram por aqui: são feitas nas telas
de pagamento da Escrita Fiscal e da Folha, que geram os lançamentos pela
integração; lançar a baixa também pela planilha duplicaria o lançamento. A IA
entrega para elas o quadro das baixas (imposto, competência, valor pago e
data). É o mesmo leiaute do CON-08. Fonte: solução 4707
da Central de Soluções do Domínio, importar lançamentos contábeis de planilha
Excel (`contabil:ctb-022`, ficha própria na base; texto da Central só por
link, licença proprietária). Elementos mínimos de cada lançamento: data, conta
devedora, conta credora, histórico e valor (ITG 2000 (R1), item 6,
`contabil:ctb-006`).

## Como o arquivo chega ao Domínio

1. `skills/ac-contabil/scripts/montar_lancamentos.py montar` confere os
   lançamentos contra o plano de contas do cliente e grava os dados com os
   nomes de campo abaixo.
2. `scripts/gerar_importacao.py gerar --leiaute leiautes/CON-07-lancamentos-planilha.md`
   valida campo a campo e grava o CSV e o relatório com hash.
3. A contadora abre o CSV no Excel, cola as colunas na planilha modelo da
   solução 4707, na mesma ordem, e salva como "CSV (separado por vírgulas)",
   como manda a solução. Esse é o arquivo que o importador lê.
4. No importador, ela confere as abas "Registros a serem gravados" e "Críticas
   de estruturas" e só grava com o ok dela. Depois, Movimentos > Lançamentos.
5. `gerar_importacao.py conferir` compara a quantidade e o total do campo
   Valor com o que o Domínio mostrou.

A solução 4707 não informa codificação, tamanho de coluna nem separador
decimal. Por isso o CSV que sai daqui é arquivo de trabalho para o Excel:
ponto e vírgula, vírgula decimal e windows-1252, o padrão do Excel em
português, e o arquivo que o Domínio lê é o que o Excel grava a partir da
planilha modelo. A linha de títulos gera um aviso inofensivo na aba de
críticas, segundo a solução.

## Campos

| Ordem | Campo | Tipo | Tamanho | Obrigatório | Formato | De onde vem |
|---|---|---|---|---|---|---|
| 1 | Data | data | 10 | sim | dd/mm/aaaa | script (montar_lancamentos.py: último dia do mês no valor a pagar, data do comprovante no pagamento) |
| 2 | Cód. Conta Débito | numero | | sim | | script (código reduzido do plano do cliente) |
| 3 | Cód. Conta Crédito | numero | | sim | | script (código reduzido do plano do cliente) |
| 4 | Valor | valor | | sim | virgula | script (honorário do cliente ou valor pago do comprovante, com juros se houver) |
| 5 | Cód. Histórico | numero | | não | | entrada.histórico padrão do Domínio, se houver |
| 6 | Complemento Histórico | texto | | não | | script (histórico em texto; 5 ou 6 precisa vir) |
| 7 | Inicia Lote | numero | 1 | não | | script (1 na primeira linha de cada lote) |
| 8 | Código Matriz/Filial | numero | | não | | cliente.filial, se houver |
| 9 | Centro de Custo Débito | numero | | não | | entrada.centro de custo, se o cliente usa |
| 10 | Centro de Custo Crédito | numero | | não | | entrada.centro de custo, se o cliente usa |

Use o código reduzido da conta (ex.: `5`), não a classificação
(`1.1.1.01.001`). Cada linha é uma partida simples, com uma conta a débito e
uma a crédito, como na tabela de honorários do POP (a pagar: 361 a débito e
510 a crédito; pagamento: 510 a débito e 5 a crédito, nos códigos do exemplo). Os campos 5 e 6 são alternativos: o
`montar_lancamentos.py` recusa a linha sem nenhum dos dois.
