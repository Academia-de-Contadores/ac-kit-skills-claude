---
portal: "e-CAC (entrada) e sistema de negociações da PGFN (parcelamento ou acordo de transação)"
url: "https://cav.receita.fazenda.gov.br/autenticacao/login"
modo: guiado
login: certificado
saidas: ["documento de arrecadação da parcela em PDF", "parcelas.csv atualizado"]
---
# Receita: guia da parcela de negociação na PGFN (POP FIS-72)

Base: POP FIS-72 "Emissão da guia de parcelamento na PGFN". A entrada é pelo
e-CAC: **nenhuma automação** (IN RFB 2.320/2026, art. 13, `comum:RFB-28`;
Termo de Uso da RFB, item 7.2.2, `softwares:ECAC-06`). A PGFN segue no modo
guiado. **LACUNA DE FONTE OFICIAL:** normas da PGFN sobre parcelamento e
transação não estão na base; horário do sistema e situação da conta vêm da
tela.

## Quem opera

**A contadora clica em tudo**, com o certificado do escritório e a procuração
do cliente. A IA lê o passo a passo, confere o que a contadora mostra, sugere o
nome do arquivo e cuida da tabela de controle.

## Antes de entrar (a IA prepara)

| O que | De onde vem |
|---|---|
| CNPJ da empresa | cliente.cnpj |
| Número da negociação e parcelas pagas | entrada.parcelas (modelo `modelos/FIS-69-parcelas.exemplo.csv` da ac-fiscal) |
| Procuração ativa | cliente.acessos.procuracao_ecac |

```sh
python3 scripts/controle_parcelas.py conferir --parcelas parcelas.csv --mes AAAA-MM --negociacao <número>
```

## Emitir, passo a passo (a contadora clica)

| Passo | Tela / campo | O que preencher | De onde vem |
|---|---|---|---|
| 1 | **Entrar com gov.br** → **Seu certificado digital** | certificado do escritório | contadora |
| 2 | **Alterar perfil de acesso** → **Procurador de pessoa jurídica - CNPJ** | CNPJ do cliente | cliente.cnpj |
| 3 | **Dívida Ativa da União** → **Pagamento e Parcelamento** → **Parcelamento Dívida Ativa da União** → **Ciente** | a contadora clica | contadora |
| 4 | **Negociar Dívida** → **Acessar (novo)** | conferir o horário de funcionamento na tela | contadora |
| 5 | **Consultar** → **Continuar** → **Emissão de Documento** → **Documento de arrecadação** | a contadora clica | contadora |
| 6 | negociação com **Situação da Conta** = Deferida | escolher a negociação da tabela | entrada.parcelas |
| 7 | gate | a contadora decide emitir a parcela do mês | gate |
| 8 | ícone de impressora da prestação do mês | salvar o PDF | contadora |
| 9 | nome do arquivo | `PARC.<modalidade> <MMAAAA> <cliente>` (o POP marca A VALIDAR a pasta "MEI") | script |

## Depois de emitir

```sh
python3 scripts/controle_parcelas.py registrar --parcelas parcelas.csv --negociacao <número> \
  --parcela <n> --vencimento <vencimento> --valor <valor>
```

## Pare se

- a negociação não está Deferida;
- há parcela anterior em atraso;
- o sistema está fora do horário;
- a procuração venceu;
- a tela estiver diferente desta receita.

## Critério de conclusão (do POP)

A guia da parcela do mês vigente foi emitida e salva na pasta de parcelamentos
do ano e da competência.
