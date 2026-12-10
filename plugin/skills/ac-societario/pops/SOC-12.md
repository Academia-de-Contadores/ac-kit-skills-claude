---
codigo: SOC-12
titulo: "POP | Abertura de empresa no Paraná"
departamento: Societário
skill_executora: ac-portais-governo
nivel: E3
onda: 3
fonte_notion: b015eecf-f008-82a0-bcf8-01349ca1667b
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "A cada abertura de empresa de cliente no Paraná"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "termo de aprovação SOC-11 com o aceite do cliente"
      origem: escritorio
      formato: pdf
      obrigatorio: true
      muda_resultado: false
    - documento: "ficha da abertura em JSON (modelo em modelos/ficha-abertura.exemplo.json)"
      origem: escritorio
      formato: json
      obrigatorio: true
      muda_resultado: true
    - documento: "documentos dos sócios (SOC-10)"
      origem: cliente
      formato: "pdf ou imagem"
      obrigatorio: true
      muda_resultado: false
    - documento: "indicação fiscal ou inscrição imobiliária do endereço"
      origem: cliente
      formato: "número na ficha e carnê do IPTU em pdf"
      obrigatorio: true
      muda_resultado: true
    - documento: "CNAEs, objeto e tipo de unidade definidos pela contadora"
      origem: contadora
      formato: "na ficha"
      obrigatorio: true
      muda_resultado: true
    - documento: "regime tributário e opção pelo Simples Nacional definidos pela contadora antes da emissão do CNPJ"
      origem: contadora
      formato: "na ficha"
      obrigatorio: true
      muda_resultado: false
    - documento: "capital social, quotas, datas de integralização e início das atividades"
      origem: cliente
      formato: "na ficha"
      obrigatorio: true
      muda_resultado: true
    - documento: "escolha entre contrato padrão e contrato próprio, com a minuta se for próprio"
      origem: contadora
      formato: "na ficha"
      obrigatorio: true
      muda_resultado: true
    - documento: "dados do contador solicitante"
      origem: escritorio
      formato: "na ficha"
      obrigatorio: true
      muda_resultado: false
    - documento: "contadora logada no Empresa Fácil (gov.br ou certificado digital)"
      origem: contadora
      formato: "acesso ao portal"
      obrigatorio: false
      muda_resultado: false
    - documento: "como cada sócio vai assinar (certificado A1 ou A3, gov.br prata ou ouro, nuvem)"
      origem: cliente
      formato: "na ficha"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "a atividade é no endereço, fora dele ou online? (muda o tipo de unidade, a forma de atuação e o risco em Curitiba)"
    - "vai ter atendimento ao público, estoque ou carga e descarga no endereço, e alguém mora lá? (Anexos I a IV de Curitiba)"
    - "para CNAE com condição \"desde que\" no Anexo Único estadual: a condição vale para a empresa?"
  pare_se:
    - "viabilidade indeferida ou com exigência"
    - "regime e opção pelo Simples não definidos pela contadora (a regra de 01/12/2025 pede o regime antes do CNPJ; conferir o passo a passo da Day)"
    - "CNAE ou objeto escolhidos sem a contadora"
    - "endereço sem uso do solo permitido"
    - "sócio sem forma de assinar"
    - "taxa não compensada"
    - "captcha ou dois fatores no portal"
    - "integralização com bens ou quotas de outra sociedade (o piloto só monta capital em moeda corrente)"
    - "sócios casados entre si em comunhão universal ou separação obrigatória (Código Civil, art. 977)"
    - "cláusula obrigatória da minuta incompleta (FED-15, Cap. II, Seção I, item 4)"
    - "endereço fora do Paraná"
    - "qualquer passo em portal da Receita (CNPJ no MAT, e-CAC): só a contadora, sem robô (Termo de Uso da RFB, item 7.2.2; IN RFB 2.320/2026, art. 13)"
  fontes:
    - id: "societario:FED-15"
      sustenta: "modelo de contrato social de constituição (Cap. III), cláusulas obrigatórias (Cap. II, Seção I, item 4), início das atividades (item 5.1), enquadramento em cláusula (item 5.2), fecho e visto de advogado (itens 6 e 7)"
    - id: "comum:FED-01"
      sustenta: "Código Civil: contrato da limitada (arts. 997, 1.052 a 1.065) e cônjuges sócios (art. 977)"
    - id: "societario:FED-14"
      sustenta: "IN DREI 81/2020: registro; nome empresarial pela IN DREI/MEMP 1/2025 (societario:FED-60)"
    - id: "societario:FED-60"
      sustenta: "IN DREI/MEMP 1/2025: regras atuais do nome empresarial (revogou os arts. 18 a 26 da IN DREI 81/2020)"
      vigencia: "05/01/2025, DOU 08/01/2025"
    - id: "comum:FED-13"
      sustenta: "LC 123/2006, art. 3º: enquadramento como ME ou EPP"
    - id: "comum:RFB-17"
      sustenta: "CNAE-Subclasses 2.3: descrição das atividades no objeto social"
    - id: "societario:PR-01"
      sustenta: "tabela de preços da JUCEPAR 2026 (NJ 206-2, ato 090), em dados/jucepar-precos-2026.json"
    - id: "societario:PR-02"
      sustenta: "Resolução CAD 01/2026: base da tabela de preços; regra de cobrança por ato ou por evento ainda não conferida"
    - id: "societario:PR-03"
      sustenta: "JUCEPAR, RP 01/2023: documento natodigital, assinatura eletrônica, endereço no preâmbulo e foro"
    - id: "societario:PR-07"
      sustenta: "Empresa Fácil: formas de assinatura aceitas e protocolo"
    - id: "societario:PR-14"
      sustenta: "Decreto PR 3.434/2023, Anexo Único (Dec. 11.063/2025): CNAEs de baixo risco estadual e suas condições, em dados/cnae-risco-pr.csv"
    - id: "societario:PR-16"
      sustenta: "Empresa Fácil Paraná: viabilidade, FCN, taxa e protocolo"
    - id: "societario:PR-17"
      sustenta: "Curitiba, Decreto 2.350/2025, Anexos I a VII: risco municipal por CNAE e condições do art. 7º, em dados/cnae-risco-pr.csv"
    - id: "societario:PR-19"
      sustenta: "Curitiba: Consulta Prévia de Viabilidade"
    - id: "societario:PR-21"
      sustenta: "Curitiba: Lei 15.511/2019 (zoneamento e uso do solo) para endereço residencial"
    - id: "societario:PR-29"
      sustenta: "Corpo de Bombeiros do PR, NPA 001: risco de incêndio e licenciamento"
    - id: "societario:RFB-11"
      sustenta: "Boletim do MAT: regime escolhido antes da emissão do CNPJ"
    - id: "comum:FED-57"
      sustenta: "Res. CGSN 194/2026 (altera a 186/2026): no Simples, a contadora decide se o IBS e a CBS vão no regime regular; empresa com CNPJ de 31/10 a 31/12/2026 não segue o prazo geral e decide na abertura (regime_tributario.ibs_cbs na ficha)"
      vigencia: "DOU 28/09/2026"
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026, art. 13: acesso intermediado vedado; e-CAC só pela contadora"
    - id: "softwares:ECAC-06"
      sustenta: "Termo de Uso da RFB, item 7.2.2: sem robô nos portais da Receita sem autorização expressa"
  fontes_nao_se_aplica: null
  calculo:
    script: "scripts/montar_abertura.py"
    dados:
      - "dados/jucepar-precos-2026.json"
      - "dados/cnae-risco-pr.csv"
      - "dados/cnae-risco-pr.meta.json"
      - "dados/fontes-abertura.json"
      - "modelos/contrato-social-ltda.md"
    descricao: "montar_abertura.py lê a ficha, soma a taxa da JUCEPAR pelos eventos (constituição 090/090 mais enquadramento ME 315 ou EPP 316), classifica o risco com scripts/classificar_risco.py (estadual e Curitiba, maior grau), calcula as quotas, monta a minuta pelo modelo do FED-15 e confere as 10 cláusulas obrigatórias; os dados vêm da ac-base-conhecimento por scripts/importar_dados_base.py, com o commit gravado"
  meio:
    tipo: receita_portal
    caminho: "portais/empresa-facil-abertura.md"
  preparo:
    - item: navegador
      para: "preencher a viabilidade e a FCN no Empresa Fácil pelo navegador da contadora (navegador integrado do app ou Claude in Chrome)"
    - item: login_govbr
      para: "entrar no Empresa Fácil com o gov.br da contadora (ou o certificado digital dela) e deixar a tela Eventos Integrados aberta"
    - item: pasta_escritorio
      para: "guardar PRP, recibo da FCN, guia da taxa, protocolo e contrato registrado em Clientes/<cliente>/<AAAA-MM>/SOC-12/"
    - item: pasta_downloads
      para: "pegar a guia da taxa da Junta, o recibo da FCN e o contrato registrado baixados do portal"
    - item: dado
      para: "ficha da abertura em JSON aprovada no SOC-11 (empresa, endereço, CNAEs, sócios, quotas e cláusulas)"
      modelo: "modelos/ficha-abertura.exemplo.json"
    - item: dado
      para: "lista de assinantes aprovada pela contadora, com a forma de assinar de cada sócio"
      modelo: "modelos/assinantes.exemplo.csv"
  entrega: "dossiê pronto para conferir e digitar no Empresa Fácil: dados da viabilidade (nomes, endereço, CNAEs, objeto, tipo de unidade, forma de atuação), dados da FCN (capital, quotas, sócios, administradores, responsável legal), minuta do contrato social, risco estadual e municipal com as perguntas em aberto, taxa da Junta, regime e opção pelo Simples registrados, lista de assinantes e o que ainda falta; gerado por scripts/montar_abertura.py (dossie-abertura.md, minuta-contrato-social.md, mensagem-cliente.md, abertura.json e entrega.md); geração da taxa, assinatura e protocolo só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "número do PRP e do protocolo, contrato social registrado salvo em PDF e cartão CNPJ emitido salvos na pasta do cliente"
    - "entrega.md do pacote com o sha256 da ficha, conferido por scripts/pacote_entrega.py validar"
  reverificar_em: "2027-02-28"
  casos_de_borda:
    - "nome indeferido na viabilidade"
    - "exigência da Junta depois do protocolo"
    - "atividade que exige licença prévia (bombeiros, vigilância sanitária)"
    - "capital não integralizado"
    - "sócio que mora fora"
    - "sócio sem certificado nem gov.br prata ou ouro"
  caso_teste: "evaluations/abertura-ltda-pr/caso-1-baixo-risco-curitiba/ficha.json"
  passa_para: "SOC-13 para as assinaturas e, depois do CNPJ, SOC-23 (fluxo de entrada), SOC-18 (acesso no e-CAC) e SOC-19 (Acessórias), mais alvará e licenças"
  executora: ac-portais-governo
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, calculo, meio, preparo, entrega, evidencia, reverificar_em, casos_de_borda, passa_para]
---

