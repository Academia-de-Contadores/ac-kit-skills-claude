# Modelo SOC-01 · Termo de aprovação do cliente (abertura, alteração ou baixa)

> **Rascunho do escritório.** O texto final do termo é o aprovado pelo CEO com o
> advogado (ficha do SOC-01: sem esse modelo aprovado, pare). Este arquivo mostra
> os campos e de onde vem cada um. Os blocos entre `[[ ]]` só entram quando o
> ato pede.

---

**TERMO DE APROVAÇÃO DOS DADOS DO ATO · {{tipo_ato}}**

Empresa: **{{razao_social}}** {{cnpj_ou_em_abertura}}
Data da reunião: {{data_reuniao}} · Responsável no escritório: {{responsavel_escritorio}}

Confirmo que os dados abaixo estão corretos e autorizo o escritório a preparar
{{documento_que_sera_preparado}} com base neles. Qualquer mudança depois deste
aceite exige um termo novo.

**1. Atividades que a empresa exerce (descritas pelo cliente)**

{{atividades_descritas_pelo_cliente}}

**2. Sócios e quotas**

| Sócio | CPF | Estado civil e regime de bens | Quotas | % | Administra? |
|---|---|---|---:|---:|---|
| {{socio_nome}} | {{socio_cpf}} | {{socio_estado_civil_regime}} | {{socio_quotas}} | {{socio_percentual}} | {{socio_administra}} |

**3. Capital social:** {{capital_social}} · forma e prazo de integralização: {{integralizacao}}

**4. Administração:** {{forma_administracao}}

**5. Sede:** {{endereco_sede}}

[[ **6. O que muda em relação ao contrato atual** (alteração)

| Item | Contrato atual | Como fica |
|---|---|---|
| {{item_alterado}} | {{valor_atual}} | {{valor_novo}} | ]]

[[ **6. Contrato atual x operação real** (transferência de contabilidade)

| Item | No contrato ou no cartão CNPJ | O que a empresa faz de verdade |
|---|---|---|
| {{item_divergente}} | {{valor_contrato}} | {{valor_real}} | ]]

[[ **6. Baixa:** dívidas, funcionários e parcelamentos em aberto informados pelo cliente: {{pendencias_baixa}} ]]

Aceite: {{forma_aceite}} em {{data_aceite}} por {{nome_quem_aceitou}}.

---

## De onde vem cada campo

| Campo | De onde vem |
|---|---|
| `tipo_ato` | entrevista ("qual é o ato: abertura, alteração ou baixa?") |
| `razao_social`, `cnpj_ou_em_abertura` | cadastro do cliente (`cliente.json`) ou nomes da viabilidade na abertura |
| `data_reuniao`, `responsavel_escritorio` | ata da reunião |
| `documento_que_sera_preparado` | conforme o ato: minuta do contrato social (SOC-12), alteração contratual (SOC-15) ou distrato (SOC-17) |
| `atividades_descritas_pelo_cliente` | entrada "atividades que o cliente quer exercer", com as palavras dele (os CNAEs quem escolhe é a contadora, depois) |
| `socio_*` | documentos dos sócios e entrevista; uma linha por sócio |
| `capital_social`, `integralizacao` | entrada "capital social, divisão de quotas e quem administra" |
| `forma_administracao` | idem (isoladamente, conjuntamente ou os dois) |
| `endereco_sede` | entrada "endereço da sede" |
| `item_alterado`, `valor_atual`, `valor_novo` | contrato social vigente e entrevista |
| `item_divergente`, `valor_contrato`, `valor_real` | cartão CNPJ e relação do que a empresa faz |
| `pendencias_baixa` | entrevista ("há dívida, funcionário ou parcelamento aberto?") |
| `forma_aceite`, `data_aceite`, `nome_quem_aceitou` | resposta do cliente (WhatsApp, e-mail ou assinatura), registrada depois |

## Conferências da IA antes de mandar para a contadora

- quotas somam 100% e o valor bate com o capital;
- CPF e nome de cada sócio iguais em todos os documentos;
- cada atividade descrita pelo cliente aparece no termo (nada "esquecido");
- na alteração, todo item do contrato atual que muda aparece no quadro 6;
- campo sem dado: o termo não vai, a linha volta como pergunta ao cliente.

## Mensagem para o aceite (WhatsApp ou e-mail)

```
Olá, {{nome_contato}}! Segue o resumo do que combinamos para {{tipo_ato_frase}}
da {{razao_social}}. Confira com calma, principalmente as atividades, os sócios
e o capital. Se estiver tudo certo, responda "aprovado" ou assine o termo.
Se algo mudar depois do seu aceite, a gente faz um termo novo antes de seguir.
```
