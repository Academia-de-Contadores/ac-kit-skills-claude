---
codigo: SOC-20
titulo: "Apresentação | Onboarding do cliente"
departamento: Societário
skill_executora: ac-entrada-clientes
nivel: E0
onda: 1
fonte_notion: e885eecf-f008-83a4-bfdc-01981ba06901
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "No onboarding do cliente que acabou de abrir a empresa, para explicar os primeiros passos"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: [simples, presumido, real]
    condicoes: []
  entradas:
    - documento: "nome do cliente e da empresa"
      origem: escritorio
      formato: "cadastro do cliente (cliente.json)"
      obrigatorio: true
      muda_resultado: false
    - documento: "regime e forma de recolhimento definidos pela contadora"
      origem: contadora
      formato: cliente.regime
      obrigatorio: true
      muda_resultado: true
    - documento: "valor e data do pró-labore combinados"
      origem: contadora
      formato: texto
      obrigatorio: false
      muda_resultado: true
    - documento: "dia de vencimento das guias na competência (conferir)"
      origem: contadora
      formato: "conferido na fonte da ficha"
      obrigatorio: true
      muda_resultado: true
    - documento: "contato do responsável no escritório"
      origem: escritorio
      formato: texto
      obrigatorio: true
      muda_resultado: false
    - documento: "grupo de WhatsApp já criado"
      origem: escritorio
      formato: "link ou nome do grupo"
      obrigatorio: true
      muda_resultado: false
    - documento: "modelo da apresentação com a identidade do escritório"
      origem: escritorio
      formato: "modelos/SOC-20-apresentacao-onboarding.md e slides do escritório"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "o cliente já abriu a conta PJ?"
    - "vai ter pró-labore e de quanto?"
    - "os sócios pretendem retirar lucros e quanto por mês, mais ou menos?"
    - "tem funcionários?"
    - "como prefere receber as guias, por e-mail ou pelo aplicativo?"
  pare_se:
    - "regime ainda não definido"
    - "vencimento das guias diferente do que está no slide"
    - "empresa não foi aberta ainda"
    - "cliente MEI (usar SOC-22)"
    - "pró-labore abaixo de um salário mínimo sem a contadora saber (recomendação do escritório)"
  fontes:
    - id: "fiscal:FIS-KB-002"
      sustenta: "Resolução CGSN 140/2018: DAS do Simples Nacional vence no dia 20 do mês seguinte ao da receita (slide de impostos)"
      vigencia: "multivigente, histórico até a Res. CGSN 198 de 16/11/2026"
    - id: "dp:dp-031"
      sustenta: "DCTFWeb: DARF até o dia 20 (INSS do pró-labore no slide de pró-labore)"
      vigencia: "guia rápido sem data; conferir contra a IN RFB 2.237/2024"
      observacao: "CC BY-ND: citado por id e link"
    - id: "comum:dp-013"
      sustenta: "Lei 15.270/2025: retenção de 10% sobre lucros acima de R$ 50 mil por mês por sócio pessoa física (Lei 9.250, art. 6º-A) e tributação mínima de quem recebe mais de R$ 600 mil no ano (art. 16-A), frase de retirada de lucros no slide de pró-labore do modelo"
      vigencia: "vigente desde 01/01/2026"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: modelo
    caminho: "modelos/SOC-20-apresentacao-onboarding.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar a apresentação preenchida e o pacote em Clientes/<cliente>/<AAAA-MM>/SOC-20/"
    - item: cadastro_cliente
      para: "saber nome do cliente, empresa, regime e contato"
    - item: dado
      para: "regime, pró-labore, vencimentos conferidos, grupo de WhatsApp e responsável no escritório"
      modelo: "modelos/onboarding-dados.exemplo.md"
  entrega: "apresentação de onboarding adaptada ao cliente, com as sete seções preenchidas (boas-vindas, conta PJ, o que enviar, pró-labore, impostos, comunicação, encerramento), vencimentos conferidos na fonte e mensagem de boas-vindas pronta; o envio só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "apresentação preenchida salva na pasta do cliente e no pacote, com o registro do envio"
  reverificar_em: "2027-05-31"
  casos_de_borda:
    - "cliente sem pró-labore"
    - "cliente com funcionários"
    - "cliente MEI"
    - "cliente que ainda não abriu conta PJ"
    - "empresa que não usa Simples"
  caso_teste: "evaluations/casos/SOC-20.md"
  passa_para: "SOC-23 (fluxo de entrada) ou SOC-22 (MEI) e, depois, a rotina mensal de documentos na ac-coleta-documentos"
  executora: ac-entrada-clientes
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, pare_se, fontes, meio, preparo, entrega, evidencia, reverificar_em, caso_teste]
---

# SOC-20 · Apresentação | Onboarding do cliente

## Passo a passo (texto do POP da Day)

> **Objetivo:** dar as boas-vindas ao cliente e ajudá-lo nos primeiros passos depois da abertura da empresa: conta PJ, o que enviar ao escritório, pró-labore, impostos e comunicação.

**Processo:** Apresentação de onboarding do cliente
**Departamento:** Legalização e Gestão
**Tipo:** Apresentação · **Recorrência:** Entrada de cliente
**Quando usar:** no onboarding do cliente que acabou de abrir a empresa, para explicar os primeiros passos
**Sistemas e portais:** WhatsApp (grupo para dúvidas), e-mail (guias dos impostos) e portal do cliente (declarações)
**Fonte:** PDF - APRESENTAÇÃO DE ONBOARDING.pdf · Contabilidade Estruturada, Aula 16 (Legalização e mapeamento)

---

### 1. Sejam bem-vindos!

Nós estamos muito felizes de ter vocês conosco junto nessa jornada!

---

### 2. Primeiro passo agora que sua empresa está aberta

- Abrir uma conta bancária pessoa jurídica.

---

### 3. O que eu preciso enviar para a Soluconte?

- Extrato bancário da conta PJ

**Nos envie:**

- Relação das despesas da empresa
- Notas fiscais e recibos das despesas da empresa

---

### 4. O que é pró-labore?

- É o salário do(a) dono(a) da empresa.
- Nossa recomendação é tirar pelo menos um salário mínimo.
- INSS: vencimento sempre dia 20 do mês subsequente.

---

### 5. Como vou pagar meus impostos?

- Faturamento bruto
- Vencimento do Simples será sempre no dia 20.

O slide só traz esses dois pontos; a imagem ao lado é ilustrativa.

---

### 6. Como acontecerá a comunicação com a Soluconte

- Grupo no WhatsApp para tirar dúvidas

**Funciona assim:**

- Guias dos impostos enviadas por e-mail
- Declarações estarão sempre no portal do cliente.

---

### 7. Agradecemos pela atenção!

Esperamos que essa apresentação tenha ajudado vocês nos seus primeiros passos dentro da nossa empresa. Agora ficamos disponíveis para quaisquer comentários e perguntas.

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · dados reais tarjados no PDF (empresa num print e foto da equipe) · PDF comprimido de 8,5 MB para 1,9 MB e conferido slide a slide em 27/10/2026 · Aula 16 (Legalização e mapeamento)
