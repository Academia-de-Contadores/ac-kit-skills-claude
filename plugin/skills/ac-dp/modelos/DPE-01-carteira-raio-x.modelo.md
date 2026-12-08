# Modelo DPE-01: classificação da carteira e mensagens do Raio-X 6x1

> Meio do POP DPE-01 (nível E2). A IA roda `scripts/calculo_eventos.py jornada`
> com a escala mais comum de cada cliente, na data de hoje, monta a planilha e
> prepara a mensagem do grupo. Quem manda as mensagens é a contadora, uma a
> uma, depois do ok dela. Nunca prometer economia, nunca sugerir reduzir
> salário nem passar empregado para PJ.

Grupos (proposta da IA; a Day confirma): **A** = a escala de hoje não atende a regra de 16/12/2026 (42 horas ou 2 repousos); **B** = atende 16/12/2026, mas não as 40 horas de 16/12/2027; **C** = atende as duas datas. O grupo sai das respostas do script `calculo_eventos.py jornada` (`proximas_regras[].escala_atende`).

## Planilha da carteira (csv, separador ;)

```
cliente;cnpj;folha_conosco;empregados;cct;escala_atual;semana;repousos;atende_16_12_2026;atende_16_12_2027;grupo;prioridade;dado_que_falta
{{cliente}};{{cnpj}};{{folha_conosco}};{{empregados}};{{cct}};{{escala}};{{semana}};{{repousos}};{{atende_2026}};{{atende_2027}};{{grupo}};{{prioridade}};{{falta}}
```

Prioridade: grupo A primeiro; dentro do grupo, quem tem mais empregados.

## Mensagem do grupo A (precisa mudar até 16/12/2026)

Oi, {{contato}}! A partir de 16/12/2026 a jornada passa a ter no máximo 42 horas por
semana e 2 folgas (Emenda Constitucional 141/2026). Pela escala que temos aqui, a equipe
da {{cliente}} trabalha {{escala}} com {{repousos}} folga por semana, então vai
precisar mudar antes dessa data. Posso te mostrar os caminhos em 10 minutos:
{{opcao_horario_1}} ou {{opcao_horario_2}}?

## Mensagem do grupo B (atende 16/12/2026, precisa ajustar até 16/12/2027)

Oi, {{contato}}! A escala da {{cliente}} já atende a regra de 16/12/2026 (42 horas e 2
folgas), mas a partir de 16/12/2027 o limite passa a 40 horas por semana (Emenda
Constitucional 141/2026). Vale planejar agora, sem correria. Conversamos 10 minutos
{{opcao_horario_1}} ou {{opcao_horario_2}}?

## Mensagem do grupo C (atende as duas datas)

Oi, {{contato}}! Conferimos a escala da {{cliente}}: ela já atende as regras novas de
jornada. Só fica a recomendação de revisar a convenção coletiva, porque cláusulas que
não combinam com a regra nova perdem efeito (Emenda Constitucional 141/2026, art. 3º).

## Roteiro de ligação (5 a 8 minutos)

1. Abertura (0 a 1 min): quem fala e por que liga.
2. Alerta (1 a 2 min): a regra e a data do grupo, sem prometer economia.
3. Diagnóstico (2 a 5 min): quantos funcionários, quem trabalha aos sábados e domingos,
   horário de abertura e fechamento, CCT.
4. Próximo passo (5 a 8 min): reunião com duas opções de horário (DPE-02).

## De onde vem cada campo

| Campo | Origem |
|---|---|
| `cliente`, `cnpj`, `folha_conosco`, `empregados`, `escala` | carteira do escritório (modelo `DPE-01-carteira.exemplo.csv`) |
| `cct` | extrato do Mediador (dp:dp-036); sem CCT, `dado_que_falta` = "CCT" |
| `semana`, `repousos`, `atende_2026`, `atende_2027` | script: `calculo_eventos.py jornada` (`semana`, `repousos_na_semana`, `proximas_regras`) |
| `grupo` | regra dos grupos acima, a partir do script (proposta; a Day confirma) |
| `contato`, `opcao_horario_*` | contadora |
