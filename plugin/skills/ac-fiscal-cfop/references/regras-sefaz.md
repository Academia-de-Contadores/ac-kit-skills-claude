# Regras da SEFAZ para CFOP, CST e CSOSN

Fonte: MOC 7.0 Anexo I, versão 7.03 (outubro de 2020). A lista completa, com exceções, está em `dados/regras-sefaz.json`; o script `scripts/cfop.py conferir` aplica as regras marcadas abaixo.

"Obrigatória" vale em todas as SEFAZ. "Facultativa" cada UF decide se aplica: o script trata como erro quando a combinação contradiz o próprio CFOP (entrada x saída, Simples x CST) e como alerta quando depende só da UF.

Notas Técnicas publicadas depois de outubro de 2020 podem ter criado ou mudado regras. Se a SEFAZ devolver uma rejeição que não está aqui, escale e anote em `atualizacao.md`.

| Regra | Modelo | Aplicação | Rejeição | O que significa |
|---|---|---|---|---|
| I08-04 | 55/65 | obrigatória | 770 | O CFOP não existe na tabela de apoio do Portal da NF-e ou tem indNFe=0 (não pode ser usado em NF-e/NFC-e). |
| I08-10 | 55 | facultativa (a critério da UF) | 518 | CFOP começando com 1, 2 ou 3 numa nota de saída (tpNF=1). |
| I08-20 | 55 | facultativa (a critério da UF) | 519 | CFOP começando com 5, 6 ou 7 numa nota de entrada (tpNF=0). |
| I08-30 | 55 | obrigatória | 731 | CFOP começando com 3 ou 7 numa nota que não é de operação com o exterior. |
| I08-40 | 55 | obrigatória | 732 | CFOP começando com 2 ou 6 numa nota que não é interestadual. |
| I08-50 | 55 | obrigatória | 733 | CFOP começando com 1 ou 5 numa nota que não é interna. |
| I08-60 | 55 | facultativa (a critério da UF) | 520 | CFOP de exterior com destinatário que não está no exterior. |
| I08-70 | 55 | facultativa (a critério da UF) | 521 | Nota marcada como interna para contribuinte de outro estado. |
| I08-90 | 55 | facultativa (a critério da UF) | 523 | CFOP começando com 2 ou 6 com emitente e destinatário na mesma UF (e CNPJ/CPF diferentes). |
| I08-140 | 55 | obrigatória | 327 | Nota de devolução (finNFe=4) só aceita CFOP de devolução (tabela CFOP, indDevol=1). |
| I08-144 | 55 | obrigatória | 328 | CFOP de devolução (indDevol=1) em nota que não tem finalidade 2 (complementar) nem 4 (devolução). |
| I08-150 | 65 | obrigatória | 725 | NFC-e só aceita os CFOP 5.101, 5.102, 5.103, 5.104, 5.115, 5.405, 5.656, 5.667 e 5.933. |
| I08-160 | 65 | obrigatória | 374 | NFC-e com CFOP 5.933 (serviço) sem o grupo de ISSQN. |
| I08-170 | 65 | obrigatória | 374 | NFC-e com grupo de ISSQN e CFOP diferente de 5.933. |
| N12-10 | 55 | facultativa (a critério da UF) | 527 | CFOP de exportação (começa com 7) com CST diferente de 41 ou CSOSN diferente de 300. |
| N12-20 | 55/65 | facultativa (a critério da UF) | 590 | Empresa do Simples Nacional (CRT=1) informou CST em vez de CSOSN. |
| N12-30 | 65 | obrigatória | 766 | NFC-e só aceita CST 00, 20, 40, 41 e 60. |
| N12-40 | 65 | obrigatória | 382 | NFC-e com CST 00, 20, 40, 41 ou 90 exige CFOP 5.101, 5.102, 5.103, 5.104 ou 5.115. |
| N12-44 | 65 | obrigatória | 382 | NFC-e com CST 60 exige CFOP 5.405, 5.656 ou 5.667. |
| N12-70 | 55 | obrigatória | 508 | Operação com não contribuinte (indIEDest=9) só aceita CST 00, 20, 40, 41 e 60. |
| N12-80 | 55 | obrigatória | 529 | Operação com contribuinte isento de IE (indIEDest=2) não aceita CST 50 nem 51. |
| N12a-10 | 55/65 | facultativa (a critério da UF) | 591 | CSOSN informado por empresa que não é do Simples Nacional (CRT 2 ou 3). |
| N12a-20 | 65 | obrigatória | 383 | NFC-e só aceita CSOSN 102, 103, 300, 400 e 500. |
| N12a-30 | 65 | obrigatória | 384 | NFC-e com CSOSN 103 ou 400 quando a UF não permite (regra opcional da UF). |
| N12a-34 | 65 | obrigatória | 385 | NFC-e com CSOSN 900 trazendo dados de ICMS-ST. |
| N12a-40 | 65 | obrigatória | 386 | NFC-e com CSOSN 102, 103, 300, 400 ou 900 exige CFOP 5.101, 5.102, 5.103, 5.104 ou 5.115. |
| N12a-44 | 65 | obrigatória | 386 | NFC-e com CSOSN 500 exige CFOP 5.405, 5.656 ou 5.667. |
| N12a-70 | 55 | obrigatória | 600 | Operação com não contribuinte (indIEDest=9) só aceita CSOSN 102, 103, 300, 400 e 500. |

## Conferências próprias da skill

Não são rejeições da SEFAZ. Servem para escalar ou travar.

| Código | O que significa |
|---|---|
| IT2023002-VIGENCIA | A data de emissão está fora do início/fim de vigência do CFOP na tabela oficial. |
| IT2023002-IBSCBS | Emitente contribuinte exclusivo do IBS/CBS usando CFOP com indExcIBSCBS=0 (não permitido na NF-e desse emitente). |
| AC-DADOS | Dado de entrada incompleto, contraditório ou código inexistente nas tabelas da skill. |
| AC-FORA-DO-MOC | Situação criada por Nota Técnica posterior ao MOC 7.03 (finalidade 5 ou 6, CST 02, 15, 53, 61): a skill não confere, o escritório confirma. |
| AC-949 | CFOP x.949 (outra operação não especificada) só depois de descartar um CFOP específico. |
| AC-ST | Operação com substituição tributária depende do cadastro do produto (NCM/CEST) e da lei do estado. |

## Como ler o resultado do conferir

- `REJEITARIA`: pelo menos um ERRO. Não sugira a combinação.
- `CONFERIR COM O ESCRITÓRIO`: há ALERTA (depende da UF ou de exceção) ou ESCALAR.
- `SEM IMPEDIMENTO NAS REGRAS CONFERIDAS`: passou nas regras acima. Não quer dizer que o código está certo para a operação: isso depende dos fatos, e quem aprova é o escritório.
