---
codigo: SOC-10
titulo: "Checklist | Documentos para abertura de empresa"
departamento: Societário
skill_executora: ac-societario
nivel: E1
onda: 2
fonte_notion: 26b5eecf-f008-83da-b8c0-01fcddc3bcc5
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "Ao pedir ao cliente os documentos e as informações para abrir a empresa"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "ficha da abertura em JSON (modelo em modelos/ficha-abertura.exemplo.json)"
      origem: escritorio
      formato: json
      obrigatorio: true
      muda_resultado: true
    - documento: "foto ou PDF da CNH ou RG de cada sócio, frente e verso"
      origem: cliente
      formato: "pdf ou imagem"
      obrigatorio: true
      muda_resultado: false
    - documento: CPF
      origem: cliente
      formato: "pdf ou imagem (pode ser a CNH)"
      obrigatorio: true
      muda_resultado: false
    - documento: "endereço completo com complemento"
      origem: cliente
      formato: texto
      obrigatorio: true
      muda_resultado: false
    - documento: "inscrição imobiliária ou indicação fiscal do endereço (carnê do IPTU)"
      origem: cliente
      formato: "pdf ou imagem"
      obrigatorio: true
      muda_resultado: false
    - documento: "cidade de nascimento"
      origem: cliente
      formato: texto
      obrigatorio: true
      muda_resultado: false
    - documento: "estado civil e, se casado, CPF do cônjuge e regime de bens"
      origem: cliente
      formato: "texto e certidão de casamento"
      obrigatorio: true
      muda_resultado: false
    - documento: "profissão"
      origem: cliente
      formato: texto
      obrigatorio: true
      muda_resultado: false
    - documento: "nome da empresa (duas ou três opções para a viabilidade)"
      origem: cliente
      formato: texto
      obrigatorio: true
      muda_resultado: false
    - documento: "capital social pretendido"
      origem: cliente
      formato: texto
      obrigatorio: true
      muda_resultado: false
    - documento: "atividades que a empresa vai exercer"
      origem: cliente
      formato: texto
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "quantos sócios e quem vai administrar?"
    - "o que a empresa vai fazer e onde (local fixo, casa, online)?"
    - "o endereço é próprio, alugado ou residência?"
  pare_se:
    - "documento ilegível ou vencido"
    - "nome ou CPF diferente entre documentos"
    - "sócio estrangeiro, menor de idade ou pessoa jurídica (tratar com a contadora)"
    - "endereço sem indicação fiscal quando o município exige"
    - "cliente não sabe dizer a atividade (a escolha de CNAE é da contadora)"
    - "sócios casados entre si em comunhão universal ou separação obrigatória (Código Civil, art. 977)"
  fontes:
    - id: "societario:FED-15"
      sustenta: "qualificação dos sócios no preâmbulo (Cap. II, Seção I, item 3, I), capacidade e impedimentos (itens 3.1 a 3.3) e cláusulas obrigatórias (item 4)"
    - id: "comum:FED-01"
      sustenta: "Código Civil: elementos do contrato (art. 997) e cônjuges sócios (art. 977)"
    - id: "societario:FED-14"
      sustenta: "IN DREI 81/2020: registro; as regras de formação do nome empresarial estão na IN DREI/MEMP 1/2025 (societario:FED-60)"
    - id: "societario:FED-60"
      sustenta: "IN DREI/MEMP 1/2025: regras atuais do nome empresarial (revogou os arts. 18 a 26 da IN DREI 81/2020)"
      vigencia: "05/01/2025, DOU 08/01/2025"
    - id: "comum:RFB-17"
      sustenta: "CNAE-Subclasses 2.3: atividades que a contadora escolhe a partir da descrição do cliente"
    - id: "societario:PR-03"
      sustenta: "JUCEPAR, RP 01/2023: documento natodigital e assinatura eletrônica"
    - id: "societario:PR-07"
      sustenta: "Empresa Fácil: formas de assinatura aceitas (gov.br prata ou ouro, A1, A3, nuvem)"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/montar_abertura.py"
    dados:
      - "modelos/ficha-abertura.exemplo.json"
      - "dados/fontes-abertura.json"
    descricao: "montar_abertura.py --pop SOC-10 lê a ficha e devolve o checklist recebido ou faltando, as perguntas da entrevista e a mensagem ao cliente; confere CPF, idade, estado civil, assinatura e soma das quotas"
  meio:
    tipo: script
    caminho: "scripts/montar_abertura.py"
  preparo:
    - item: pasta_escritorio
      para: "guardar a ficha, os documentos dos sócios, o dossiê e o pacote em Clientes/<cliente>/<AAAA-MM>/SOC-10/"
    - item: dado
      para: "ficha da abertura em JSON com empresa, endereço, sócios, quotas e respostas da viabilidade"
      modelo: "modelos/ficha-abertura.exemplo.json"
    - item: dado
      para: "documentos de cada sócio (CNH ou RG frente e verso, CPF) e o carnê do IPTU com a indicação fiscal do endereço"
      como_obter: "o cliente manda foto ou PDF pelo canal do escritório; a contadora salva na pasta do cliente"
  entrega: "checklist executado, item por item, marcado como recebido ou faltando com o arquivo de origem, mais mensagem pronta ao cliente pedindo só o que falta; gerado por scripts/montar_abertura.py --pop SOC-10 (dossie-abertura.md, mensagem-cliente.md, abertura.json e entrega.md); o envio só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "checklist salvo na pasta do cliente com os documentos recebidos e registro no Notion"
    - "entrega.md do pacote com o sha256 da ficha, conferido por scripts/pacote_entrega.py validar"
  reverificar_em: null
  casos_de_borda:
    - "sócio casado em comunhão de bens"
    - "sócio estrangeiro (RNM no lugar do RG)"
    - "sócio menor de idade"
    - "sócia pessoa jurídica"
    - "endereço em coworking, condomínio ou residência"
  caso_teste: "evaluations/abertura-ltda-pr/caso-1-baixo-risco-curitiba/ficha.json"
  passa_para: "SOC-11 (termo de aprovação) e depois SOC-12 (abertura no Paraná)"
  executora: ac-societario
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, evidencia, casos_de_borda, passa_para]
---

