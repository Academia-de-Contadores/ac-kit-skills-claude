# FIS-49 · Checklist da DIRBI

> Meio do POP FIS-49 (nível E1). A DIRBI é preenchida e enviada no e-CAC: sistema
> da Receita Federal, sem automação (IN RFB 2.320/2026, art. 13, `comum:RFB-28`;
> Termo de Uso da RFB, item 7.2.2, `softwares:ECAC-06`). A IA prepara a
> planilha de fruição e o quadro de preenchimento; a contadora lança e envia.
> Prazo e lista de benefícios: conferir na página oficial (`fiscal:FIS-KB-064`)
> antes de cada entrega; a IN que ampliou a lista em 2026 não está na base.

## 1. O que pedir

| O que | De onde vem | Obrigatório |
|---|---|---|
| competência (mês e ano) | rotina do mês | sim |
| benefício usufruído e o código dele na lista da DIRBI | contadora (lista da página oficial) | sim |
| memória de cálculo: tributo que seria devido sem o benefício e o que foi pago | Domínio e guias do mês | sim |
| regime da empresa (não é MEI nem Simples, salvo CPRB) | cadastro do cliente | sim |

## 2. O que a IA confere e prepara

- [ ] Planilha de fruição por benefício: código, tributo, devido sem o benefício, pago, exoneração (devido sem benefício menos pago). Exemplo do POP: 10.000,00 menos 2.000,00 = 8.000,00.
- [ ] A conta da exoneração é feita na planilha conferida (fórmula visível), não em texto.
- [ ] Cada valor da memória bate com o relatório ou a guia de origem.
- [ ] Quadro de preenchimento: período, benefício, tributo, valor do campo Valor.

## 3. Onde a contadora age

1. Entra no e-CAC da empresa (certificado dela, com procuração).
2. Regimes e Registros Especiais, Declarar Incentivos, Nova Declaração, mês e ano, Preencher.
3. Incluir Fruição no benefício, informa o valor da exoneração, Próximo, confere e Concluir.

## 4. Depois

- [ ] Comprovante ou consulta da declaração enviada com o período e os valores do quadro.

## 5. Evidência

- planilha de fruição com a memória de cálculo
- comprovante da entrega

## 6. Pare se

- o benefício não está na lista vigente ou o código está em dúvida
- falta a memória de cálculo
- a empresa é do Simples ou MEI (só entrega em caso de CPRB: a contadora confirma)
- captcha, certificado, erro ou tela diferente no e-CAC
