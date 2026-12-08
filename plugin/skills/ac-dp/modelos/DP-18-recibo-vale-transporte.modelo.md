# Modelo DP-18: recibo de vale-transporte

> Modelo do recibo que o Domínio emite (Relatórios → Vale Transporte →
> Recibos), com os campos que o print do POP mostra. Os trechos cortados no
> print continuam [A VALIDAR] até a Day mandar o recibo inteiro. Os valores vêm
> de `scripts/calculo_eventos.py vale-transporte`.

**CNPJ:** {{cnpj}}
**Empregado(a):** {{nome}}
**CTPS:** {{ctps_numero}} / {{ctps_serie}} - {{ctps_uf}}

Recebi do empregador acima os Vales-Transporte [A VALIDAR: trecho cortado no
print] {{periodo_inicio}} até {{periodo_fim}}, e autorizo o empregador [A
VALIDAR: trecho cortado no print] até o limite de {{percentual_desconto}}% de
meu salário.

| TIPO | QUANTIDADE |
| --- | --- |
| {{tipo_vale}} | {{quantidade_vales}} |

## De onde vem cada campo

| Campo | Origem |
|---|---|
| `cnpj`, `nome`, `ctps_*` | cadastro do funcionário no Domínio |
| `periodo_inicio`, `periodo_fim` | primeiro e último dia da competência |
| `percentual_desconto` | `dados/parametros-trabalhistas.json` → vale_transporte (6%, Lei 7.418, art. 4º, parágrafo único) |
| `tipo_vale` | itinerário cadastrado (Processos → Vale Transporte → Quantidade de Vales) |
| `quantidade_vales` | `calculo_eventos.py vale-transporte` → `vales` (vales por dia x dias úteis) |

Conferência que acompanha o recibo (não vai impressa): custo do mês, teto de
6% do salário básico, desconto do empregado e parte da empresa, todos da saída
do script.
