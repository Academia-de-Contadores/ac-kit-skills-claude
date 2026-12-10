---
codigo: SOC-17
titulo: "POP | Baixa de empresa no Paraná"
departamento: Societário
skill_executora: ac-portais-governo
nivel: E3
onda: 3
fonte_notion: bf75eecf-f008-8231-852d-81ddfda74034
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "Quando o cliente vai encerrar (baixar) uma empresa no Paraná"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "checklist SOC-16 e aceite da baixa"
      origem: escritorio
      formato: "pacote do SOC-16 e termo SOC-01 assinado"
      obrigatorio: true
      muda_resultado: false
    - documento: "última alteração contratual consolidada"
      origem: cliente
      formato: pdf
      obrigatorio: true
      muda_resultado: true
    - documento: "cartão CNPJ (natureza jurídica, matriz ou filial)"
      origem: escritorio
      formato: pdf
      obrigatorio: true
      muda_resultado: false
    - documento: "recibo do DBE de baixa com o número do PRN, transmitido pela contadora na Redesim"
      origem: contadora
      formato: pdf
      obrigatorio: true
      muda_resultado: true
    - documento: "acesso para transmitir o DBE: certificado ou gov.br do cliente, ou certificado do escritório com autorização de acesso (SOC-18)"
      origem: cliente
      formato: "certificado ou gov.br, com a contadora"
      obrigatorio: true
      muda_resultado: false
    - documento: "dados e documentos pessoais dos sócios"
      origem: cliente
      formato: "pdf na pasta do cliente"
      obrigatorio: true
      muda_resultado: false
    - documento: "inscrição imobiliária"
      origem: cliente
      formato: "número (carnê do IPTU)"
      obrigatorio: true
      muda_resultado: false
    - documento: "CRC do contador"
      origem: escritorio
      formato: pdf
      obrigatorio: true
      muda_resultado: false
    - documento: "distrato do advogado, se houver (sem ele, contrato padrão da Junta)"
      origem: cliente
      formato: pdf
      obrigatorio: false
      muda_resultado: true
    - documento: "forma de assinatura de cada sócio: certificado A1 ou A3, gov.br prata ou ouro, ou certificado na nuvem"
      origem: cliente
      formato: "na lista de assinantes"
      obrigatorio: true
      muda_resultado: false
    - documento: "contadora logada no Empresa Fácil (gov.br ou certificado)"
      origem: contadora
      formato: "acesso ao portal"
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "é matriz ou filial?"
    - "o cliente tem certificado ou o escritório tem acesso autorizado?"
    - "o distrato vem de advogado ou será o padrão da Junta?"
    - "o motivo é liquidação voluntária?"
    - "quem assume o ativo e o passivo?"
  pare_se:
    - "DBE com pendência ou ainda não disponível para a solicitação"
    - "sem certificado nem acesso autorizado para o DBE"
    - "débitos que o cliente desconhece (a baixa não depende de estar em dia, mas a responsabilidade dos sócios continua: avisar antes)"
    - "dados cadastrais diferentes da última alteração contratual"
    - "sócio que não assina"
    - "captcha ou dois fatores no portal"
    - "na liquidação, bem ou dinheiro entregue a sócio fora da proporção das quotas, ou entrega gratuita: pode ser doação sujeita ao ITCMD, que agora é progressivo (CF, art. 155, § 1º, VI; LC 227/2026); a contadora decide a resposta do ITCMD na FCN"
    - "qualquer passo na Redesim ou em outro sistema da Receita Federal pedido à IA (só a contadora, sem robô)"
    - "tela do Empresa Fácil diferente da receita (o guia da JUCEPAR é de 2021: conferir na primeira execução)"
  fontes:
    - id: "societario:PR-06"
      sustenta: "fluxo da baixa de LTDA no Empresa Fácil: DBE obrigatório antes de avançar, FCN da baixa isenta de taxa"
      vigencia: "guia de 2022 com telas até jul/2021"
    - id: "societario:PR-07"
      sustenta: "formas de assinatura do distrato no Empresa Fácil e protocolo"
      vigencia: "sistema até fev/2026"
    - id: "societario:PR-16"
      sustenta: "o processo de baixa, a FCN e o protocolo ficam no portal Empresa Fácil (login gov.br)"
    - id: "societario:RFB-10"
      sustenta: "DBE de baixa pelo Coletor Nacional (FCPJ, QSA e acompanhamento do protocolo); baixas seguem o fluxo antigo depois do MAT"
      vigencia: "atualizada em 02/04/2025"
      observacao: "CC BY-ND: citado por id e link, sem copiar o texto"
    - id: "societario:FED-10"
      sustenta: "Lei 11.598/2007, art. 7º-A: o registro de atos, inclusive extinções, independe da regularidade fiscal, sem afastar a responsabilidade dos sócios"
    - id: "softwares:ECAC-06"
      sustenta: "Termo de Uso da RFB, item 7.2.2: sem robô nos serviços da Receita Federal sem autorização expressa (a parte do DBE fica com a contadora)"
      vigencia: "atualizado em 11/06/2026"
      observacao: "CC BY-ND: citado por id e link"
    - id: "societario:FED-61"
      sustenta: "CF, art. 155, § 1º, VI (EC 132/2023): ITCMD progressivo pelo valor do quinhão, do legado ou da doação"
      vigencia: "EC 132 de 20/12/2023"
    - id: "societario:FED-62"
      sustenta: "LC 227/2026: normas gerais do ITCMD (fato gerador, doação e alíquotas progressivas); capítulo do ITCMD ainda não lido na base"
      vigencia: "13/01/2026"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: receita_portal
    caminho: "portais/empresa-facil-baixa.md"
  preparo:
    - item: navegador
      para: "preencher o processo de baixa no Empresa Fácil pelo navegador da contadora"
    - item: login_govbr
      para: "entrar no Empresa Fácil com o gov.br da contadora (ou o certificado dela) e deixar a tela Eventos Integrados aberta"
    - item: pasta_escritorio
      para: "guardar recibo do DBE, protocolo, distrato assinado e documento registrado em Clientes/<cliente>/<AAAA-MM>/SOC-17/"
    - item: pasta_downloads
      para: "pegar o distrato assinado e o documento registrado baixados do portal"
    - item: cadastro_cliente
      para: "saber CNPJ, natureza jurídica, matriz ou filial e sócios do cliente"
    - item: dado
      para: "recibo do DBE de baixa com o número do PRN"
      como_obter: "a contadora transmite o DBE na Redesim (sistema da Receita, sem robô) e salva o recibo na pasta do cliente"
    - item: dado
      para: "última alteração contratual consolidada e inscrição imobiliária"
      como_obter: "pasta do cliente no escritório; a inscrição imobiliária está no carnê do IPTU"
    - item: dado
      para: "dados de cada sócio para as abas de sócios e administradores"
      modelo: "modelos/dados-socios.exemplo.csv"
    - item: dado
      para: "lista de assinantes do distrato com a forma de assinar de cada sócio"
      modelo: "modelos/assinantes.exemplo.csv"
  entrega: "quadro de dados do DBE para a contadora transmitir na Redesim e, depois do recibo, o processo de baixa preenchido no Empresa Fácil até o protocolo: dados cadastrais conferidos com a última alteração, FCN da baixa, distrato (padrão ou do advogado) e lista de assinantes; envio da FCN, assinatura e protocolo só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "recibo do DBE (salvo pela contadora), número do PRN e protocolo no Empresa Fácil, na pasta de baixa do cliente"
    - "distrato com todas as assinaturas e, depois do deferimento, o documento registrado"
    - "entrega.md do pacote validado por scripts/pacote_entrega.py"
  reverificar_em: "2027-05-31"
  casos_de_borda:
    - "empresa com filial"
    - "DBE com pendência de cadastro"
    - "empresa com inscrição estadual ativa"
    - "sócio sem certificado (assinar por gov.br)"
    - "cliente com acesso antigo no e-CAC"
  caso_teste: "evaluations/casos/SOC-17.md"
  passa_para: "SOC-13 para as assinaturas e, depois do deferimento, a baixa da inscrição estadual e municipal e a rotina de saída do cliente nos sistemas do escritório"
  executora: ac-portais-governo
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, meio, preparo, entrega, evidencia, reverificar_em, casos_de_borda, caso_teste, passa_para]
---

