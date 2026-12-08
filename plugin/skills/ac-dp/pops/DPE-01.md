---
codigo: DPE-01
titulo: "POP | Raio-X 6x1: classificar a carteira e oferecer a revisão de escala"
departamento: Departamento Pessoal
skill_executora: ac-dp
nivel: E2
onda: 2
fonte_notion: 4255eecff00881709834fcf70f01b546
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "quando a mudança da jornada estiver confirmada na norma vigente e o escritório tiver clientes com empregado registrado (faça ou não o DP deles)"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "carteira de clientes com empregado registrado: empregados, CCT e escala mais comum"
      origem: sistema
      formato: planilha
      obrigatorio: true
      muda_resultado: true
    - documento: "CCT de cada cliente (extrato do Mediador)"
      origem: portal
      formato: pdf
      obrigatorio: true
      muda_resultado: true
    - documento: "dados da folha do cliente (número de empregados) quando a folha é do escritório"
      origem: sistema
      formato: texto
      obrigatorio: false
      muda_resultado: true
  entrevista:
    - "quantos clientes têm empregado registrado e quais fazem a folha conosco?"
    - "qual a CCT de cada um?"
    - "quais têm escala 6x1 ou trabalham aos sábados e domingos?"
    - "qual a data de vigência confirmada na norma?"
  pare_se:
    - "dúvida sobre a norma vigente (EC 141/2026 (jornada de 42h semanais com 2 folgas a partir de 16/12/2026 e 40h a partir de 16/12/2027, conforme o aviso do POP)): conferir o texto oficial antes de falar em prazo"
    - "cliente sem CCT no arquivo"
    - "mensagem com promessa de economia ou data sem fonte"
    - "envio em massa sem o ok da contadora"
    - "qualquer sugestão de reduzir salário ou passar empregado para PJ"
  fontes:
    - id: "dp:dp-014"
      sustenta: "EC 141/2026: 42 horas semanais e 2 repousos a partir de 16/12/2026 e 40 horas a partir de 16/12/2027, sem redução de salário; cláusulas coletivas incompatíveis perdem efeito em 2 meses (art. 3º)"
      vigencia: "promulgada em 16/10/2026"
    - id: "dp:dp-001"
      sustenta: "CLT: jornada de 8 horas por dia (art. 58) e até 2 horas extras por dia, com adicional de no mínimo 50% (art. 59)"
      vigencia: compilada
      observacao: "a base conferiu no texto os arts. 58 e 59; o texto da CLT ainda não reflete a EC 141/2026"
    - id: "dp:dp-081"
      sustenta: "Lei 605/1949: repouso semanal remunerado de 24 horas (art. 1º), a regra de 1 repouso que vale até 15/12/2026"
      vigencia: compilada
      observacao: "artigo não lido no texto oficial pela base"
    - id: "dp:dp-036"
      sustenta: "Mediador do MTE: CCT ou ACT registrada do cliente, com vigência e cláusulas de jornada, compensação e banco de horas"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/calculo_eventos.py"
    dados:
      - "dados/parametros-trabalhistas.json"
    descricao: "horas por semana e repousos de cada escala contra as regras de 16/12/2026 (42h e 2 repousos) e 16/12/2027 (40h): scripts/calculo_eventos.py jornada; o grupo A, B ou C sai dessas respostas"
  meio:
    tipo: modelo
    caminho: "modelos/DPE-01-carteira-raio-x.modelo.md"
  preparo:
    - item: pasta_escritorio
      para: "guardar as entradas e o pacote em Clientes/<cliente>/<AAAA-MM>/DPE-01/"
    - item: cadastro_cliente
      para: "saber quem são os funcionários, o regime e se a folha roda no Domínio"
    - item: dado
      para: "carteira com empregados, CCT e escala mais comum de cada cliente"
      modelo: "modelos/DPE-01-carteira.exemplo.csv"
    - item: dado
      para: "CCT de cada cliente"
      como_obter: "a contadora consulta a CCT ou o ACT do cliente no Mediador do MTE (dp:dp-036) e salva o extrato em PDF na pasta do pacote"
  entrega: "planilha de classificação da carteira (cliente, empregados, escala atual, CCT, resposta do script para 16/12/2026 e 16/12/2027, grupo A, B ou C, prioridade, dado que falta) e as mensagens por grupo, prontas para cada cliente, com o roteiro de ligação. O envio das mensagens só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "planilha da carteira salva e o registro no CRM do Notion de cada cliente avisado, com a data e o grupo"
  reverificar_em: "2026-12-16"
  casos_de_borda:
    - "cliente sem DP conosco"
    - "empregador doméstico"
    - "empresa só com sócio e estagiário"
    - "cliente com várias CCTs"
    - "cliente que já mudou a escala"
    - "cliente com unidades em cidades diferentes"
  caso_teste: "evaluations/casos/DPE-01.md"
  passa_para: "DPE-02 (conversa de venda, proposta e preço)"
  executora: ac-dp
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, fontes, calculo, meio, preparo, entrega, ato_externo, caso_teste]
---

