# FIS-02 · Modelo do pacote de onboarding do cliente MEI

> Meio do POP FIS-02 (executora `ac-entrada-clientes`). A IA preenche os campos
> `{{...}}` com os dados abaixo; o que não tiver origem fica como
> `[conferir com a contadora]`. Regra de limite, nota ou gratuidade só entra
> conferida (`references/legislacao-vigente.md`). Nada vai ao cliente sem o ok da
> contadora.

## De onde vem cada campo

| Campo | Origem |
|---|---|
| `{{cliente_nome}}`, `{{cnpj}}`, `{{atividade}}`, `{{municipio}}` | cadastro do cliente (`cliente.json`) |
| `{{pacote}}`, `{{mensalidade}}`, `{{dia_vencimento}}` | proposta aceita (FIS-01) |
| `{{faturamento_ano}}`, `{{pct_limite}}`, `{{falta_limite}}`, `{{status_limite}}` | `scripts/limite_mei.py` com o faturamento informado no diagnóstico |
| `{{recebe_no_cpf}}`, `{{tipo_emissao}}`, `{{empregados}}`, `{{pendencias}}` | conversa de diagnóstico |
| `{{escritorio}}`, `{{dias_atendimento}}`, `{{horario}}` | dados do escritório |

## 1. Resumo do contrato (para a minuta do escritório)

- Cliente: {{cliente_nome}} · CNPJ {{cnpj}} · {{atividade}} · {{municipio}}
- Pacote: {{pacote}} · mensalidade {{mensalidade}} · vencimento todo dia {{dia_vencimento}}
- Incluído: controle do faturamento e do limite (dia 5), lembrete do DAS (dia 15), resumo de 4 linhas (dia 25), declaração anual, aviso quando a regra muda.
- Extras (cobrados à parte): migração para ME, regularização de dívidas, folha de empregado.
- Tarefas do cliente: mandar o faturamento até o dia 5, pagar o DAS, guardar o comprovante, avisar antes de cancelar ou substituir nota.
- Aviso de saída: 30 dias.

## 2. Registro do cliente

| Pacote | Vencimento | % do limite | Pendências |
|---|---|---|---|
| {{pacote}} | dia {{dia_vencimento}} | {{pct_limite}}% ({{status_limite}}) | {{pendencias}} |

## 3. Diagnóstico inicial

- Faturamento no ano: {{faturamento_ano}} ({{pct_limite}}% do limite; faltam {{falta_limite}})
- Recebe no CPF: {{recebe_no_cpf}}
- Emissão de nota: {{tipo_emissao}}
- Empregados: {{empregados}}
- Pendências encontradas: {{pendencias}}
- Alerta: se `{{status_limite}}` for `atencao` ou `acima_do_limite`, a contadora decide antes de seguir.

## 4. Boas-vindas (WhatsApp)

> Oi, {{cliente_nome}}! Seja bem-vindo(a) ao acompanhamento do {{escritorio}}. Todo dia 5 eu te peço o faturamento do mês; no dia 15 eu te lembro do DAS, com o passo a passo; no dia 25 eu te mando um resumo de 4 linhas. Atendo pelo WhatsApp de {{dias_atendimento}}, das {{horario}}. Nesta semana faço o seu diagnóstico e te conto o que encontrei.

## Pare se

- faltar a proposta aceita ou a primeira mensalidade
- o faturamento já passou do limite (outro serviço)
- o contrato precisar de regra que a contadora não conferiu