# SOC-12 · POP | Abertura de empresa no Paraná

> **Atualização de legislação (30/11/2026):** Desde 01/12/2025, para emitir o CNPJ é preciso escolher antes o regime tributário, e a opção pelo Simples Nacional é feita no mesmo fluxo. Conferir se o passo a passo abaixo já reflete isso. Desde 10/12/2026 a ficha também pede a decisão da contadora sobre o IBS e a CBS dentro do Simples ou no regime regular (Res. CGSN 194/2026, `comum:FED-57`).

> **Como a IA ajuda neste POP:** monta o dossiê com `scripts/montar_abertura.py` (viabilidade, FCN, minuta, taxa e risco) e, depois do ok da contadora, preenche o Empresa Fácil pelo navegador dela, com o login dela, seguindo a receita `portais/empresa-facil-abertura.md` da ac-portais-governo. Antes de salvar a viabilidade, transmitir a FCN, gerar a taxa, salvar o contrato e protocolar, mostra a tela lado a lado com o dossiê e espera o ok. Quem assina é cada sócio (SOC-13). CNPJ no MAT e e-CAC: só a contadora, sem robô (IN RFB 2.320/2026, art. 13; Termo de Uso da RFB, item 7.2.2).

## Passo a passo (texto do POP da Day)

> **Objetivo:** abrir uma empresa no Paraná pelo Empresa Fácil: consulta de viabilidade, preenchimento da FCN, taxa, contrato social, assinaturas e protocolo, até o registro e a emissão do CNPJ.

