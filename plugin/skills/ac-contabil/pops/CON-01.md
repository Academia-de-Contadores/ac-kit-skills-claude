---
codigo: CON-01
titulo: "Modelo | Carta de responsabilidade da administração"
departamento: Contábil
skill_executora: ac-contabil
nivel: E2
onda: 2
fonte_notion: e995eecf-f008-83c3-a27d-01d25508c3de
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "No encerramento do exercício ou de uma competência, para o responsável legal da empresa assinar"
  aplica_a:
    periodicidade: anual
    meses: [12]
    dia_limite: null
    regimes: [simples, presumido, real, imune_isenta]
    condicoes: []
  entradas:
    - documento: "razão social, CNPJ, nome, CPF e cargo do administrador"
      origem: escritorio
      formato: "cadastro do cliente e última alteração contratual"
      obrigatorio: true
      muda_resultado: false
    - documento: "período-base: exercício encerrado em data ou competência"
      origem: contadora
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: "dados do escritório: nome, CRC ou CNPJ, endereço e contadora responsável"
      origem: escritorio
      formato: texto
      obrigatorio: true
      muda_resultado: false
    - documento: "lista de fatos relevantes do período a confirmar com o cliente: processos, autuações, parcelamentos, contingências, mudanças societárias"
      origem: cliente
      formato: "modelos/carta-responsabilidade-dados.exemplo.md"
      obrigatorio: true
      muda_resultado: true
    - documento: "como será a assinatura: plataforma eletrônica ou certificado digital"
      origem: cliente
      formato: texto
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "é carta do exercício ou de uma competência?"
    - "houve fato relevante depois do período (processo, autuação, parcelamento, mudança de sócio)?"
    - "quem assina como representante legal?"
    - "a empresa tem estoque?"
  pare_se:
    - "cliente informa fraude, autuação ou fato relevante (a contadora decide como tratar)"
    - "representante sem poderes"
    - "documentos do período ainda faltando"
    - "cliente se recusa a assinar a declaração"
    - "contadora ainda não revisou o texto"
  fontes:
    - id: "contabil:ctb-005"
      sustenta: "ITG 1000, itens 12 a 15 e Anexo 1: a contadora obtém a carta de responsabilidade da administração ao término de cada exercício social, e o Anexo 1 traz o modelo sugerido"
      vigencia: "ITG 1000 de 15/12/2022, exercícios a partir de 01/01/2023"
    - id: "contabil:ctb-024"
      sustenta: "Res. CFC 1.590/2020: o contrato prevê a obrigação de fornecer a carta (art. 2º, item 10); o contratante fornece a carta anualmente para o encerramento do exercício e, se recusar, a contadora avalia os riscos e adota salvaguardas (art. 3º e parágrafo único)"
      vigencia: "vigente desde 01/07/2020"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica: a carta não tem conta"
  meio:
    tipo: modelo
    caminho: "modelos/CON-01-carta-responsabilidade.md"
  preparo:
    - item: pasta_escritorio
      para: "ler a última alteração contratual e guardar a carta, a lista de fatos e o pacote em Clientes/<cliente>/<AAAA-MM>/CON-01/"
    - item: cadastro_cliente
      para: "saber razão social, CNPJ, cidade e quem é o administrador"
    - item: dado
      para: "período-base, representante, forma de assinatura e fatos relevantes informados pelo cliente"
      modelo: "modelos/carta-responsabilidade-dados.exemplo.md"
    - item: email
      para: "mandar a carta para assinatura, só depois do ok da contadora"
      obrigatorio: false
  entrega: "carta preenchida com os dados da empresa, do período e do escritório, em PDF pronta para assinatura, com a lista de fatos relevantes a confirmar com o cliente e mensagem pronta de envio; o envio só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "carta assinada e arquivada na pasta do exercício, com o registro da assinatura"
  reverificar_em: "2027-05-31"
  casos_de_borda:
    - "cliente se recusa a assinar"
    - "troca de administrador no ano"
    - "empresa com estoque"
    - "mesmo sócio com várias empresas"
    - "carta de competência e de exercício no mesmo ano"
  caso_teste: "evaluations/casos/CON-01.md"
  passa_para: "CON-02 (encerramento) e CON-03 (ECD) no fim do exercício"
  executora: ac-contabil
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, meio, preparo, entrega, evidencia, reverificar_em, casos_de_borda, caso_teste, passa_para]
---

# CON-01 · Modelo | Carta de responsabilidade da administração

