# Reforma tributária (IBS/CBS) e esta skill

## O que a skill faz

- Mostra a coluna `indExcIBSCBS` da tabela oficial de CFOP (IT 2023.002
  v2.10): 1 quer dizer que o CFOP é permitido na NF-e modelo 55 emitida por
  contribuinte exclusivo do IBS/CBS. Na versão capturada em 30/11/2026, 72
  códigos têm indExcIBSCBS=1.
- `scripts/cfop.py conferir --exclusivo-ibscbs` acusa erro quando o CFOP não
  é permitido para esse tipo de emitente.

## O que a skill não faz

- Não escolhe cClassTrib nem CST do IBS/CBS. Isso depende do cadastro do
  produto ou serviço feito pelo escritório. Para explicar a reforma, use a
  skill `ac-reforma-tributaria-rag`.
- Não confere nota de crédito nem de débito (finalidades 5 e 6) nem as regras
  de Notas Técnicas da reforma que não estão no MOC 7.03. Escale.

## Datas em aberto

Datas de obrigatoriedade de grupos IBS/CBS na NF-e de empresas do Simples
Nacional e do MEI mudaram mais de uma vez em 2026. Não afirme data: diga que
está a confirmar no Portal da NF-e e escale para o escritório.
