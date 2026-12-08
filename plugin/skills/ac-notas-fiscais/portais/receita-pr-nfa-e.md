---
portal: "Receita Estadual do PR, NFA-e (modelo 55)"
url: "https://receita.pr.gov.br/login"
modo: navegador
login: senha_contadora
saidas: ["XML da NFA-e", "DANFE em PDF", "conferencia-xml.json"]
---
# Receita: NFA-e no portal da Receita Estadual do PR (POP FIS-60)

Base: POP FIS-60 "Emissão de nota fiscal (NFA-e) na Receita Estadual do PR"
(Central de Processos, Controle Pronto; POP do Fiscal que estava no Notion).
Leiaute da NF-e modelo 55: `fiscal:FIS-KB-057` e `fiscal:FIS-KB-058`.
Regulamento do ICMS do PR: `fiscal:FIS-KB-048`. Manual da NFA-e do PR
(`fiscal:FIS-KB-131`) ainda não aberto na base: o que não está no POP vira
"conferir na primeira execução".

Endereço: https://receita.pr.gov.br/login

## Quem opera

Depois do ok da contadora no rascunho, **a IA preenche e emite no portal pelo
navegador da contadora** (navegador integrado do app Claude ou Claude in
Chrome), com o login que ela abriu. É um portal estadual: segue o padrão de
portal com gate (não é sistema da Receita Federal).

- **Login:** CPF e senha da contadora. A IA nunca pede, lê, digita ou guarda
  senha.
- **Consultas de apoio:** a consulta de CNPJ é sistema da Receita Federal
  (nenhuma automação): a contadora consulta ou o cliente manda o cartão CNPJ.
  O Sintegra/PR, quando pedir captcha, também é com a contadora.
- **Modo manual de reserva:** o rascunho preenchido (`modelos/FIS-60-rascunho-nfa-e.md`)
  é o roteiro para a contadora emitir sozinha.

## Antes de entrar (a IA prepara)

Preencher o `modelos/FIS-60-rascunho-nfa-e.md` com o pedido e o cadastro e
deixar em branco, marcado como pergunta, o que é decisão da contadora: CFOP,
NCM, indicador da IE do destinatário e consumidor final. A contadora escreve o
ok no próprio rascunho.

## Emitir, campo a campo

| Passo | Tela / campo | O que preencher | De onde vem |
|---|---|---|---|
| 1 | https://receita.pr.gov.br/login | a contadora entra (CPF, senha, **Login**) | contadora |
| 2 | menu à esquerda → **NFA-e MEI e NFA-e (Modelo 55)** → **Emissão** | clicar | — |
| 3 | dados do emitente (Nome/Razão Social, CNPJ, endereço) | só conferir com o cadastro → **Avançar** | cliente.cnpj, cliente.razao_social |
| 4 | **Tipo de Documento** do destinatário | CPF, CNPJ ou Identificação Estrangeira | entrada.rascunho |
| 5 | documento, **Nome/Razão Social**, **País**, **CEP**, **Logradouro**, **UF**, **Município**, **Bairro** | campos com \* são obrigatórios | entrada.rascunho |
| 6 | **Indicador da IE do Destinatário** | 1 - Contribuinte ICMS (pede a **Inscrição Estadual**) ou Não contribuinte → **Avançar** | contadora |
| 7 | aba **Identificação da Nota** | Natureza, Tipo de Operação, Destino, Finalidade, Presença, Data de saída, Consumidor final, Intermediador, Referenciados, Autorização de XML | entrada.rascunho |
| 8 | aba **Produtos** | descrição, quantidade, valor unitário, **CFOP**, **NCM**, **Código do Produto**, **Unidade Comercial** | entrada.rascunho |
| 9 | aba **Forma de Pagamento** → **Nova Forma de Pagamento** | meio de pagamento (sem informação: "90 - Sem pagamento") → **Salvar** | entrada.rascunho |
| 10 | aba **Transporte** → **Modalidade do Frete** | "9 - Sem Ocorrência de Transporte", salvo outro no rascunho → **Avançar** | entrada.rascunho |
| 11 | tela de resumo (produtos, transporte, total) | comparar com o rascunho aprovado: destinatário, CFOP, NCM, quantidade, valores e total; diferente = não emitir e chamar a contadora | entrada.rascunho |
| 12 | **Emitir** | só se o resumo bater | gate |
| 13 | depois de emitir | baixar XML e DANFE, se o portal oferecer, para `notas/` (tela não descrita no POP: conferir na primeira execução) | — |

## Depois de emitir

```sh
python3 scripts/ler_nfe.py conferir notas/ --cnpj <CNPJ do emitente> --competencia <AAAA-MM> --modelo 55 \
  --saida conferencia-xml.json
```

Conferir também, à mão, o total e o destinatário do XML com o rascunho.

## Evidência

- Rascunho com o ok da contadora.
- XML e DANFE em `notas/`, com sha256.
- `conferencia-xml.json` sem pendência.

## Pare se

- CFOP, NCM, indicador da IE ou consumidor final sem decisão da contadora no rascunho;
- o cliente não tiver atividade de venda no cadastro (a contadora confirma antes);
- venda para outro estado (CFOP 6xxx): conferir com a contadora o destino e o ICMS antes;
- login, captcha, certificado, erro de validação, aviso do portal ou tela diferente desta receita;
- o resumo não bater com o rascunho.

## Critério de conclusão (do POP)

A nota está emitida depois do clique em **Emitir**, na tela de resumo. Para a
skill: emitida, XML salvo e conferido.
