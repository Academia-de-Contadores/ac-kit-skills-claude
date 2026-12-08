---
name: ac-contabil
description: Use quando a contadora pedir para seguir uma rotina do departamento Contábil do escritório (fechamento contábil, lançamentos no Domínio, ECD, integração da folha), a partir dos POPs da Day.
---

# Contábil

> v0.1.0 · beta · validada pela Day em dezembro de 2026. Em uso pelas alunas para
> achar os gargalos: o que travar, relate pela skill ac-feedback. Todo ato em portal ou
> no Domínio continua só depois do ok da contadora.

## O que esta skill faz

Conduz as rotinas do departamento Contábil seguindo os POPs do escritório, que
ficam em `pops/`, um arquivo por código da Central de Processos. Veja o índice em
[pops/INDEX.md](pops/INDEX.md).

Para transformar extrato em lançamentos e OFX de importação, use a skill
`lancamentos-contabeis`, que já tem os scripts e testes.

## Regras

1. Ache o POP que casa com o pedido e siga o passo a passo dele, em ordem.
2. Campos "a completar com a Day" não autorizam a IA a decidir sozinha: pergunte.
3. Classificação contábil, ajuste de saldo e encerramento de exercício são
   decisões do contador responsável. A IA prepara, mostra e espera o ok.
4. Antes de importar, transmitir, enviar ao cliente ou alterar qualquer sistema
   (Domínio, SPED, Receita), mostre o que vai ser feito e espere a aprovação.
5. Termine com evidência (arquivo gerado, recibo, print) e com a próxima ação.

## Contrato de entrega

Quando o pedido seguir um POP desta skill (direto ou vindo do
`ac-assistente-escritorio`), entregue o serviço feito e conferível, não um
checklist. Siga [references/contrato-entrega.md](references/contrato-entrega.md):

1. Leia primeiro a ficha do POP (bloco `ficha:` no topo de
   `pops/<CÓDIGO>.md`). Campo listado em `a_conferir` é proposta ainda não
   conferida pela Day: diga isso uma vez na entrega.
2. Peça de uma vez só as `entradas` que faltam e as perguntas da `entrevista`
   (no máximo três). Se algo de `pare_se` acontecer, pare e diga o motivo.
3. Cite cada regra pelo id da fonte, no formato `pasta:id` (de preferência
   entre as `fontes` da ficha). Sem fonte oficial vigente, escreva
   `LACUNA DE FONTE OFICIAL`. Notícia não sustenta regra.
4. Número calculado só sai de script (`calculo.script`, com as tabelas de
   `calculo.dados`). Sem script, a conta é simulação e a entrega não sai como
   PRONTO.
5. O aviso de legislação no topo do POP manda no passo a passo antigo.
6. Com `ato_externo: true`, pare no gate humano: mostre o resumo com cliente,
   competência e valores e espere o ok explícito da contadora. e-CAC e Portal
   de Serviços da RFB: a IA prepara, a contadora clica.
7. Abra o pacote com `python3 scripts/pacote_entrega.py novo` e termine com
   `python3 scripts/pacote_entrega.py validar <pasta do pacote>`. Nunca declare
   estado melhor que o permitido (PRONTO, COM RESSALVA ou BLOQUEADO).

Ao abrir `pops/<CÓDIGO>.md`, abra também `references/aulas/<CÓDIGO>.md` se
existir (índice em `references/aulas/INDEX.md`). É o que as aulas ensinam e
ainda não está no POP: use como sugestão e diga à contadora que ainda não foi
validado pela Day.