**Processo:** Abertura de empresa no Paraná
**Departamento:** Legalização
**Tipo:** POP (passo a passo) · **Recorrência:** Entrada de cliente
**Quando usar:** a cada abertura de empresa de cliente no Paraná
**Sistemas e portais:** Empresa Fácil PR (Junta Comercial do Paraná), [Gov.br](http://Gov.br) e certificado digital
**Fonte:** DOC - POP ABERTURA DE EMPRESA PARANÁ.docx · Contabilidade Estruturada, Aula 10 (Societário); cópia na Aula 16 (Legalização e mapeamento)

---

### 1. Acesso e dados iniciais

1. Acessar o site do Empresa Fácil (http://www.empresafacil.pr.gov.br/) e entrar com o [gov.br](http://gov.br) do(a) contador(a) ou com o certificado digital da contabilidade ou do(a) contador(a).
   - No print, o evento **Abertura de Empresa** fica em **Eventos Integrados**; na tela do [gov.br](http://gov.br), aparecem em destaque o campo **CPF** e a opção **Seu certificado digital**.
2. Abertura da empresa: na tela **Identificação**, escolher a entidade de registro **Junta Comercial**; em **Esse processo será utilizado somente para atualização de dados cadastrais na Receita Federal do Brasil?**, marcar **Não**; em **Identificação da Matriz**, escolher o **Município** e a natureza jurídica da empresa.
3. Dizer que está ciente (botão **Ciente**), pois não é mais preciso preencher o DBE quando se trata de abertura.
   - O aviso diz que o processo foi integrado no Balcão Único, que dispensa o preenchimento do DBE no sistema Redesim, e que todo o processo de abertura será feito na plataforma Empresa Fácil Paraná.
4. Preencher os dados do solicitante (contador).
5. Preencher todas as informações obrigatórias (com \*) referentes à empresa.
   - No print: **Trata-se de uma constituição de uma empresa simples de crédito (ESC)?**; **Enquadramento** (ME, EPP ou Demais); **O enquadramento/reenquadramento/desenquadramento da sua empresa será informado em cláusula contratual?**; **Possui autorização para utilizar o nome empresarial?**; **O Capital Social da empresa é resultado de empresa cindida?**

---

### 2. Consulta de viabilidade

1. Preencher o CPF do quadro societário (os sócios da empresa) e clicar em **Adicionar Sócio**.
2. Preencher a denominação ou firma pretendida (a razão social) e clicar em **Verificar disponibilidade**, para verificar a aprovação.
   - **Firma**: nome do sócio, podendo ter abreviações, seguido da atividade e do enquadramento da natureza jurídica (se for o caso).
   - **Denominação**: nome pretendido e enquadramento da natureza jurídica.
   - A tela **Denominação / Firma social pretendida** traz ainda a pergunta **Deseja utilizar o CNPJ da empresa como nome empresarial, conforme a resolução 61 da CGSIM?** e a declaração de que o nome segue as regras de composição de nome empresarial da IN 81 do DREI.
3. Preencher todas as informações obrigatórias (com \*) do endereço da empresa.
   - No print: natureza do imóvel, indicação fiscal (botão **Buscar Sublotes**), CEP, tipo de logradouro, tipo de imóvel, endereço, número, bairro, complemento, ponto de referência, área do imóvel e do estabelecimento (m²) e **Possui autorização de alteração de uso do solo ou outra permissão?**
4. Preencher as informações da atividade do estabelecimento: **Objeto da Empresa** e **Objeto do Estabelecimento** (no exemplo do print, Promoção de vendas).
5. Escolher os CNAEs corretos: a atividade principal e as secundárias, se houver. Verificar também se a atividade vai ser exercida no endereço (**Exerce atividade no endereço informado?**).
   - No exemplo do print, a atividade principal é 7319-0/02 – Promoção de vendas.
6. Escolher o **Tipo de Unidade** e a **Forma de Atuação**: por exemplo, se a empresa vai desenvolver a atividade de forma online ou prestar serviço em outro estabelecimento.
   - No exemplo do print: Tipo de Unidade **Unidade Produtiva** e Forma de Atuação **Atividade Desenvolvida Fora do Estabelecimento**.
7. Preencher os dados complementares.
   - No print: se o estabelecimento é inócuo ou virtual, se as atividades serão exercidas na residência do empreendedor, quantos pavimentos tem a edificação, a quantidade máxima de pessoas no ambiente, se há subsolo com uso distinto de estacionamento e as quantidades de líquido inflamável ou combustível (litros) e de GLP (kg).
8. Responder às perguntas complementares.
   - No print: estoque no local, atendimento ao público no local, capacidade acima de 100 pessoas, subsolo com uso distinto de estacionamento, líquido inflamável ou combustível acima de 1.000 litros, GLP acima de 190 kg, se reside no local e se a atividade será exercida no pavimento térreo.
9. Salvar e anotar o número do PRP.
10. Consulta de viabilidade feita: aguardar para verificar se é aprovada.

---

### 3. Preenchimento da FCN

1. Com a viabilidade **Deferida**, preencher os dados da FCN: clicar em **Preencher Dados da FCN** (em **Ficha de Cadastro Nacional (FCN)**).
2. Preencher todas as informações obrigatórias (com \*) referentes ao capital social e ao início das atividades.
   - No print: capital social, capital integralizado, datas de início e de término da integralização, quantidade de cotas, data de assinatura do documento ou de realização da assembleia e datas de início e de término das atividades.
3. Preencher os dados de contato, que vão constar no CNPJ (homepage, e-mail, telefone e fax).
   - O print traz também a pergunta **Possui garantia envolvendo direitos, participações societárias ou outros bens, corpóreos ou incorpóreos?** (no exemplo, Não).
4. No **Quadro de Integrantes**, aba **Lista de Sócios**, preencher a lista de sócios com todas as informações obrigatórias (com \*) e as qualificações (condição, valor e percentual de participação no capital, quantidade de quotas e data de ingresso na sociedade) → **Salvar Qualificação** → **Salvar**.
5. Na aba **Lista de Administradores**, clicar em **Adicionar Administrador** e preencher as informações necessárias (condição, descrição do cargo e data de início do mandato) → **Salvar**.
6. Depois de preencher o quadro de integrantes, clicar em **Avançar**. Se faltar alguma informação, o sistema retorna com erro e com o motivo a ser regularizado.
   - A terceira aba do quadro é a **Lista de Representantes**.
7. Preencher o responsável legal pela empresa (tela **Responsável legal e Contabilista**: CPF, nome, DDD, telefone e e-mail; a tela tem ainda a pergunta do ITCMD, **Tem transferência de bens ou cotas?**).
8. Preencher as informações contratuais de acordo com a empresa (**Cláusulas contratuais**).
   - No print: regência supletiva pelas leis da S/A, exclusão extrajudicial do sócio minoritário por justa causa, reunião de assembleia, foro no endereço da matriz, data do término do exercício social (31/12), como será exercida a administração (isoladamente, conjuntamente ou isoladamente e/ou conjuntamente), integralização do capital (**Adicionar Valores**) e se a sociedade terá conselho fiscal.
9. FCN preenchida e transmitida: aparece **Processo Recebido Com Sucesso!**; clicar em **Avançar**.

---

### 4. Taxa, contrato social e assinaturas

1. Gerar a taxa da Junta Comercial (**Gerar Taxa**).
   - No print, a descrição é **Taxa - Boleto com Pix (Pagável em qualquer banco ou QR Code PIX)** e o valor, R$ 118,10.
2. Escolher o tipo de contrato social: **Contrato Padrão** (reconhecido pela entidade de registro, não precisa de análise prévia) ou **Contrato Próprio** (criado pelo empresário e enviado para a entidade de registro).
3. Verificar o **Quadro de Assinantes** e clicar em **Avançar**.
   - Para incluir novos assinantes, usar **Incluir assinante**; se o advogado ou o contador for alguém do quadro societário, usar **Editar** para informar essa designação.
4. Salvar o contrato e escolher a opção **Sim** para assinatura (em **Documentos levados ao registro**).
5. Assinar o contrato (**Assinar**) e, assim que a taxa for compensada, **Protocolar**.
6. Escolher uma das três alternativas para fazer a assinatura: **Assinar no GOV.BR** (exige identidade gov.br com nível prata ou ouro), **Assinar com certificado A1 ou A3** (token, smart card ou aplicativo instalado no computador) ou **Assinar na Nuvem** (certificado digital na nuvem).

---

### 5. Depois do protocolo

1. Depois de protocolado, aguardar o deferimento. Com a abertura deferida e registrada, salvar o contrato social registrado e emitir o CNPJ.
2. Em seguida, seguir com as regularizações nos órgãos, por exemplo inscrição municipal, alvará e laudos, se for o caso.

---

### Pontos de atenção

- O objeto deve ser copiado conforme o CNAE escolhido. Nunca colocar no objeto "não especificado anteriormente".
- O tipo de unidade e a forma de atuação vão sempre depender de como a empresa vai exercer a sua atividade.

> **Critério de conclusão:** abertura deferida e registrada, contrato social registrado salvo e CNPJ emitido; depois, as regularizações nos órgãos.

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · Aula 10 (Societário); cópia na Aula 16 (Legalização e mapeamento)
