# Método de cálculo (Planilha de Precificação V2.0)

Fonte: Manual e Planilha de Precificação V2.0 (Dayane Borges, out/2026). Regra central do manual: "Honorário não é o que o mercado cobra. É o que o seu escritório precisa para pagar quem trabalha, crescer e ainda sobrar lucro."

## Fórmula-mestra

honorário = custo das horas do cliente ÷ (1 − deduções − margem de lucro)

## 1. Custo do escritório (aba Custos)

Pergunte à aluna, numa mensagem:

| Item | Como preencher | Padrão se não souber |
|---|---|---|
| Equipe, uma linha por pessoa, inclusive a sócia | salário ou pró-labore bruto, encargos %, benefícios em R$, se produz (atende cliente) e horas de produção por mês | encargos CLT no Simples 30 a 35%; pró-labore da sócia no Simples 0%; 44 h/semana = 220 h/mês, 40 h/semana = 176 h/mês; para a sócia, só as horas reais de produção |
| Despesas fixas do mês | tudo que se paga todo mês; despesa anual (certificado, anuidade) dividida por 12 | sem padrão: pedir |
| Imposto | alíquota efetiva = último DAS ÷ faturamento do mês | sem padrão: pedir |
| Comissões | só se paga comissão | 0% |
| Inadimplência | histórico do escritório | 3% |
| Reserva | opcional | 0% |
| Tempo produtivo | parte das horas que vira entrega (tira reunião, interrupção, retrabalho) | 75% |

Contas:

- custo da pessoa = salário × (1 + encargos%) + benefícios
- custo total mensal = soma do custo das pessoas + despesas fixas
- horas disponíveis = soma das horas só de quem produz
- horas produtivas = horas disponíveis × tempo produtivo
- **custo hora = custo total mensal ÷ horas produtivas**
- deduções = imposto + comissões + inadimplência + reserva
- ponto de equilíbrio = custo total mensal ÷ (1 − deduções). Se a carteira fatura menos que isso, o escritório paga para trabalhar.

Quem não produz (administrativo, comercial) entra no custo e não entra nas horas.

## 2. Tempo do cliente (aba Parâmetros)

Minutos por mês, por regime. São os padrões de exemplo da planilha: a aluna deve trocar pelos tempos do escritório dela (cronometrar 3 clientes típicos por um mês).

| Departamento | Tarefa | Unidade | Simples | Presumido | Real |
|---|---|---|---|---|---|
| Fiscal | Apuração e guias | por empresa | 60 | 150 | 300 |
| Fiscal | Obrigações acessórias | por empresa | 30 | 120 | 240 |
| Fiscal | Notas emitidas | por nota | 2 | 2 | 3 |
| Fiscal | Notas recebidas | por nota | 2 | 3 | 4 |
| Contábil | Lançamentos | por empresa | 60 | 120 | 240 |
| Contábil | Conciliação bancária | por conta | 30 | 30 | 45 |
| Contábil | Fechamento e obrigações anuais | por empresa | 30 | 60 | 120 |
| DP | Pró-labore | por empresa | 30 | 30 | 30 |
| DP | Folha | por funcionário CLT | 30 | 30 | 30 |
| Gestão | Atendimento | por empresa (sempre entra) | 45 | 60 | 90 |

Honorário mínimo por regime (piso de exemplo da planilha, a aluna define o dela): Simples R$ 450, Presumido R$ 900, Real R$ 1.800.

Fator por atividade, só no Fiscal: Serviços 1,00; Comércio 1,15; Indústria 1,30; Misto 1,20.

Fator de complexidade, em tudo: Baixa 0,90 (organizado, manda tudo no prazo); Normal 1,00; Alta 1,30 (atrasa documento, tem filial, muita exceção).

Departamento que a aluna não atende para aquele cliente não entra (por exemplo, sem funcionário e sem pró-labore = DP não). Sócio não conta como funcionário.

## 3. Preço (aba Precificação)

1. Minutos de cada linha = minutos do regime × quantidade × fator de complexidade (× fator de atividade nas linhas do Fiscal).
2. horas do cliente = soma dos minutos ÷ 60
3. custo das horas = horas do cliente × custo hora
4. **preço calculado = custo das horas ÷ (1 − deduções − margem)**
5. **sugerido = maior entre preço calculado e piso do regime, arredondado para cima de 10 em 10.** Se usou o piso, avise.
6. Adicionais (BPO, relatório gerencial, reunião de resultados, planejamento, controle de ponto): horas do serviço × custo hora ÷ (1 − deduções − margem), arredondado para cima de 10 em 10, sem piso, apresentado separado do honorário.
7. Total da proposta = sugerido + adicionais.
8. Demonstrativo: lucro = receita − receita × deduções − (horas da rotina + adicionais) × custo hora; margem real = lucro ÷ receita; valor da hora vendida = receita ÷ horas.

Se deduções + margem ≥ 90%: não calcule, a margem pedida é impossível.

Padrões de horas da planilha para adicionais (exemplo): BPO financeiro 8 h; relatório gerencial 3 h; reunião de resultados 1,5 h; planejamento tributário 2 h; controle de ponto 1 h.

## Exemplo do manual (fictício)

Custo hora R$ 55,84 (equipe R$ 14.956 + fixas R$ 4.810 = R$ 19.766 ÷ 354 h produtivas). Deduções 9% (imposto 6% + inadimplência 3%). Cliente: Simples, comércio, complexidade normal, 80 notas emitidas, 120 recebidas, 2 contas, 3 funcionários, fiscal, contábil e DP. Margem 25%.

14,64 h × R$ 55,84 = R$ 817,53 → ÷ (1 − 0,09 − 0,25) = R$ 1.238,69 → sugerido R$ 1.240. Relatório gerencial 3 h = R$ 260. Total R$ 1.500. Lucro R$ 379,96 (25,3%). Hora vendida R$ 85,03.

Use este exemplo para conferir se a sua conta bate, nunca como preço de referência.

## Método antigo (planilha V1, aula de 2025)

A primeira planilha usava markup: markup = 1 ÷ (1 − soma dos % de imposto, despesas fixas, variáveis, pessoal e lucro sobre o faturamento) e custo hora = despesa com pessoal ÷ 1.936 h/ano (20 dias × 8,8 h × 11 meses). A V2.0 substituiu esse método porque a V1 contava a mão de obra duas vezes. Se a aluna trouxer números da V1, explique a diferença e refaça pela V2.0.
