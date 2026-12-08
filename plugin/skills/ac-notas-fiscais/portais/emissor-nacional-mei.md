---
portal: "Emissor Nacional da NFS-e (MEI)"
url: "https://www.nfse.gov.br/EmissorNacional"
modo: navegador
login: govbr
saidas: ["XML da NFS-e", "DANFS-e em PDF", "conferencia-xml.json"]
---
# Receita: NFS-e do MEI no Emissor Nacional (POP FIS-59)

> **Legislação (conferida em 30/11/2026):** teto do MEI de R$ 81 mil em 2026
> (LC 123, art. 18-A, `fiscal:FIS-KB-001`), **R$ 110 mil em 2027** e **R$ 140
> mil a partir de 2028** (LC 238/2026, `fiscal:FIS-KB-005`). O alerta usa o teto
> do ano da nota, lido de `dados/teto-mei-2026.json` por `scripts/nota_mei.py`.
> O leiaute da NFS-e muda com a NT 009 a partir de 07/12/2026
> (`fiscal:FIS-KB-007`): refazer o roteiro de telas antes da primeira emissão
> depois dessa data.

Esta receita completa a `mei.md` (mesmo portal e assunto) com quem opera, de
onde vem cada campo, a conferência antes do clique e a evidência. Base: POP
FIS-59 "Emissão de NFS-e do MEI" (Central de Processos, Controle Pronto).

Endereço: https://www.nfse.gov.br/EmissorNacional

## Quem opera

Depois do ok da contadora no rascunho, **a IA emite no Emissor Nacional pelo
navegador da contadora** (navegador integrado do app Claude ou Claude in
Chrome), com o login que a contadora ou a cliente abriu. É a mesma decisão da
AC de 30/11/2026 para a NFS-e (Termo de Uso da RFB, item 7.2.2,
`softwares:ECAC-06`; `fiscal:FIS-KB-150`), que vale só para o Emissor Nacional.

- **Login:** gov.br da cliente MEI, ou usuário e senha, ou certificado
  (`softwares:NFSE-02`). Quem digita é a contadora ou a cliente. A IA nunca
  pede, lê, digita ou guarda senha ou código do gov.br.
- **Procuração no e-CAC:** fora de qualquer automação (IN RFB 2.320/2026, art.
  13, `comum:RFB-28`).
- **Modo manual de reserva:** o `rascunho.json` tem todos os campos; a
  contadora emite sozinha seguindo a tabela abaixo.

## Antes de entrar (a IA prepara)

```sh
python3 scripts/nota_mei.py rascunho --cliente cliente.json --pedido pedido-mei.csv \
  --faturamento faturamento.csv --saida rascunho.json
python3 scripts/nota_mei.py aprovar --rascunho rascunho.json --por "<contadora>" --texto "<o ok dela>"
```

`pedido-mei.csv` segue o modelo `modelos/pedido-nota-mei.exemplo.csv` e o
faturamento, `modelos/faturamento-mei.exemplo.csv`. `rascunho` monta a nota com os dados do cadastro e do pedido e confere o teto
do ano. Estado `fora` (passa do teto, serviço fora do cadastro, falta código,
caso especial) ou `pergunta` (tomador sem documento, outro município): não há
ok possível até resolver. `aprovar` guarda o ok da contadora na linha.

## Emitir, campo a campo

| Passo | Tela / campo | O que preencher | De onde vem |
|---|---|---|---|
| 1 | Acesso Rápido → **Nova NFS-e** | primeiro ícone | — |
| 2 | **Data de Competência** | data da nota | lote.data_competencia |
| 3 | Você irá emitir esta NFS-e como? | **Prestador** | — |
| 4 | Dados do emitente | só conferir: município, CNPJ, razão social e opção "Optante - Microempreendedor Individual (MEI)" | cliente.cnpj, cliente.razao_social, cliente.municipio |
| 5 | **Tomador do serviço** | CPF ou CNPJ e nome do tomador, ou **Tomador não informado** só com ok da contadora | lote.tomador |
| 6 | **Intermediário do serviço** | **Intermediário não informado** | — |
| 7 | **Local da prestação do serviço** | país e município | lote.local_prestacao |
| 8 | **Código de Tributação Nacional** | código do serviço | cliente.servicos, lote.codigo_tributacao_nacional |
| 9 | Exportação, imunidade ou não incidência do ISSQN? | **Não** (o caso especial sai do rascunho como `fora`) | lote.estado |
| 10 | **Descrição do Serviço** | descrição aprovada | lote.descricao |
| 11 | **Avançar** | — | — |
| 12 | **Valor do serviço prestado** | valor | lote.valor_servico |
| 13 | **Valor aproximado dos tributos** | "Não informar nenhum valor estimado para os Tributos (Decreto 8.264/2014)" → **Avançar** | — |
| 14 | Resumo | comparar campo a campo com o rascunho aprovado (CNPJ do tomador, código, descrição, valor, data); diferente = não emitir, chamar a contadora | script |
| 15 | **Emitir NFS-e** | só se o resumo bater | gate |
| 16 | nota emitida → **Download XML** e **Download DANFS-e** | salvar em `notas/` no pacote | — |

## Depois de emitir

```sh
python3 scripts/ler_nfse_nacional.py conferir --xml notas/ --lote rascunho.json --saida conferencia-xml.json
```

O XML tem de bater com o rascunho aprovado (tomador, código, NBS, descrição,
valor e data). Depois, atualizar o faturamento do mês da cliente (FIS-03) com o
valor da nota.

## Evidência

- `rascunho.json` com o ok da contadora e o limite do ano.
- XML e DANFS-e da nota em `notas/`.
- `conferencia-xml.json` sem DIVERGE.

## Pare se

- `nota_mei.py` devolver `fora` ou `pergunta` (teto, serviço fora do cadastro, falta código, caso especial, tomador sem documento, outro município);
- a opção no Simples não aparecer como MEI (a cliente pode ter sido desenquadrada; seguir o FIS-63 com a contadora);
- captcha, código do gov.br, login, erro de validação, aviso do portal ou tela diferente desta receita;
- o resumo da tela não bater com o rascunho;
- o XML baixado divergir do rascunho.

## Critério de conclusão (do POP)

A NFS-e foi emitida depois da conferência dos dados da nota. Para a skill:
emitida, XML salvo e conferido com o rascunho.
