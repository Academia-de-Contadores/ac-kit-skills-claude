# Modelo SOC-20 · Apresentação de onboarding do cliente

> As sete seções são as do POP da Day (apresentação em slides ou PDF, com a
> identidade visual do escritório). Cada `{{campo}}` vem do cadastro do cliente
> (`cliente.json`), da contadora ou do escritório; a tabela no fim diz de onde.
> Os vencimentos só entram depois de conferidos na fonte (ver "Conferências").
> O nome do escritório nunca vem do exemplo da Day.

---

## Slide 1 · Sejam bem-vindos!

{{nome_escritorio}} está muito feliz de ter a **{{razao_social}}** com a gente
nessa jornada, {{nome_contato}}!

## Slide 2 · Primeiro passo agora que sua empresa está aberta

- Abrir uma conta bancária pessoa jurídica. {{situacao_conta_pj}}

## Slide 3 · O que eu preciso enviar para {{nome_escritorio}}?

- Extrato bancário da conta PJ.

**Nos envie:**

- relação das despesas da empresa;
- notas fiscais e recibos das despesas da empresa.

## Slide 4 · O que é pró-labore?

- É o salário do(a) dono(a) da empresa.
- Nossa recomendação é tirar pelo menos um salário mínimo. {{pro_labore_combinado}}
- INSS do pró-labore: vencimento no dia {{dia_vencimento_inss}} do mês seguinte.
- E a retirada de lucros? Lucro não é pró-labore: só sai com a contabilidade
  em dia e a distribuição aprovada pelos sócios. Desde 2026, acima de
  R$ 50 mil por mês para o mesmo sócio, a empresa retém 10% de imposto de
  renda, e quem recebe mais de R$ 600 mil no ano pode ter imposto mínimo na
  declaração. Fale com a gente antes de retirar.

## Slide 5 · Como vou pagar meus impostos?

- Base: faturamento bruto do mês.
- Regime: {{regime}}. Vencimento da guia: dia {{dia_vencimento_guia}} do mês seguinte.

## Slide 6 · Como vai ser a nossa comunicação

- Grupo no WhatsApp para tirar dúvidas: {{grupo_whatsapp}}.
- Guias dos impostos enviadas por {{canal_guias}}.
- Declarações sempre no portal do cliente.
- Responsável no escritório: {{responsavel_escritorio}}.

## Slide 7 · Agradecemos pela atenção!

Esperamos que esta apresentação ajude nos primeiros passos. Ficamos à
disposição para comentários e perguntas.

---

## De onde vem cada campo

| Campo | De onde vem |
|---|---|
| `nome_escritorio` | cadastro do escritório (nunca o nome que aparece no exemplo do POP) |
| `razao_social`, `nome_contato` | `cliente.razao_social`, `cliente.contato.nome` |
| `situacao_conta_pj` | entrevista ("o cliente já abriu a conta PJ?"); se já abriu, trocar por "Conta PJ aberta. Ótimo!" |
| `pro_labore_combinado` | contadora (valor e data combinados); sem pró-labore, tirar a frase |
| `dia_vencimento_inss` | DARF da DCTFWeb: dia 20 (`dp:dp-031`), conferido antes de cada uso |
| `regime` | `cliente.regime`, definido pela contadora |
| `dia_vencimento_guia` | Simples Nacional: DAS no dia 20 do mês seguinte (Resolução CGSN 140/2018, `fiscal:FIS-KB-002`); outro regime: a contadora informa, por tributo |
| `grupo_whatsapp` | grupo já criado (entrada do POP) |
| `canal_guias` | entrevista ("e-mail ou aplicativo?") |
| `responsavel_escritorio` | escritório |

## Lâmina opcional das aulas (ainda não validada pela Day)

`references/aulas/SOC-20.md` sugere uma lâmina com as seis etapas do trabalho
do escritório (onboarding, briefing fiscal, planejamento, coleta do mês, envio
das declarações, suporte). Só entra se a contadora pedir, dizendo que vem das
aulas.

## Conferências antes de mandar para a contadora

- regime definido pela contadora; cliente MEI: usar o SOC-22, não este modelo;
- vencimento de cada guia conferido na fonte da tabela acima no dia do uso; dia diferente do slide: parar;
- feriado ou fim de semana no dia 20: avisar a contadora (a regra de antecipação ou prorrogação não está nesta skill);
- pró-labore abaixo de um salário mínimo: avisar a contadora (recomendação do escritório);
- frase de retirada de lucros (slide 4): Lei 15.270/2025, retenção de 10% acima
  de R$ 50 mil por mês por sócio (Lei 9.250, art. 6º-A) e tributação mínima
  acima de R$ 600 mil no ano (art. 16-A), `comum:dp-013`; o valor de cada
  cliente vem da contadora, nunca de conta feita no texto;
- nome do escritório e identidade visual do escritório, não do exemplo.

## Mensagem de boas-vindas

```
Olá, {{nome_contato}}! Seja bem-vindo(a)! Preparamos uma apresentação curta com
os primeiros passos da {{razao_social}}: conta PJ, o que nos enviar, pró-labore,
impostos e como vamos conversar. Qualquer dúvida, é só chamar no grupo.
```
