# Modelo DP-06: orientação ao cliente sobre o tipo de contrato

> Meio do POP DP-06 (nível E0). A IA preenche com as respostas da entrevista
> e com as regras do passo a passo da Day (seções 1 a 4). Subordinação,
> horário fixo e pessoalidade com pedido de "autônomo": pare e chame a
> contadora antes de responder. O envio só com o ok dela.

## Orientação (mensagem pronta)

Oi, {{contato}}! Sobre a contratação de {{funcao}}:

**Modalidade recomendada:** {{modalidade}}.
**Por quê:** {{motivo}}.
**Risco de vínculo de emprego:** {{risco}}.
**Documentos para começar:** {{documentos}}.
**Próximo passo:** {{proximo_pop}}.

{{bloco_autonomo}}

## Quadro do caso (risco de vínculo)

| Pergunta | Resposta do cliente | O que indica |
|---|---|---|
| Quem define o horário e como o trabalho é feito? | {{quem_define}} | a empresa define: subordinação, sinal de vínculo |
| Precisa vir todos os dias ou ter exclusividade? | {{habitualidade}} | todo dia e só para a empresa: sinal de vínculo |
| Pode mandar outra pessoa no lugar? | {{pessoalidade}} | não pode: pessoalidade, sinal de vínculo |
| Como é pago? | {{pagamento}} | valor fixo mensal: sinal de vínculo |
| Por quanto tempo e por quê? | {{prazo_motivo}} | substituir pessoal permanente não justifica prazo determinado |

## Regras que a IA confere (passo a passo da Day)

- Prazo determinado: até 2 anos, prorrogação uma vez; experiência até 90 dias. Não serve
  para substituir pessoal regular e permanente. Rescisão antes do prazo: indenizações dos
  arts. 479 e 480 da CLT.
- Intermitente: contrato escrito com local, turnos, forma de convocação (com 3 dias de
  antecedência) e de resposta (1 dia útil).
- Autônomo: sem subordinação. Havendo subordinação, é empregado, com todos os direitos, e
  a empresa fica sujeita à multa do art. 47 da CLT por empregado sem registro.
- Estágio e aprendiz têm regra própria (DP-08); contrato com MEI, DP-07.

## Bloco para autônomo ou MEI (`bloco_autonomo`)

Para não virar vínculo, evite: definir horário fixo, dar ordens como a um empregado, exigir
exclusividade e pagar valor fixo mensal sem contrato de prestação de serviços. Formalize
com contrato (DP-07) e pague contra nota fiscal.

## De onde vem cada campo

| Campo | Origem |
|---|---|
| `funcao`, `quem_define`, `habitualidade`, `pessoalidade`, `pagamento`, `prazo_motivo` | entrevista com o cliente (modelo de dados da contratação) |
| `modalidade`, `motivo`, `risco` | IA, pelas regras acima; a contadora confere |
| `documentos`, `proximo_pop` | DP-01 e DP-02 (CLT), DP-07 (MEI) ou DP-08 (estágio) |
