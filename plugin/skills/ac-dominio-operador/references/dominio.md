# Como o Domínio recebe dados por arquivo (resumo para a executora)

Resumo próprio, com o id da base `ac-base-conhecimento` em cada afirmação.
Conteúdo da Central de Soluções da Domínio entra só por id e link. O que a base
não documenta fica como `LACUNA DE FONTE OFICIAL`. Conferido contra a base em
30/11/2026; o Domínio muda todo mês, então reconfira a versão antes de afirmar
um caminho de menu (`softwares:DOM-14`, `softwares:DOM-19`).

## 1. Por que arquivo e não tela ou API

| Afirmação | Fonte |
|---|---|
| Não existe API aberta do Domínio. A API é só para integrações homologadas (ERPs, buscadores de notas, sistemas de ponto) e não deve ser apresentada como acesso a todas as rotinas, inclusive para IA. | `softwares:ONV-12` |
| A chave da API é exclusiva do ERP parceiro e por CNPJ do cliente; não se compartilha. | `softwares:ONV-11` |
| Posição oficial sobre robô ou RPA na tela do Domínio ou do Onvio: LACUNA DE FONTE OFICIAL. Tratar como não autorizado até haver confirmação por escrito. | LACUNA DE FONTE OFICIAL (lacuna registrada em guia dominio.md da base, seção 7) |
| Por isso a IA gera e confere o arquivo; a contadora, com o Domínio aberto e logada, faz a importação. | decisão desta skill, apoiada em `softwares:ONV-12` |

## 2. Domínio Local e Domínio Web

| Afirmação | Fonte |
|---|---|
| O Domínio Local é o instalado; o Domínio Web é a versão em nuvem, acessada por plugin e pelo mesmo login do Onvio. O plugin só funciona em Windows e Mac. | `softwares:DOM-17` |
| O Domínio Web atualiza sozinho; o Local atualiza à mão. Há uma versão completa por mês e arquivos de atualização no meio do mês. A última vista foi a 10.6A-11 (novembro de 2026). | `softwares:DOM-14`, `softwares:DOM-19` |
| Faça backup antes de atualizar o Domínio Local. | `softwares:DOM-14`, `softwares:DOM-60` |
| No Domínio Web, a pasta que o importador enxerga é o disco do computador mapeado. | `softwares:ONV-10` |

## 3. Onde fica o importador

| Tarefa | Onde, segundo a base | Fonte |
|---|---|---|
| Importar notas (NF-e, NFC-e, NFS-e, CT-e, SPED, Excel) na Escrita | Escrita Fiscal > Utilitários > Importação > Importação Padrão; a solução 2095 lista cada forma de importação e a página de configuração de cada uma | `softwares:DOM-15` |
| NF-e por arquivo XML | Importação Padrão, opção NF-e Arquivo XML; os acumuladores se configuram por guia | `softwares:DOM-34`, `softwares:DOM-31` |
| NF-e pelo portal (chave de acesso) | Importação Padrão; configuração própria | `softwares:DOM-21` |
| NFS-e (ABRASF, Padrão Nacional, municipal) | Importação Padrão; escolher o leiaute do município; erro comum é faltar a relação de acumulador | `softwares:DOM-130`, `softwares:DOM-101`, `softwares:DOM-15` |
| Arquivo TXT no Leiaute Domínio Sistemas com Separador (pipe) | Importação Padrão > Leiaute Domínio Sistemas com Separador; a solução 672 lista os registros (154 vistos em 30/11/2026, de 0000 a 8092) | `contabil:ctb-020`, `softwares:DOM-142` |
| Lançamentos contábeis em TXT ou planilha | Contabilidade (menu não verificado); leiaute 672, importador 7584, planilha 4707 | `contabil:ctb-020`, `contabil:ctb-021`, `contabil:ctb-022` |
| Plano de contas por planilha | Contabilidade (menu não verificado); planilha 4705 | `contabil:ctb-023` |
| Rubricas da folha vindas de sistema de ponto | Folha > Utilitários > Importação; exige chave de API com a funcionalidade de rubricas e parâmetro ativado | `softwares:DOM-18` |
| Parâmetros da folha | Folha: Controle > Parâmetros (menu visto na solução 11900) | `dp:dp-064`, `dp:dp-132` |
| Cadastro de empregado (S-2200) e de contribuinte (S-2300) | Folha (menu não verificado); passo a passo nas soluções 5 e 4 | `dp:dp-065`, `dp:dp-066` |
| Cálculo de férias | Folha (menu não verificado); solução 96 | `dp:dp-062` |
| GFIP | Solução da Central; arquivo gerado pelo próprio Domínio | `dp:dp-063` |
| SPED ECD (gerar, conferir, importar lançamentos) | Contabilidade (menu não verificado); gerar 357, checklist 6973, importar da ECD 1065 | `contabil:ctb-028`, `contabil:ctb-029`, `contabil:ctb-090` |
| Integração contábil da folha | Folha para Contabilidade (menu não verificado) | `contabil:ctb-027` |

Todo "menu não verificado" é a palavra da base: a executora não completa o
caminho de memória. Abra a solução da Central pelo código, confira a versão e
só então oriente a contadora.

