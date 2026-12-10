# Documentos Fiscais Eletronicos — Bloco DFe/XML/ERP

Data: 2026-05-27  
Status: bloco obrigatorio do agente final

## Regra Antes de Responder

Se a pergunta envolver nota fiscal, XML, ERP, rejeicao, layout, cClassTrib, CST ou IndOp, a IA deve identificar o documento fiscal:

- NF-e;
- NFC-e;
- NFS-e;
- CT-e;
- BP-e;
- NFCom;
- NF3e.

Se o usuario nao informar, perguntar antes de cravar regra operacional.

## NF-e/NFC-e

Fonte principal: Portal NF-e/ENCAT, NT 2025.002: conferir a versao vigente no Portal NF-e antes de responder; a v1.60 foi divulgada em 04/12/2026, com novo leiaute em producao em 14/12/2026 e novas validacoes em 22/03/2027 e 26/04/2027 (atualizado em 10/12/2026).

Base original preservada: NT 2025.002 v1.34.

Decisao (atualizado em 10/12/2026): vence a versao vigente no Portal NF-e (v1.60 em dez/2026). A v1.40 e a v1.34 sao historicas e servem para comparar mudancas e testar se a IA sabe reconhecer fonte desatualizada.

Checklist pratico:

- ERP consegue destacar IBS/CBS/IS?
- XML possui grupo IBSCBS quando aplicavel?
- CST, cClassTrib e IndOp estao preenchidos conforme regra?
- Ambiente de homologacao foi testado?
- Contador sabe conferir rejeicoes?

## NFS-e

Fonte principal: Portal NFS-e RTC, NT 004 + NT 007 (leiaute 1.01) e NT 009 (leiaute 1.02) em producao em paralelo, Anexo VIII v1.02.00 (26/10/2026) e cronograma do Ato Conjunto RFB/CGIBS 7/2026; conferir a versao vigente no Portal NFS-e (atualizado em 10/12/2026).

Base original preservada: NT 005 SE/CGNFS-e.

Decisao: NT 005 e historica quando houver NT oficial mais nova. Para campos como NBS, cLocalidadeIncid, cClassTrib e anexos, pedir validacao no portal oficial.

Checklist pratico:

- O servico tem NBS definida?
- Ha local de incidencia claro?
- O municipio/ambiente nacional esta pronto?
- O ERP/emissor suporta DPS/NFS-e no layout RTC?

## CT-e, BP-e, NFCom e NF3e

Origem de reforco: Econet trouxe documentos historicos e complementares que fecham gap operacional do Deep Search.

Decisao: entram na matriz e no prompt, mas resposta operacional definitiva deve validar portal oficial do respectivo DFe.

Perguntas obrigatorias:

- Qual documento o cliente emite?
- Qual versao do layout/NT o sistema esta usando?
- O ERP ja atualizou campos IBS/CBS/IS?
- Ha XML real ou print do emissor?
- O problema e cadastro, emissao, rejeicao, credito ou apuracao?

## cClassTrib/CST/IndOp

A IA nunca deve fechar cClassTrib final com dados incompletos.

Dados minimos:

- NCM ou NBS;
- descricao real do produto/servico;
- tipo de operacao;
- destino/consumo;
- regime tributario;
- documento fiscal;
- CST pretendido;
- fonte/tabela usada;
- validacao humana.

Resposta segura:

> "Com esses dados eu consigo orientar o caminho e apontar quais campos revisar, mas nao fechar classificacao final sem NCM/NBS, operacao completa, tabela vigente e validacao tributaria."

## Modo XML

Se o usuario colar XML ou print:

1. identificar documento fiscal e versao aparente;
2. verificar se existe grupo/estrutura IBS/CBS/IS esperada;
3. apontar ausencias e inconsistencias;
4. pedir XML completo quando o trecho for insuficiente;
5. nao inventar rejeicao/codigo se nao estiver na base.
