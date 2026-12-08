# Modelo DP-21: aviso prévio de férias

> Campos do relatório "Aviso de Férias Deskjet" do Domínio (Relatórios, Aviso
> Prévio, Férias). As datas saem de `scripts/calculo_eventos.py ferias`
> (`inicio_gozo`, `fim_gozo`, `retorno`, `aviso_ate`, `pagamento_ate`); o aviso
> precisa ser dado até 30 dias antes do início (CLT, art. 135).

**AVISO DE FÉRIAS**

Empresa: {{razao_social}} · CNPJ: {{cnpj}}
Empregado(a): {{nome}} · CTPS: {{ctps}}

Comunicamos que suas férias, referentes ao período aquisitivo de
{{periodo_aquisitivo}}, serão concedidas de {{inicio_gozo}} a {{fim_gozo}},
com retorno ao trabalho em {{retorno}}.{{frase_abono}}

{{cidade}}, {{data_aviso}}.

Ciente: ______________________ {{nome}}

## De onde vem cada campo

| Campo | Origem |
|---|---|
| razão social, CNPJ, cidade | cadastro do cliente |
| nome, CTPS | cadastro do funcionário no Domínio |
| período aquisitivo, início, fim, retorno | `calculo_eventos.py ferias` (igual ao recibo do DP-23) |
| `frase_abono` | se houver abono: "Abono pecuniário de {{dias_abono}} dias." |
| `data_aviso` | dia da emissão, que não pode passar de `aviso_ate` |
