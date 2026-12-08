# Modelo DP-38: orientação ao funcionário depois da rescisão

> Texto da Day (seções 1 a 3 do POP) ajustado ao caso. O material é de 2023:
> o FGTS rescisório hoje é recolhido pelo FGTS Digital (`dp:dp-028`) e o
> pedido do seguro-desemprego vai do 7º ao 120º dia depois da dispensa
> (`dp:dp-048`). Só vale para dispensa que dá direito ao saque e ao seguro.

Oi, {{nome}}! Depois da rescisão, faça nesta ordem:

**1. Saque do FGTS**
- Pelo aplicativo FGTS (Meus Saques) ou na Caixa, a partir de {{data_saque}}
  (campo "Disponível para Saque a Partir de" do comprovante).
- Leve documento pessoal, carteira de trabalho e o recibo e a quitação da rescisão.
- {{frase_saque_aniversario}}

**2. Seguro-desemprego**
- Com o número do requerimento ({{numero_requerimento}}), peça pelo gov.br
  (Solicitar o Seguro-Desemprego) ou no SINE, do 7º ao 120º dia depois da
  dispensa.
- Leve o requerimento e o CPF.

Qualquer dúvida, fale com a empresa.

## De onde vem cada campo

| Campo | Origem |
|---|---|
| `nome` | cadastro do funcionário |
| `data_saque` | comprovante de movimentação do FGTS |
| `frase_saque_aniversario` | se estiver no saque-aniversário: "Você está no saque-aniversário: o saque do saldo segue a regra dessa opção; confira no aplicativo." |
| `numero_requerimento` | requerimento do DP-41 |
