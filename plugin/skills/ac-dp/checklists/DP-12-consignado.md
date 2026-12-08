# Checklist DP-12: empréstimo consignado (Crédito do Trabalhador)

> Meio de execução do POP DP-12 (nível E1). A IA prepara e confere; quem clica, transmite, envia ou paga é a contadora. A IA nunca pede, lê, digita ou guarda senha, token ou certificado.

Limite de margem: o POP fala em 35% da remuneração. Esse número ainda não tem fonte oficial na base (LACUNA DE FONTE OFICIAL): a IA não calcula a margem; só confere se o valor do CSV é o mesmo do recibo.

## 1. O que pedir antes de começar

- [ ] CSV dos empréstimos da competência baixado pela contadora no Portal do Empregador (Crédito do Trabalhador → Arquivos de Empréstimos), salvo na pasta do cliente
- [ ] recibo da folha do mês depois da importação no Domínio

## 2. O que a IA confere

- [ ] cada linha do CSV (CPF, instituição, valor da parcela, parcela atual e total) aparece no recibo do funcionário com o mesmo valor
- [ ] funcionário desligado ou afastado que ainda aparece no CSV: marcar para a contadora
- [ ] desconto maior que o líquido do funcionário: marcar (a parcela não cabe na folha do mês)
- [ ] nenhum empréstimo no CSV: registrar 'sem consignado na competência'

## 3. Onde a contadora age (gate)

- [ ] vincula a empresa no gov.br e entra no Portal do Empregador com o certificado (login dela)
- [ ] baixa o CSV e importa no Domínio (Processos → Empréstimo Consignado → Crédito do Trabalhador)
- [ ] decide o que fazer com parcela que não cabe ou com funcionário desligado

## 4. Evidência para o pacote

- [ ] CSV do portal registrado como entrada (sha256)
- [ ] conferencia-consignado.csv com OK ou DIVERGE por funcionário

## 5. Pare se

- CSV não abre ou não tem a competência pedida
- parcela do CSV diferente do recibo
- funcionário do CSV não existe na folha
- desconto maior que o líquido

## 6. Fontes

- `dp:dp-027`: FGTS Digital, Manual de Orientação v1.70: consignado do Crédito do Trabalhador recolhido pela guia do FGTS Digital a partir da competência 02/2026
- `dp:dp-024`: MOS do eSocial S-1.3: informação do empréstimo consignado na remuneração do trabalhador (S-1200)