# SOC-17 · POP | Baixa de empresa no Paraná

> **Como a IA ajuda neste POP:** monta o quadro de dados do DBE (evento 517) para a contadora transmitir na Redesim, que é sistema da Receita Federal e fica sem robô (Termo de Uso da RFB, item 7.2.2). Com o recibo salvo, e depois do ok da contadora, preenche a baixa no Empresa Fácil pelo navegador dela, com o login dela, pela receita `portais/empresa-facil-baixa.md` da ac-portais-governo, com conferência antes de enviar a FCN, salvar o distrato e protocolar. Quem assina é cada sócio (SOC-13).

## Passo a passo (texto do POP da Day)

> **Objetivo:** fazer a baixa de uma empresa do Paraná: o pedido de baixa do CNPJ (DBE) na Redesim e, depois, o processo de baixa no Empresa Fácil, até protocolar.

**Processo:** Processo de baixa de empresa no Paraná
**Departamento:** Legalização
**Tipo:** POP (passo a passo) · **Recorrência:** Saída de cliente
**Quando usar:** quando o cliente vai encerrar (baixar) uma empresa no Paraná
**Sistemas e portais:** Redesim (gov.br, Coletor Nacional), Empresa Fácil PR (Junta Comercial do Paraná), [Gov.br](http://Gov.br) e certificado digital
**Fonte:** DOC - PROCESSO BAIXA DE EMPRESA NO PARANÁ.docx · Contabilidade Estruturada, Aula 10 (Societário); cópia na Aula 16 (Legalização e mapeamento)

---

### 1. Pedido de baixa do CNPJ na Redesim (DBE)

1. Certificar-se de que o cliente tem certificado digital; caso não tenha, verificar se ele concedeu autorização de acesso para o nosso escritório (SOC-18).
2. Acessar a Redesim: https://www.gov.br/empresas-e-negocios/pt-br/redesim
3. Clicar em **Meu CNPJ**.
   - Na página da Redesim, os cartões são Abrir CNPJ, Meu CNPJ, Meus Clientes e Proteger meu CPF.
4. Clicar em **Baixar CNPJ** (em **Consultas e Alterações**).
5. Acessar com o [gov.br](http://gov.br) do cliente, com o certificado digital dele ou com o certificado digital do escritório.
6. Preencher a tela com as informações da empresa e marcar a opção **Transmitir com Certificado Digital**. Em caso de dúvida sobre a natureza jurídica, ela aparece no cartão CNPJ da empresa.
   - Tela **Baixa do Estabelecimento** do Coletor Nacional: **O estabelecimento está localizado no exterior?**, **UF**, **Município**, **Natureza Jurídica** e a caixa **Transmitir com Certificado Digital** → **Continuar**.
7. Preencher o CNPJ do cliente e clicar em **Iniciar**.
8. Marcar a opção **517 – Pedido de baixa** (em **Evento (Motivo do Preenchimento)**).
9. Preencher todos os itens destacados em amarelo no print: no FCPJ, **Eventos**, **Identificação**, **Representante/Preposto** e **Motivo de Baixa**; no QSA, **Quadro de Sócios**. No motivo de baixa, colocar **encerramento por liquidação voluntária**.
10. Preencher o QSA com o CPF do sócio.
    - Tela **Identificação do Sócio/Administrador**: natureza do evento (no print, **Informação de sócio para conferência com a base CNPJ**), CPF/CNPJ e qualificação do sócio/administrador e se ele é residente ou domiciliado no exterior; depois, **Ir para lista de QSA**.
11. Clicar em **Verificar Pendências**. Se aparecer a mensagem **Não há pendências**, seguir com a transmissão do DBE: clicar em **Finalizar Preenchimento**.
12. Imprimir o recibo de transmissão e colocar na pastinha de baixa da empresa.
13. Após algumas horas, entrar no site da Redesim novamente e clicar em **Acompanhar Protocolo** (em **Consultas**).
14. Digitar o número do protocolo, marcar **Não sou um robô** e clicar em **Consultar**.
15. Se tudo foi preenchido corretamente, o DBE será aprovado: no acompanhamento do protocolo aparece **DBE/Protocolo disponível para a solicitação**.

---

### 2. Baixa no Empresa Fácil (Junta Comercial do Paraná)

1. Ir para o site do Empresa Fácil para finalizar o processo de baixa da empresa: https://www.empresafacil.pr.gov.br/
2. Clicar em **Baixa de Empresa** (em **Eventos Integrados**) e em baixa de matriz, se for matriz, ou baixa de filial, se for filial.
3. Clicar em **Junta Comercial** (em **Escolha sua entidade de registro**).
4. Preencher como no print, colocar o número do CNPJ da empresa que será baixada e clicar em **Avançar**:
   - **A empresa encontra-se baixada na Receita Federal?** Não
   - **A empresa possui CNPJ perante a Receita Federal?** Sim
   - **Haverá absorção da parte cindida para constituição de empresas?** Não
   - Em **Identificação da Matriz**: localizar a empresa por **CNPJ**, com UF da empresa **Paraná**, e preencher o CNPJ.
5. Na tela **Informe o protocolo**, colocar o número do PRN (protocolo Redesim) e clicar em **Avançar**.
6. Conferir os dados cadastrais, marcar a opção **Declaro que conferi** e clicar em **Avançar**.
   - A tela **Dados Cadastrais** avisa que a entidade de registro está fazendo o recadastramento das empresas: antes de prosseguir, verificar se os dados estão de acordo com a última alteração contratual.
7. Preencher a inscrição imobiliária, validar os dados cadastrais da empresa e clicar em **Avançar**.
8. Preencher e validar os dados do contador e clicar em **Avançar**.
9. Quando aparecer a tela **Resultado** (**Solicitação concluída com sucesso!**, com o protocolo recebido pelo Empresa Fácil Paraná), clicar em **Acompanhar**.
10. Clicar em **Preencher Dados da FCN** (no quadro da Junta Comercial do Paraná).
11. O sistema puxa o DBE feito no início do processo (campos **Recibo da solicitação** e **Identificação da solicitação**); clicar em **Enviar**.
12. Conferir e validar os dados da empresa e clicar em **Avançar**.
13. Preencher todos os dados do sócio da empresa; em caso de dúvida, localizar as informações nos documentos pessoais dele, disponíveis no nosso servidor.
14. Depois de preencher os dados dos sócios nas duas abas (sócios e administradores), clicar em **Avançar**.
15. No ITCMD (**Tem transferência de bens ou cotas?**), marcar **Não**, salvo bem entregue a sócio fora da proporção das quotas ou transferência gratuita: nesse caso, parar e a contadora decide.
16. Sobre a responsabilidade, sempre marcar o sócio administrador e clicar em **Avançar**.
    - Na tela **Dados Contratuais** do print aparecem **Responsável guarda livro**, **A responsabilidade do ativo e passivo da empresa será de todos os sócios?** (Sim) e **Possui valores a restituir aos sócios?** (Não).
17. Clicar em **Gerar Contrato Social**.
18. Caso o cliente não tenha um contrato enviado por um advogado, seguir com o **Contrato Padrão** da Junta Comercial (em **Escolha o Tipo de Contrato Social**).
19. Na coleta de assinaturas (**Coleta de Assinantes**), clicar em **Incluir assinante**, colocar os dados do contador e clicar em **Avançar**.
20. Selecionar apenas os empresários para assinar o distrato social; em **Outros documentos**, incluir o CRC do contador e clicar em **Avançar**.
21. Seguir com a assinatura do sócio: se ele tiver certificado digital, assinar com ele; se não, enviar o link e instruir o cliente a assinar com [gov.br](http://gov.br).
22. Assim que todas as assinaturas forem finalizadas, protocolar o processo e seguir com a rotina normal de baixa da empresa.

> **Critério de conclusão:** processo de baixa protocolado no Empresa Fácil, com todas as assinaturas finalizadas.

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · dados reais tarjados no PDF · Aula 10 (Societário); cópia na Aula 16
