# Checklist DP-12: empréstimo consignado (Crédito do Trabalhador)

> Meio de execução do POP DP-12 (nível E1). A IA prepara e confere; quem clica, transmite, envia ou paga é a contadora. A IA nunca pede, lê, digita ou guarda senha, token ou certificado.

Limite de margem: 35% da remuneração disponível para empréstimos, dentro de 40% no total com o cartão (Lei 10.820/2003, art. 1º, § 1º, `dp:dp-244`; Portaria MTE 435/2025, art. 30, no manual `dp:dp-245`). A IA não calcula a margem (o portal e o Domínio aplicam); só confere se o valor do CSV é o mesmo do recibo.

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
- [ ] emite a guia do FGTS Digital (Gestão de Guias) com as parcelas do consignado e paga até o dia 20 do mês seguinte ao do desconto (dia útil anterior se cair em fim de semana ou feriado); parcela vencida desde a competência 02/2026 vai na mesma guia com IPCA, juros de 0,033% ao dia e multa de 2% (Portaria MTE 506/2026)

## 4. Evidência para o pacote

- [ ] CSV do portal registrado como entrada (sha256)
- [ ] conferencia-consignado.csv com OK ou DIVERGE por funcionário
- [ ] comprovante de pagamento da guia do FGTS Digital com o consignado

## 5. Pare se

- CSV não abre ou não tem a competência pedida
- parcela do CSV diferente do recibo
- funcionário do CSV não existe na folha
- desconto maior que o líquido
- guia do consignado não paga até o vencimento (o empregador que reteve responde como devedor principal, Lei 10.820/2003, art. 5º, § 1º)

## 6. Fontes

- `dp:dp-027`: FGTS Digital, Manual de Orientação v1.70: parcelas do consignado do Crédito do Trabalhador pagas na guia do FGTS Digital
- `dp:dp-244`: Lei 10.820/2003: margem de 40% (35% empréstimos e 5% cartão) e responsabilidade do empregador que retém e não repassa
- `dp:dp-245`: Crédito do Trabalhador, Manual Operacional do Empregador (MTE): competência do desconto, vencimento no dia 20 e encargos da parcela vencida (Portaria MTE 506/2026)
- `dp:dp-024`: MOS do eSocial S-1.3: informação do empréstimo consignado na remuneração do trabalhador (S-1200)
