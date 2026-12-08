# Receita: Emissor Nacional da NFS-e (ME/EPP)

> **Legislação (conferida em 30/11/2026):** desde 01/11/2026 o Simples emite NFS-e só pelo Emissor Nacional (Res. CGSN 191/2026). Os grupos de IBS/CBS entram na NFS-e do Simples em **01/01/2027** (plataformas e subitens 1.03, 1.05, 1.09 e 16.01 em 01/03/2027; Ato Conjunto RFB/CGIBS nº 7, DOU 13/11/2026); até 31/12/2026 a falta do grupo não rejeita a nota. Novo leiaute: NT SE/CGNFS-e 009 v1.01, Releases 1 a 3 em produção em **07/12/2026** e Release 4 em **24/12/2026** (cronograma oficial de 27/11/2026; `fiscal:FIS-KB-007`, `fiscal/tabelas/nfse-xsd/README.md` da base): **refazer o roteiro de telas desta receita antes da primeira emissão depois de 07/12/2026.** Quadro: `skills/ac-fiscal/references/legislacao-vigente.md`.

## Quem opera o emissor (conferido em 30/11/2026)

Depois do ok da contadora, **a IA emite no Emissor Nacional pelo navegador da
contadora** (navegador integrado do app Claude ou Claude in Chrome), no
computador dela e com o login dela. Antes de clicar em **Emitir NFS-e**, a IA
confere o resumo da tela com a linha aprovada (`scripts/montar_lote.py
conferir-tela`). Captcha, login, certificado, erro de validação, aviso do
portal ou divergência: pare e chame a contadora.

- **Termo de Uso da RFB, item 7.2.2** (`softwares:ECAC-06`; aplicação ao Emissor em `fiscal:FIS-KB-150`): a automação pelo navegador no Emissor Nacional é decisão da AC de 30/11/2026, ciente desse item, cuja sanção prevista é o bloqueio do acesso.
- **IN RFB 2.320/2026, art. 13** (`comum:RFB-28`): procurações e autorizações de acesso no e-CAC ficam fora de qualquer automação; quem faz é a contadora. O artigo não alcança a emissão da nota.
- **Credencial:** senha e certificado são pessoais (`fiscal:FIS-KB-150`). A IA nunca pede, lê, digita ou guarda senha, token ou certificado; o login é da contadora.
- **Modo manual de reserva:** `scripts/montar_lote.py roteiro --lote lote.json --saida roteiro.md` gera o quadro campo a campo de cada nota aprovada para a contadora emitir sozinha (quando o navegador não estiver disponível ou ela preferir).
- **Caminho oficial por API** (Sefin Nacional para emitir e ADN para distribuir; `fiscal:FIS-KB-020`, `softwares:NFSE-04`): exige certificado digital e credenciamento prévio no Painel do Contribuinte. Fase futura, com ok da AC.
- **Município:** Curitiba e São José dos Pinhais aparecem como aderentes ao Emissor Nacional, com convênio ativo (planilha de 24/11/2026, `fiscal:FIS-KB-024`; vigência desde 30/08/2023 e 31/12/2025). Isso não prova que o município obriga todos a emitir pelo Emissor Nacional: na dúvida, a contadora confirma.

Base: POP FIS-63 "Emissão de notas fiscais no Portal Nacional da NFS-e"
(Central de Processos, Controle Pronto; fonte Contabilidade Estruturada, Aula
15). Regras de legislação conferidas em 30/11/2026 (ver abaixo).

Endereço: https://www.nfse.gov.br/EmissorNacional

## Login (a contadora faz)

Usuário e senha (CNPJ), certificado digital (e-CNPJ) ou gov.br
(`softwares:NFSE-02`). A skill só começa quando a tela "Acesso Rápido" estiver
aberta.

## Emitir, campo a campo

Esta tabela é o molde. `montar_lote.py roteiro --lote lote.json --saida
roteiro.md` troca a coluna "De onde vem" pelos valores de cada nota aprovada
(tomador, código, NBS, valor, retenção e alíquota), com a origem de cada um: é
o quadro que a IA segue no navegador e o modo manual de reserva da contadora.