# DPE-01 · POP | Raio-X 6x1: classificar a carteira e oferecer a revisão de escala

> **Atualização de legislação (30/11/2026): revisar antes de 16/12/2026.** A EC 141/2026 (promulgada em 16/10/2026, conferida no Planalto) fixa a jornada em 42h semanais com 2 folgas a partir de 16/12/2026 e em 40h a partir de 16/12/2027. Cláusulas de CCT incompatíveis perdem efeito em 16/12/2026, e não pode haver redução de salário nem de piso. A escala 6x1 deixa de ser permitida: o trabalho passa de "prever a mudança" para "implantar a 5x2 até 16/12". O texto da Day abaixo ainda não foi alterado. Base: `dp:dp-014` (EC 141/2026) no catálogo do DP da base de conhecimento.

> **Como a IA ajuda neste POP:** roda o script de jornada com a escala de cada cliente, classifica a carteira em grupos A, B e C (regra proposta; a Day confirma) e prepara a planilha e a mensagem de cada grupo pelo modelo `modelos/DPE-01-carteira-raio-x.modelo.md`; quem envia é a contadora, cliente a cliente.

## Passo a passo (texto do POP da Day)

> **Objetivo:** preparar o escritório para vender a consultoria de revisão de escala e jornada, descobrir quais clientes com empregados são afetados pela mudança da jornada e avisar primeiro quem mais precisa. É um projeto pago vendido para a própria carteira, com custo de aquisição baixo.

### Informações do processo

- **Processo:** preparação, classificação da carteira e oferta do Raio-X 6x1 (consultoria de revisão de escala/jornada e simulação de custos de pessoal)
- **Departamento:** Departamento Pessoal
- **Tipo · Recorrência:** POP · por demanda (campanha; no kit, dias 1 a 4 do plano de 7 dias)
- **Quando usar:** quando a mudança da jornada estiver confirmada na norma vigente e o escritório tiver clientes com empregado registrado (faça ou não o DP deles)
- **Responsável:** CEO (oferta e mensagens); analista de DP (classificação)
- **Sistemas:** Notion (CRM, Clientes Mensais), simulador do kit no Google Sheets, sistema de folha, espelhos de ponto, convenções coletivas
- **Versão:** 1.0 · nov/2026
- **Fonte:** Kit Raio-X 6x1 Lucrativo: Aula 02 (O kit e a oportunidade); materiais 00 (Comece aqui), 07 (Prospecção ao vivo) e 08 (Resumo técnico da EC 141/2026)

### Campos do Notion

- **Código:** DPE-01
- **Departamento:** Departamento Pessoal
- **Tipo:** POP
- **Recorrência:** Por demanda
- **Assunto:** Novos serviços
- **Cargo responsável:** CEO
- **Com IA:** sim
- **Controle:** A validar
- **Origem:** Método CEO Contábil
- **Módulo do método:** M12 · Esteira de produtos
- **Ordem:** 1
- **Serviço do portfólio:** Raio-X 6x1: revisão de escala e jornada
- **Aula de referência:** Kit Raio-X 6x1 Lucrativo – Aula 02 (O kit e a oportunidade) · Materiais 00 (Comece aqui), 07 (Prospecção ao vivo) e 08 (Resumo técnico)
- **Implantado no escritório:** não

### Orientações de uso

(seção vazia na fonte)
