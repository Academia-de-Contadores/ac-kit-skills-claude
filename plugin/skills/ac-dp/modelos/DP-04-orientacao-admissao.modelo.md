# Modelo DP-04: orientação ao cliente antes da admissão

> Mensagem que aplica o guia da Day (seções 1 a 3 do POP) ao caso do cliente.
> A conta do DSR do horista sai de `scripts/calculo_eventos.py dsr` (a fórmula
> é a do POP: salário / dias úteis x domingos e feriados). A orientação só vai
> ao cliente com o ok da contadora.

Oi, {{nome_cliente}}! Para a admissão de {{nome_funcionario}} ({{funcao}}, CBO {{cbo}}):

1. **Exames:** agende o exame admissional antes do primeiro dia; sem ASO apto não registramos.
2. **Experiência:** {{experiencia}}.
3. **Contrato:** {{tipo_contrato}}.{{frase_horista}}
4. **Salário:** {{salario}} ({{frase_piso}}).
5. **Jornada:** {{jornada}}.{{frase_escala}}
6. **Benefícios da convenção:** {{beneficios_cct}}.
7. **Vale-transporte e dependentes:** {{vt_dependentes}}.{{frase_equiparacao}}

Mande os documentos da lista do DP-02 pelo canal do escritório.

## De onde vem cada campo

| Campo | Origem |
|---|---|
| `nome_cliente`, `nome_funcionario`, `funcao`, `cbo`, `salario`, `jornada`, `experiencia`, `tipo_contrato` | dados da vaga (`modelos/dados-admissao.exemplo.csv`) |
| `frase_horista` | só para horista: "salário de {{salario_mes}} mais DSR de {{dsr}}", com os dois valores de `calculo_eventos.py dsr` |
| `frase_piso` | "acima do piso da CCT" ou "abaixo do piso: precisa ajustar" (cláusula da CCT); nunca abaixo do mínimo do ano (`dp:dp-035`) |
| `frase_escala` | admissão a partir de 16/12/2026: "sem escala 6x1 (EC 141/2026)" (`dp:dp-014`) |
| `beneficios_cct` | cláusulas da CCT do cliente; sem CCT: "a conferir na convenção" |
| `frase_equiparacao` | se houver colega na mesma função com salário diferente: aviso de equiparação (CLT, art. 461) para o cliente decidir |
