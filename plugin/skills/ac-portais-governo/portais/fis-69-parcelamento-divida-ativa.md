---
portal: "e-CAC (entrada) e sistema de negociações da PGFN: Parcelamento Simplificado não Previdenciário DAU"
url: "https://cav.receita.fazenda.gov.br/ecac/"
modo: guiado
login: govbr
saidas: ["guia da parcela em PDF", "parcelas.csv atualizado"]
---
# Receita: guia da parcela do parcelamento da dívida ativa (POP FIS-69)

Base: POP FIS-69 "Emissão da guia de parcelamento da dívida ativa". A entrada é
pelo e-CAC, sistema da Receita Federal: **nenhuma automação** (IN RFB
2.320/2026, art. 13, `comum:RFB-28`; Termo de Uso da RFB, item 7.2.2,
`softwares:ECAC-06`). A PGFN segue no modo guiado. **LACUNA DE FONTE OFICIAL:**
a norma do parcelamento simplificado da dívida ativa e as regras de rescisão
não estão na base; o vencimento no último dia útil do mês vem do aviso da tela.

## Quem opera

**A contadora clica em tudo**, com o gov.br nível ouro do titular ou a
procuração dela. A IA lê o passo a passo, confere o que a contadora mostra e
cuida da tabela de controle. A IA nunca pede, lê, digita ou guarda senha.

## Antes de entrar (a IA prepara)

| O que | De onde vem |
|---|---|
| CPF ou CNPJ do devedor | cliente.cnpj |
| Número do protocolo ou da conta de negociação | entrada.parcelas |
| Parcelas pagas e parcela do mês | entrada.parcelas (modelo `modelos/FIS-69-parcelas.exemplo.csv` da ac-fiscal) |

```sh
python3 scripts/controle_parcelas.py conferir --parcelas parcelas.csv --mes AAAA-MM
```

(`scripts/` da ac-fiscal.) Parcela vencida sem pagamento: parar.

## Emitir, passo a passo (a contadora clica)

| Passo | Tela / campo | O que preencher | De onde vem |
|---|---|---|---|
| 1 | e-CAC → **Entrar com gov.br** | a contadora entra (nível ouro) | contadora |
| 2 | **Dívida Ativa da União** → **Pagamento e Parcelamento** → **Parcelamento Simplificado não Previdenciário DAU** | a contadora clica | contadora |
| 3 | **Emitir guia de pagamento** → **DARF/DAS de prestação** → **Emitir** | abre o sistema da PGFN | contadora |
| 4 | **CNPJ/CPF** | CNPJ do devedor | cliente.cnpj |
| 5 | **Número do protocolo** | protocolo ou conta de negociação | entrada.parcelas |
| 6 | **Cálculo e demonstrativo**: parcela, valor da prestação, juros, amortização | a IA confere com a tabela de controle | script |
| 7 | gate | a contadora decide emitir | gate |
| 8 | **Emitir** | salvar o PDF em `Clientes/<cliente>/<AAAA-MM>/FIS-69/` | contadora |

## Depois de emitir

```sh
python3 scripts/controle_parcelas.py registrar --parcelas parcelas.csv --negociacao <número> \
  --parcela <n> --vencimento <vencimento da guia> --valor <valor da guia>
```

## Pare se

- há parcela anterior em atraso (risco de rescisão: a contadora decide);
- o protocolo não é encontrado;
- o valor ou os juros divergem do esperado;
- o gov.br não é nível ouro;
- a tela estiver diferente desta receita.

## Critério de conclusão (do POP)

A guia da parcela foi emitida. Para a skill: PDF salvo e tabela de controle
atualizada.
