# Checklist DP-37: rescisão de funcionário

> Meio de execução do POP DP-37 (nível E1). A IA prepara e confere; quem clica, transmite, envia ou paga é a contadora. A IA nunca pede, lê, digita ou guarda senha, token ou certificado.

## 1. O que pedir antes de começar

- [ ] dados da rescisão no modelo `modelos/rescisao-dados.exemplo.csv` (datas, motivo, aviso, médias, férias vencidas, saldo do FGTS)
- [ ] comprovação do tipo (carta de pedido de demissão, aviso assinado, acordo)
- [ ] eventos do mês no modelo `modelos/ponto-do-mes.exemplo.csv`
- [ ] saldo do FGTS para fins rescisórios

## 2. O que a IA confere

- [ ] tipo de rescisão existe na Tabela 19 do eSocial e tem comprovação
- [ ] verbas pelo script: saldo de salário, aviso (30 + 3 por ano, até 90), 13º e férias proporcionais com o terço, férias vencidas e multa do FGTS
- [ ] data limite do pagamento: 10 dias do término (CLT, art. 477, § 6º)
- [ ] estabilidade (gestante, CIPA, acidente e, a partir de 01/01/2027, pai em licença-paternidade ou até 1 mês depois dela), afastamento ou CCT com verba própria: marcar
- [ ] consignado do Crédito do Trabalhador: desconto na rescisão é o menor entre o percentual de garantia (Portal Emprega Brasil) e o saldo devedor, dentro de 40% (Lei 10.820/2003); a parcela vai na guia do FGTS Digital
- [ ] itens do POP: recibo e quitação, exame demissional, saldo para fins rescisórios no FGTS Digital (não o extrato da Caixa), guia rescisória do FGTS Digital com a multa (DP-40; GRRF só para competências até 02/2024), chave de saque, seguro-desemprego (DP-41), baixa na CTPS

## 3. Contas (só por script)

`python3 scripts/calculo_eventos.py rescisao --admissao AAAA-MM-DD --desligamento AAAA-MM-DD --salario X --motivo sem_justa_causa|pedido_demissao|acordo|justa_causa --aviso indenizado|trabalhado|nao_cumprido|dispensado --saldo-fgts X`. O script não decide a incidência de INSS, IRRF e FGTS por verba (Tabelas 03 e 21 do eSocial): isso segue o `calculo_folha.py`.

## 4. Onde a contadora age (gate)

- [ ] calcula a rescisão no Domínio e envia o S-2299
- [ ] emite a guia rescisória no FGTS Digital (DP-40) e o requerimento do seguro-desemprego (DP-41)
- [ ] manda ao cliente prazos e documentos (DP-36)

## 5. Evidência para o pacote

- [ ] checklist executado e `calculo-rescisao.json` no pacote
- [ ] recibo assinado, guias pagas e baixa na carteira na pasta do funcionário

## 6. Pare se

- tipo de rescisão sem comprovação
- gestante, afastado ou com estabilidade (inclusive o pai na estabilidade da licença-paternidade)
- consignado sem consulta do percentual de garantia
- prazo de 10 dias vencendo
- CCT com verba própria
- verba do Domínio diferente do script

## 7. Fontes

- `dp:dp-001`: CLT: aviso prévio (art. 487), prazo de 10 dias para pagar a rescisão (art. 477, § 6º) e férias na rescisão (art. 146)
- `dp:dp-011`: Lei 12.506/2011: aviso prévio de 30 dias mais 3 por ano completo, até 90
- `dp:dp-007`: Lei 8.036/1990, art. 18: multa de 40% do FGTS na dispensa sem justa causa (20% no acordo)
- `dp:dp-022`: eSocial, Tabela 19: motivos de desligamento
- `dp:dp-028`: FGTS Digital, Perguntas Frequentes: recolhimento pelo FGTS Digital desde a competência 03/2024; guia rescisória até 10 dias do desligamento
- `dp:dp-043`: TST, Súmulas 157, 171, 261 e 328: 13º e férias proporcionais no pedido de demissão e terço de férias
- `dp:dp-047`: FGTS Digital, Nota Orientativa 13/2026: FGTS do 13º e da competência do desligamento
- `dp:dp-024`: MOS do eSocial S-1.3: evento S-2299 (desligamento)
- `dp:dp-027`: FGTS Digital, Manual de Orientação: saldo para fins rescisórios e guia rescisória
- `dp:dp-241`: Lei 15.371/2026, art. 4º: estabilidade do pai até 1 mês depois do fim da licença-paternidade
- `dp:dp-244`: Lei 10.820/2003, art. 1º, § 1º: consignado nas verbas rescisórias até 40%
- `dp:dp-245`: Crédito do Trabalhador, Manual Operacional do Empregador (MTE): desconto na rescisão e guia do FGTS Digital
