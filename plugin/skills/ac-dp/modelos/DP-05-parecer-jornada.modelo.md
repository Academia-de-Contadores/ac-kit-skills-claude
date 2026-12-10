# Modelo DP-05: parecer de jornada ao cliente

> Meio do POP DP-05 (nível E0). Preencha com a saída de
> `scripts/calculo_eventos.py jornada` rodada duas vezes (data de hoje e
> 16/12/2026) e com a CCT do cliente. Sem a CCT, o parecer sai com a
> pendência escrita. Nunca sugerir redução de salário ou de piso, nem passar
> empregado para PJ. Escala 6x1 ou semana acima do limite novo: pare e chame
> a contadora antes de mandar qualquer coisa.

## Parecer (mensagem pronta)

Oi, {{contato}}! Conferimos a jornada da equipe da {{cliente}}:

1. **Como está hoje:** {{escala_atual}}: {{semana_atual}} por semana e {{repousos}} folga(s).
2. **Limite que vale:** {{limite_hoje}} por semana hoje. A partir de 16/12/2026, 42 horas com 2 folgas; a partir de 16/12/2027, 40 horas (Emenda Constitucional 141/2026). O limite e as folgas são apurados pela média do mês (Decreto 13.173/2026). Sem acordo coletivo, até 15/12/2027 as 42 horas podem ser feitas em 5 dias de até 8h24, sem hora extra pelos 24 minutos (decisão provisória do STF, ainda sem julgamento final).
3. **O que a convenção coletiva diz:** {{clausulas_cct}}.
4. **O que fazer:** {{recomendacao}}.
5. **Pendências:** {{pendencias}}.

Qualquer mudança de horário, compensação ou banco de horas precisa de acordo por escrito antes de começar.

## Quadro: escala atual e escala proposta

| | Hoje | Proposta |
|---|---|---|
| Dias de trabalho | {{dias_hoje}} | {{dias_proposta}} |
| Horas por semana | {{semana_atual}} | {{semana_proposta}} |
| Folgas por semana | {{repousos}} | {{repousos_proposta}} |
| Atende 16/12/2026 (42h e 2 folgas) | {{atende_2026}} | {{atende_2026_proposta}} |
| Atende 16/12/2027 (40h) | {{atende_2027}} | {{atende_2027_proposta}} |

O que muda na folha e no ponto quando a escala mudar: divisor da hora (210 a partir de 16/12/2026 e 200 a partir de
16/12/2027, Decreto 13.173/2026; se a CCT tiver divisor menor, vale o da CCT),
controle de ponto parametrizado antes do início, alteração contratual no eSocial (S-2206)
e comunicado por escrito à equipe (DPE-03 tem o passo a passo).

## Minuta: acordo individual de banco de horas

> Só quando a CCT não proibir nem regular de outro jeito: se a CCT tratar do
> banco de horas, siga a cláusula. Compensação acima de 6 meses só com o
> sindicato (CLT, art. 59, § 5º). Revisão final da contadora.

ACORDO INDIVIDUAL DE BANCO DE HORAS

Empregador: {{cliente}}, CNPJ {{cnpj}}. Empregado(a): {{nome}}, CPF {{cpf}}.

1. As horas trabalhadas além da jornada contratual de {{jornada_contratual}} podem ser
   compensadas com folga ou redução de jornada em até 6 (seis) meses (CLT, art. 59, § 5º).
2. A jornada do dia não passa de 10 horas e o limite semanal em vigor é respeitado (CLT, art. 59).
3. As horas não compensadas no prazo são pagas como extras, com o adicional da CCT ou, no mínimo, 50%.
4. Na rescisão, o saldo de horas não compensadas é pago como hora extra (CLT, art. 59, § 3º).
5. Vigência: de {{inicio}} a {{fim}}.

{{cidade}}, {{data}}. Assinaturas do empregador e do empregado.

## De onde vem cada campo

| Campo | Origem |
|---|---|
| `escala_atual`, `dias_hoje` | jornada atual por função, informada pelo cliente |
| `semana_atual`, `repousos`, `limite_hoje`, `atende_2026`, `atende_2027` | script: `calculo_eventos.py jornada` (campos `semana`, `repousos_na_semana`, `limite_semanal`, `proximas_regras`) |
| `semana_proposta`, `repousos_proposta`, `atende_*_proposta` | script, rodado com a escala proposta |
| `clausulas_cct` | CCT do cliente no Mediador (dp:dp-036); sem CCT: "CCT não conferida" e pendência |
| `recomendacao` | contadora, a partir do quadro |
| `cliente`, `cnpj` | cadastro do cliente |
| `nome`, `cpf`, `jornada_contratual` | ficha do funcionário (DP-03) |
