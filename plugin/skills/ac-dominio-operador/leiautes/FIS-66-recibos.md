---
arquivo:
  formato: txt_delimitado
  separador: "|"
  extensao: txt
  encoding: latin-1
importacao:
  menu: "Movimentos > Serviços > Novo (tela); importação por arquivo sem leiaute na base"
---

# Leiaute: nota de serviço com a soma dos recibos (POP FIS-66)

LACUNA DE FONTE OFICIAL: o leiaute "Domínio Sistemas com Separador"
(`contabil:ctb-020`, solução 672) foi visto só pelos registros de lançamento
contábil; os campos do registro de nota de serviço não foram lidos. O gerador
recusa este arquivo, e a contadora lança na tela **Movimentos > Serviços >
Novo** com o quadro que `scripts/recibos_dominio.py` da ac-fiscal monta.

| Ordem | Campo | Tipo | Tamanho | Obrigatório | Formato | De onde vem |
|---|---|---|---|---|---|---|
| 1 | Emissão (último dia do mês) | data | 10 | sim | dd/mm/aaaa | script |
| 2 | Valor Serviços (soma dos recibos) | valor | 15,2 | sim | virgula | script |
| 3 | Acumulador | numero | 6 | sim | | contadora |
| 4 | Espécie | texto | 10 | sim | | script |
| 5 | Cliente | texto | 40 | sim | | script |