> **Como a IA ajuda neste POP:** preenche a carta do POP com o modelo `modelos/CON-01-carta-responsabilidade.md` (campos do cadastro, da última alteração contratual e do escritório), monta a lista de fatos relevantes para o cliente confirmar e prepara a mensagem de envio. O texto da carta não muda. Envio para assinatura só com o ok da contadora; recusa do cliente vai para ela decidir (Res. CFC 1.590/2020, art. 3º).

## Passo a passo (texto do POP da Day)

> **Objetivo:** formalizar as responsabilidades da administração da empresa pelas informações e documentos entregues ao escritório contábil, sem afastar as responsabilidades técnicas do escritório pelos serviços contratados.

**Processo:** Carta de responsabilidade da administração
**Departamento:** Contábil
**Tipo:** Modelo de documento · **Recorrência:** Anual
**Quando usar:** no encerramento do exercício ou de uma competência, para o responsável legal da empresa assinar
**Sistemas e portais:** plataforma de assinatura eletrônica ou certificado digital, quando usados (citados no modelo)
**Fonte:** DOC - CARTA DE RESPONSABILIDADE DA ADMINISTRAÇÃO.docx · Contabilidade Estruturada, Aula 11 (Contábil)

---

### Modelo: CARTA DE RESPONSABILIDADE DA ADMINISTRAÇÃO

*Documento de ciência, declaração e responsabilidade pelas informações prestadas*

| Campo | Conteúdo |
|---|---|
| Empresa | [RAZÃO SOCIAL DA EMPRESA] |
| CNPJ | [CNPJ] |
| Administrador/Responsável legal | [NOME COMPLETO] |
| CPF | [CPF] |
| Cargo | [CARGO/FUNÇÃO] |
| Período-base/competência | [EXERCÍCIO ENCERRADO EM __/__/____ OU COMPETÊNCIA __/____] |
| Escritório contábil | [NOME DO ESCRITÓRIO CONTÁBIL] |
| CRC/CNPJ do escritório | [CRC E/OU CNPJ] |

[CIDADE/UF], [DATA DA ASSINATURA].

À [NOME DO ESCRITÓRIO CONTÁBIL]
A/C: Responsável técnico contábil, CRC nº [CRC]
Endereço: [ENDEREÇO COMPLETO]

Prezados Senhores,

Na qualidade de administrador(a), sócio(a), titular ou representante legal da empresa acima identificada, declaro, para todos os fins, que as informações, documentos, registros, autorizações e esclarecimentos fornecidos ao escritório contábil para a escrituração contábil, elaboração de demonstrações contábeis, apuração de tributos, cumprimento de obrigações acessórias, rotinas trabalhistas e previdenciárias, bem como para a geração de arquivos e declarações eletrônicas exigidas pelos órgãos competentes, são verdadeiros, completos, idôneos e compatíveis com a realidade operacional, patrimonial, fiscal, financeira e trabalhista da empresa no período-base indicado.

A presente carta tem por finalidade formalizar as responsabilidades da administração da empresa pelas informações e documentos entregues ao escritório contábil, sem afastar as responsabilidades técnicas do escritório pelos serviços efetivamente contratados e executados com base nas informações disponibilizadas.

### 1. Integridade das informações e documentos

**(a)** Todos os documentos fiscais, contábeis, financeiros, societários, trabalhistas, previdenciários e operacionais necessários à execução dos serviços contábeis foram disponibilizados ao escritório, de forma integral e tempestiva, ou, quando não disponibilizados, a administração assume integral responsabilidade por eventual impacto decorrente da ausência, atraso, inexatidão ou omissão.

**(b)** As receitas, despesas, custos, investimentos, entradas e saídas de recursos, movimentações bancárias, operações com sócios, empréstimos, financiamentos, aplicações, bens, contratos, estoque e demais fatos relevantes foram devidamente informados e possuem documentação suporte adequada.

**(c)** Os documentos emitidos, recebidos, arquivados ou enviados pela empresa são autênticos, idôneos e refletem operações reais, lícitas e compatíveis com a atividade exercida.

**(d)** A administração revisou as informações enviadas ao escritório e confirma que não houve omissão intencional ou involuntária de fatos, documentos ou operações que possam alterar a escrituração, a apuração de tributos, a folha de pagamento, as demonstrações contábeis ou as obrigações acessórias.

### 2. Controles internos, sistemas e validações

**(a)** Os controles internos adotados pela empresa, inclusive rotinas de conferência, aprovação de pagamentos, controle de caixa, bancos, estoque, faturamento, contratos, folha de pagamento e documentação de colaboradores, são de responsabilidade da administração e estão adequados ao porte, volume de transações e complexidade das operações da empresa.

**(b)** As informações registradas em sistemas de gestão, controles internos, planilhas, aplicativos, bancos de dados e demais arquivos eletrônicos utilizados pela empresa foram controladas, conferidas e validadas pela administração, sendo esta responsável por sua guarda, segurança, integridade, consistência e veracidade.

