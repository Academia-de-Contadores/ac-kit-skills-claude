---
portal: "Prefeitura de Curitiba, sistema do ISS (acesso da empresa)"
url: "https://www.curitiba.pr.gov.br/servicos/iss-curitiba-acesso-ao-sistema-emissao-da-nota-curitibana-nfs-e/601"
modo: navegador
login: senha_contadora
saidas: ["DAM NFS-e em PDF", "conferencia-dam.json"]
---
# Receita: DAM NFS-e no sistema do ISS de Curitiba (POP FIS-34)

Base: POP FIS-34 "Geração do DAM em Curitiba" (Aula 13). Legislação do ISS de
Curitiba pelo índice da Secretaria de Finanças (`fiscal:FIS-KB-010`) e manuais
do ISS (`fiscal:FIS-KB-053`, ainda não aberto na base): o que não está no POP
vira "conferir na primeira execução".

**Antes de tudo:** cliente do Simples ou MEI não leva DAM NFS-e à parte. O ISS
vai no DAS (LC 123/2006, art. 13, VIII, `fiscal:FIS-KB-001`). O script da
ac-fiscal para nesse caso.

## Quem opera

A IA preenche no navegador da contadora, com a sessão que ela abriu. **A
contadora entra** (usuário, senha e caracteres de validação). A IA nunca pede,
lê, digita ou guarda usuário, senha ou os caracteres.

## Antes de entrar (a IA prepara)

| O que | De onde vem |
|---|---|
| CNPJ, razão social e inscrição municipal | cliente.cnpj, cliente.razao_social, cliente.inscricao_municipal |
| Regime (Simples ou MEI: parar) | cliente.regime |
| Competência (ano e mês) | entrada.competencia |
| Notas do mês (número, valor, alíquota, ISS, retenção, situação) | entrada.notas_do_mes |
| ISS esperado no DAM | script |

```sh
python3 scripts/conferir_dam_iss.py --notas notas-do-mes.csv --competencia AAAA-MM \
  --regime <cliente.regime> --saida conferencia-dam.json
```

(`scripts/` da ac-fiscal; modelo da planilha em `modelos/FIS-34-notas-do-mes.exemplo.csv`.)

## Gerar, campo a campo

| Passo | Tela / campo | O que preencher | De onde vem |
|---|---|---|---|
| 1 | **Acesso ao Sistema**: Usuário, Senha, caracteres de validação, **Entrar** | a contadora entra com o acesso da empresa | contadora |
| 2 | aba **Emissão DAM's** → bloco **Emissão** → **DAM NFS-e** | clicar (não usar DAM avulso, estimativa nem Retenção Fonte sem pedido) | — |
| 3 | **Emissão DAM Nota Fiscal de Serviços Eletrônica (NFS-e)**: **Ano** | ano da competência | entrada.competencia |
| 4 | **Mês** | mês da competência | entrada.competencia |
| 5 | **Pesquisar** | clicar e comparar o valor da tela com `iss_dam` do script | script |
| 6 | gate | mostrar à contadora: cliente, competência, valor da tela, valor do script, vencimento; esperar o ok | gate |
| 7 | **Imprimir** | depois do ok, salvar o PDF em `Clientes/<cliente>/<AAAA-MM>/FIS-34/` | contadora |

## Conferir o que saiu

Rodar de novo o script com `--valor-dam <valor do PDF>`. Valor diferente, nota
cancelada ou substituída, ou nota fora da competência: pendência para a
contadora.

## Evidência

- PDF do DAM com a competência no nome e `conferencia-dam.json` no pacote.

## Pare se

- o cliente é do Simples ou MEI (o ISS está no DAS);
- o sistema pedir captcha, login de novo ou mostrar tela diferente desta receita;
- o valor da tela não bater com o ISS das notas;
- houver nota cancelada ou substituída no mês;
- o mês já estiver pago (a contadora confere antes de emitir de novo).

## Critério de conclusão (do POP)

O DAM do mês de competência foi pesquisado e impresso. Para a skill: PDF salvo
no pacote **e** conferido pelo script.