| Passo | Tela / campo | O que preencher | De onde vem |
|---|---|---|---|
| 1 | Acesso Rápido → **Nova NFS-e** | primeiro ícone | — |
| 2 | **Data de Competência** | data de hoje, salvo outra aprovada no lote | lote |
| 3 | **Emitente da NFS-e** | só conferir: emitir como Prestador, município, CNPJ, razão social, opção no Simples | ficha |
| 4 | **Regime de Apuração dos Tributos no Simples Nacional** | 1ª opção (federais e municipal pelo Simples). Não optante: o portal deixa NÃO OPTANTE sozinho | ficha |
| 5 | **Tomador do serviço** | dados do tomador ou **Tomador não informado** | lote |
| 6 | **Intermediário do serviço** | **Intermediário não informado** | — |
| 7 | **Local da prestação do serviço** | país e município onde o serviço foi executado | lote |
| 8 | **Código de Tributação Nacional** | código da linha (ou estrela de favoritos) | ficha/ac-fiscal |
| 9 | Exportação, imunidade ou não incidência do ISSQN? | **Não**, salvo indicação na ficha | ficha |
| 10 | **Descrição do Serviço** | descrição aprovada | lote |
| 11 | (rolar) → próximo passo | — | — |
| 12 | **Valor do serviço prestado** | valor | lote |
| 13 | Descontos e **Tributação municipal** | descontos, retenção do ISSQN pelo tomador, exigibilidade suspensa, benefício | lote/ficha |
| 14 | **Valor aproximado dos tributos** → Informar alíquota do Simples Nacional | alíquota de ISS no campo **Alíquota no Simples Nacional** | ficha |
| 15 | Resumo | comparar campo a campo com a linha aprovada: anote o resumo em `tela.json` e rode `scripts/montar_lote.py conferir-tela`; DIVERGE = não emitir, registrar `parada` e chamar a contadora | script |
| 16 | **Emitir NFS-e** | só se o resumo bater | gate |

Local da prestação diferente da sede pode exigir retenção de ISS no município
do serviço: se a ficha não diz nada, a linha volta como pergunta.

NBS, indicador de operação (cIndOp) e cClassTrib: quem escolhe é a contadora,
na ficha do cliente. Se o portal pedir algum deles e a ficha não tiver, a linha
para. A partir de 01/01/2027 a nota do Simples também leva os grupos de IBS/CBS.

## Depois de emitir

Na listagem de notas emitidas, clique na nota: **Download XML** e **Download
DANFS-e**, e salve os dois na pasta do pacote
(`Clientes/<cliente>/<AAAA-MM>/FIS-63/notas/`). Registre e confira:

```
python3 scripts/montar_lote.py registrar --lote lote.json --id N1 --situacao emitida --xml <arquivo.xml>
python3 scripts/ler_nfse_nacional.py conferir --xml <pasta dos XML> --lote lote.json
```

`registrar --xml` lê o número e a chave da nota no próprio XML (recusa
`--numero` que não bate com o arquivo). A conferência devolve OK ou DIVERGE por
nota (campo que não bate com a linha aprovada) e lista as linhas aprovadas que
ficaram sem XML. Número e valor iguais ao lote, lidos do XML pelo script, são a
evidência da emissão. DIVERGE depois de emitida: chame a contadora (cancelar
ou substituir é decisão dela, uma nota por vez).

Nota parada (captcha, tela diferente, resumo que não bate): registre com
`--situacao parada --motivo "..."` e siga para a próxima.

## Cancelar ou substituir

Listagem → clique na nota → **Cancelar NFS-e** ou **Substituir**. Uma nota por
vez, com ok explícito (o roteiro traz o número, a competência e o motivo).
Cancelamento fora da competência: avisar o escritório por causa da apuração.

## Critério de conclusão (do POP)

A NFS-e foi emitida em Emitir NFS-e, depois do resumo da nota.