**(c)** Quando houver estoque, a administração declara que a contagem, avaliação, composição, perdas, ajustes e valores informados refletem a realidade física e econômica do período-base, sendo sua responsabilidade a realização de inventários e controles correspondentes.

**(d)** A administração declara que revisou e aprovou os relatórios, guias, demonstrativos, folhas, declarações, arquivos e demais entregas disponibilizadas para conferência, quando submetidos à sua validação antes do envio ou assinatura.

### 3. Regularidade das operações e conformidade

**(a)** A empresa não realizou, no período-base, operações que possam ser consideradas ilícitas, simuladas, fraudulentas ou incompatíveis com a legislação vigente, incluindo, mas não se limitando, a operações sem documentação hábil, omissão de receitas, pagamentos não registrados, emissão ou recebimento de documentos inidôneos ou utilização de informações falsas.

**(b)** A administração não tem conhecimento de fraudes, suspeitas de fraude, atos de corrupção, lavagem de dinheiro, desvios, irregularidades relevantes ou violação de leis, normas e regulamentos que possam afetar a escrituração, as demonstrações contábeis, a apuração de tributos, as obrigações trabalhistas e previdenciárias ou a continuidade da empresa.

**(c)** Eventuais processos judiciais, administrativos, fiscalizações, notificações, autos de infração, parcelamentos, contingências, obrigações assumidas, garantias, contratos relevantes, eventos societários e demais fatos capazes de impactar a posição patrimonial, fiscal, financeira, trabalhista ou previdenciária da empresa foram comunicados ao escritório contábil.

**(d)** A empresa observa, sob responsabilidade da administração, as obrigações relacionadas à proteção de dados pessoais e declara possuir autorização, base legal ou legitimidade para o tratamento e compartilhamento dos dados encaminhados ao escritório contábil para execução dos serviços contratados.

### 4. Demonstrações contábeis, obrigações acessórias e eventos posteriores

**(a)** A administração tem ciência de que as demonstrações contábeis, declarações, obrigações acessórias, guias, arquivos digitais e demais entregas profissionais são elaboradas com base nas informações, documentos e esclarecimentos fornecidos pela empresa e validados pela administração.

**(b)** Não há, até a data de assinatura desta carta, fatos ou eventos posteriores ao período-base que sejam de conhecimento da administração e que possam alterar, invalidar ou exigir ajuste nas informações contábeis, fiscais, financeiras, trabalhistas, previdenciárias ou patrimoniais já informadas, exceto aqueles expressamente comunicados ao escritório contábil.

**(c)** A administração declara não ter conhecimento de situação que comprometa a continuidade das operações da empresa ou que exija registro, ajuste, provisão ou divulgação específica, além daquelas já informadas ao escritório contábil.

**(d)** A responsabilidade pelo pagamento de tributos, encargos, parcelamentos, guias, multas, juros e demais obrigações pecuniárias da empresa permanece com a administração, cabendo ao escritório contábil a orientação e execução dos serviços contratados nos limites das informações recebidas.

### 5. Ciência sobre o escopo dos serviços contábeis

**(a)** A administração reconhece que os serviços contábeis contratados não constituem auditoria independente, perícia, investigação de fraude, validação operacional de documentos, fiscalização interna da empresa ou garantia de inexistência de irregularidades, salvo contratação específica e formal nesse sentido.

**(b)** A administração compromete-se a comunicar imediatamente ao escritório contábil qualquer alteração cadastral, societária, contratual, operacional, tributária, trabalhista, previdenciária, financeira ou patrimonial que possa impactar os serviços prestados.

**(c)** A assinatura desta carta confirma a ciência e concordância da administração quanto à responsabilidade pela veracidade, completude, guarda e entrega tempestiva das informações e documentos utilizados para execução dos serviços contábeis.

### 6. Ratificação

Por ser expressão da verdade, firmo a presente Carta de Responsabilidade da Administração, autorizando o escritório contábil a utilizar as informações e documentos disponibilizados pela empresa para fins de escrituração, elaboração de demonstrações, apurações, declarações, obrigações acessórias e demais rotinas relacionadas aos serviços contratados.

Atenciosamente,

______________________________
**Assinatura do responsável legal**
[NOME COMPLETO]
[CPF]

**Observação para assinatura eletrônica/digital:** a assinatura realizada por plataforma eletrônica ou certificado digital, quando utilizada, produzirá os mesmos efeitos de ciência e aceite da presente carta, conforme dados de autenticação registrados pela ferramenta utilizada.

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · Aula 11 (Contábil)
