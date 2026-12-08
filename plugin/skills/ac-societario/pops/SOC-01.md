---
codigo: SOC-01
titulo: "POP | Termo de aprovação do cliente em abertura, alteração e baixa"
departamento: Societário
skill_executora: ac-societario
nivel: E2
onda: 2
fonte_notion: 4255eecf-f008-814e-98ca-ce6aae40518a
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "Depois da reunião com o cliente e antes de redigir a minuta e protocolar qualquer ato; na transferência de contabilidade, quando o contrato social não bate com a operação real"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "ficha do cliente ou ata da reunião com o cliente"
      origem: escritorio
      formato: "cadastro do cliente e ata em md"
      obrigatorio: true
      muda_resultado: true
    - documento: "contrato social vigente e última alteração (alteração e baixa)"
      origem: cliente
      formato: pdf
      obrigatorio: false
      muda_resultado: true
    - documento: "dados dos sócios: nome, CPF, estado civil, regime de bens e endereço"
      origem: cliente
      formato: "documentos pessoais e entrevista"
      obrigatorio: true
      muda_resultado: true
    - documento: "atividades que o cliente quer exercer, descritas por ele"
      origem: cliente
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: "capital social, divisão de quotas e quem administra"
      origem: cliente
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: "endereço da sede"
      origem: cliente
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: "na transferência de contabilidade: cartão CNPJ e relação do que a empresa realmente faz"
      origem: cliente
      formato: "pdf e texto"
      obrigatorio: false
      muda_resultado: true
    - documento: "modelo do termo aprovado pelo CEO com o advogado"
      origem: escritorio
      formato: "modelos/SOC-01-termo-aprovacao.md revisado"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "qual é o ato: abertura, alteração ou baixa?"
    - "o que muda em relação ao contrato atual?"
    - "todas as atividades exercidas de verdade estão na lista?"
    - "quem administra e quem assina?"
    - "na baixa, há dívida, funcionário ou parcelamento aberto?"
  pare_se:
    - "o cliente não confirma atividade, sócio, quotas ou capital"
    - "o contrato social não bate com a operação real (avisar a contadora antes de seguir)"
    - "falta o modelo do termo aprovado pelo CEO"
    - "dado do sócio diferente entre documentos"
    - "mudança depois do aceite (refazer o termo)"
  fontes: []
  fontes_nao_se_aplica: "processo interno do escritório: registra o aceite do cliente sobre os dados do ato antes da minuta; as regras do ato ficam nos POPs SOC-12, SOC-15 e SOC-17"
  calculo:
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: modelo
    caminho: "modelos/SOC-01-termo-aprovacao.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar a ata, o termo de aprovação e o pacote em Clientes/<cliente>/<AAAA-MM>/SOC-01/"
    - item: cadastro_cliente
      para: "na alteração e na baixa, saber CNPJ, regime e sócios do cliente sem perguntar de novo"
      obrigatorio: false
    - item: dado
      para: "ata da reunião com o cliente: pedido, atividades nas palavras dele, capital, quotas, quem administra e sede"
      modelo: "modelos/ata-reuniao-societario.exemplo.md"
    - item: dado
      para: "dados dos sócios: nome, CPF, estado civil, regime de bens e endereço"
      modelo: "modelos/dados-socios.exemplo.csv"
    - item: dado
      para: "contrato social vigente e última alteração, na alteração e na baixa"
      como_obter: "pasta do cliente no escritório ou certidão simplificada pedida pela contadora na Junta Comercial"
      obrigatorio: false
  entrega: "termo de aprovação preenchido com os dados do ato (atividades, sócios e quotas, capital, administração, sede), com quadro contrato atual x operação real quando houver diferença, e mensagem pronta para WhatsApp ou e-mail pedindo o aceite do cliente; o envio só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "termo preenchido e aceite do cliente (resposta ou assinatura) salvos na pasta do cliente e no pacote"
  reverificar_em: null
  casos_de_borda:
    - "cliente aceita só por áudio"
    - "sócio que não responde"
    - "atividade esquecida descoberta depois do protocolo"
    - "contrato social diferente da operação real na transferência de contabilidade"
    - "dado muda depois do aceite"
  caso_teste: "evaluations/casos/SOC-01.md"
  passa_para: "SOC-12 na abertura (consulta de viabilidade e FCN), SOC-15 na alteração e SOC-16 na baixa"
  executora: ac-societario
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes_nao_se_aplica, meio, preparo, entrega, evidencia, casos_de_borda, caso_teste, passa_para]
---

# SOC-01 · POP | Termo de aprovação do cliente em abertura, alteração e baixa

## Passo a passo (texto do POP da Day)

> **Atenção de origem:** este arquivo veio de uma página-cópia de demonstração ("Demo FIO 3 — Central de Processos | POP (cópia)"), não da pasta POP'S SOCIETÁRIO do template da aluna. Seção "Orientações de uso" vazia na fonte. Conferir com a Day antes de usar.

**Código:** SOC-01
**Departamento:** Societário
**Tipo:** POP · **Recorrência:** Por demanda
**Assunto:** Abertura de empresa
**Cargo responsável:** Analista
**Com IA:** sim
**Controle:** A validar
**Origem:** Método CEO Contábil
**Módulo do método:** Desafio Contadora CEO com IA
**Ordem:** 1
**Ações do plano:** Usar o termo de aprovação do cliente em abertura, alteração e baixa
**Aula de referência:** Desafio Contadora CEO com IA, aula ao vivo de 18/07/2026 (operação visível: termo de aprovação; Demo 02 Societário)
**Implantado no escritório:** não

### Objetivo

Registrar o aceite do cliente sobre os dados do ato (atividades, sócios e quotas, capital, administração, sede) antes de abrir, alterar ou baixar a empresa. Isso evita a alteração contratual paga porque uma atividade "foi esquecida" e é mais rápido do que redigir a minuta inteira para depois descobrir que algo mudou.

### Informações do processo

- Processo: termo de aprovação do cliente em abertura, alteração e baixa de empresa
- Departamento: Societário
- Tipo · Recorrência: POP · por demanda (a cada abertura, alteração ou baixa)
- Quando usar: depois da reunião com o cliente e antes de redigir a minuta e protocolar qualquer ato; na transferência de contabilidade, quando o contrato social não bate com a operação real
- Responsável: analista do Societário (monta, envia e registra); profissional habilitado do escritório (decisões técnicas e revisão); CEO (aprova o modelo do termo com o advogado)
- Sistemas: Notion (ficha do cliente em Clientes Mensais; modelo do termo na Central de Processos | POP); WhatsApp ou e-mail para o aceite; IA (agente do Societário) para conferir o termo
- Versão: 1.0 · nov/2026
- Fonte: Desafio Contadora CEO com IA, aula ao vivo de 18/07/2026 (operação visível: termo de aprovação e confronto contrato × realidade; Demo 02, Societário)

### Orientações de uso

(seção vazia na fonte)

**Controle:** A validar