# SOC-10 · Checklist | Documentos para abertura de empresa

## Passo a passo (texto do POP da Day)

> **Objetivo:** listar os documentos e as informações que o cliente precisa enviar para a abertura da empresa.

**Processo:** Documentos necessários para abertura de empresa
**Departamento:** Legalização
**Tipo:** Checklist · **Recorrência:** Entrada de cliente
**Quando usar:** ao pedir ao cliente os documentos e as informações para abrir a empresa
**Sistemas e portais:** não se aplica
**Fonte:** DOC - CHECKLIST DE DOCUMENTOS NECESSÁRIOS PARA ABERTURA DE EMPRESA.docx · Contabilidade Estruturada, Aula 16 (Legalização e mapeamento)

---

### 1. Documentos necessários

- [ ] CNH ou carteira de identidade, frente e verso
- [ ] CPF
- [ ] Endereço completo, com complemento, caso tenha
- [ ] Inscrição imobiliária ou indicação fiscal do endereço (disponível no carnê do IPTU)
- [ ] Cidade de nascimento
- [ ] Estado civil (se for casado, CPF do cônjuge e qual o regime de bens)
- [ ] Profissão

---

### 2. Para a empresa

- [ ] Nome da empresa
- [ ] Capital social da empresa
  - Capital social é o valor inicial investido na empresa; geralmente colocamos 10 mil. Para a Receita Federal, é o valor inicial de caixa da empresa.
- [ ] Atividades realizadas

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · Aula 16 (Legalização e mapeamento)
