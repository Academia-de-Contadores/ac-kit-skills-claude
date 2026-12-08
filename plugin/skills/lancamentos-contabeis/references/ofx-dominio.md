# OFX para o Domínio

## Escopo

O Domínio Contábil importa extratos OFX em `Utilitários > Importação > Extrato Bancário`. A conta contábil do banco e o período são informados na tela de importação.

Fonte oficial: https://suporte.dominioatendimento.com/central/faces/solucao.html?codigo=238

Segundo a documentação, o Domínio usa `MEMO` para identificar o histórico e, quando essa tag não existe, usa `NAME`.

## Perfil gerado

O gerador produz OFX 1.02 SGML com:

- `BANKID`, `BRANCHID`, `ACCTID`, `ACCTTYPE`;
- `CURDEF=BRL`;
- `DTSTART` e `DTEND`;
- `STMTTRN` por movimento;
- `TRNTYPE`, `DTPOSTED`, `TRNAMT`, `FITID`, `NAME`, `MEMO`;
- `LEDGERBAL`, `BALAMT` e `DTASOF`.

`FITID` é SHA-256 truncado de banco, agência, conta, data, valor, descrição e documento. Movimentos idênticos geram o mesmo FITID e são bloqueados como duplicidade.

## Validação

Validar:

- cabeçalho e tags obrigatórias;
- datas dentro do período;
- entradas positivas e saídas negativas;
- FITIDs presentes e únicos;
- contagem e totais;
- correspondência integral JSON↔OFX;
- saldo final;
- parser estrutural;
- importação real no Domínio.

Parser estrutural não equivale a teste operacional. Sem teste real, usar:

`ESTRUTURALMENTE VALIDO - IMPORTACAO NO DOMINIO NAO VALIDADA`

## Duplicidade operacional

Antes de importar, verificar se o mesmo período já existe no Domínio. Não repetir a importação para “testar novamente” sem conferir os lançamentos existentes.