## 4. Leiaute de importação

| Afirmação | Fonte |
|---|---|
| O leiaute com separador usa TXT com pipe; os tipos são caractere, numérico (sem vírgula) e data dd/mm/aaaa. Cadastros, notas de entrada, saídas, serviços, lançamentos em lote e outros ficam em registros numerados. Há modelos baixáveis na página. | `contabil:ctb-020` |
| Os campos registro a registro dos leiautes 672, 7584, 4707 e 4705 estão fichados na base (`contabil/fichamentos/`). Abra a ficha antes de montar o arquivo. | `contabil:ctb-020` a `contabil:ctb-023` |
| Leiaute de importação de cadastro de empregado e de eventos variáveis da folha: não achei público. Só existe o lançamento de rubricas por API. | LACUNA DE FONTE OFICIAL (guia dominio.md da base, seção 8) |
| Leiaute da NFS-e e das Baixas v1.00 da API: PDFs anexos no Developer Portal, não abertos pela base. | `softwares:ONV-04` (parcial) |

Consequência: leiaute em `leiautes/` marcado `LACUNA DE FONTE` é recusado por
`scripts/leiaute.py` e `scripts/gerar_importacao.py`. Não complete campo de
cabeça.

Convenções do gerador (não vêm do Domínio, são da skill; o leiaute manda quando
disser outra coisa): valor em posicional sem Formato vai em centavos; texto à
esquerda com espaços; numero e valor à direita com zeros; data na máscara do
Formato. Encoding e quebra de linha vêm do leiaute; se ele não disser, o
relatório avisa e a contadora confirma antes de importar.

## 5. NF-e e NFS-e em XML

| Afirmação | Fonte |
|---|---|
| Importação em lote de XML de NF-e, NFC-e, CT-e e NFS-e (ABRASF, Padrão Nacional e outros). Para NF-e e CT-e há também importação por chave no portal. | `softwares:DOM-15` |
| O Busca NF-e traz automaticamente as notas emitidas contra o CNPJ. | `softwares:DOM-15` |
| Estrutura pública do XML da NF-e 4.00 (esquemas e manuais). | `fiscal:FIS-KB-057`, `fiscal:FIS-KB-058` |
| Estrutura do XML da NFS-e nacional (leiaute 1.01, namespace do SPED). | `fiscal:FIS-KB-007` |
| Opções do quadro Importar da NF-e (entradas, saídas, canceladas, inutilizadas, somente cadastros, todos) e o caminho até o importador: texto do POP FIS-64 da Day, não é documento da base. | POP FIS-64 |
| Se o importador aceita o zip direto: LACUNA DE FONTE OFICIAL. Descompacte e aponte a pasta, como o POP FIS-64 faz. | LACUNA DE FONTE OFICIAL |
| Evento de cancelamento da NFS-e nacional em XML próprio: a base não detalha; `organizar_xml.py` não o trata. | LACUNA DE FONTE OFICIAL |

## 6. O que conferir depois de importar

Nada disso a IA lê do Domínio. A contadora olha o relatório da importação e
digita (ou exporta) os totais; a IA compara com o relatório de geração.

1. Quantidade importada igual à do relatório (`conferir` compara a quantidade).
2. Total de cada campo de valor igual ao do relatório (`conferir`).
3. Empresa selecionada no Domínio é a do cliente (CNPJ na janela de empresa,
   como no POP FIS-64).
4. Erros de cadastro (produto, participante, acumulador) listados pelo Domínio:
   a classificação fiscal (CFOP, NCM, CST) fica com a contadora
   (`softwares:DOM-130` trata a relação de acumulador da NFS-e).
5. Guarde o relatório de importação do Domínio no pacote de entrega.

## 7. Onvio

| Afirmação | Fonte |
|---|---|
| Onvio liga o escritório aos clientes e ao Domínio: Onvio Gestão (usuários, empresas e chaves de API), Portal do Cliente, Messenger, Processos. O login do Onvio é o mesmo do Domínio Web. | `softwares:ONV-01`, `softwares:DOM-17` |
| Habilitar a empresa no Portal do Cliente é pré-requisito para API e Messenger. | `softwares:ONV-17` |
| Cadastrar usuário de funcionário e de cliente e vincular o usuário do Domínio ao Onvio: soluções 6009, 6602 e 6111. | `softwares:ONV-14`, `softwares:ONV-16`, `softwares:ONV-20` |
| Notas enviadas por API ficam disponíveis para importação por até 60 dias. Chave: Onvio Gestão > API > Chave > Nova Habilitação. | `softwares:ONV-10` |
| Passo a passo do Portal do Cliente (ebooks 6438 e 10208). | `softwares:ONV-19`, `softwares:ONV-34` |
| Gerar chave exige perfil adequado no Onvio Gestão: a IA orienta, a contadora executa. Autenticação em dois fatores (MFA) é da contadora. | `softwares:ONV-10`, `softwares:ONV-35` |
| Tela do Onvio: não automatizar (sem API aberta; termos de uso não lidos). | `softwares:ONV-12`; termos de uso do Onvio: LACUNA DE FONTE OFICIAL |
