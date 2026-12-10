---
codigo: SOC-29
titulo: "Modelo | Contrato social para desenquadramento do MEI"
departamento: Societário
skill_executora: ac-societario
nivel: E2
onda: 2
fonte_notion: af75eecf-f008-820e-b503-8175e875fd5d
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "No desenquadramento do MEI, quando o empresário individual passa a ser sociedade empresária limitada unipessoal"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: [mei]
    condicoes: []
  entradas:
    - documento: "nome empresarial, CNPJ e NIRE do empresário individual"
      origem: cliente
      formato: "CCMEI, cartão CNPJ e certidão da Junta"
      obrigatorio: true
      muda_resultado: true
    - documento: "qualificação completa do titular: nome, estado civil, data de nascimento, CPF, CNH e endereço"
      origem: cliente
      formato: "modelos/dados-socios.exemplo.csv"
      obrigatorio: true
      muda_resultado: true
    - documento: "endereço da sede"
      origem: cliente
      formato: texto
      obrigatorio: true
      muda_resultado: false
    - documento: "valor do acervo que vira capital social e número de quotas"
      origem: contadora
      formato: "balanço ou relação de bens"
      obrigatorio: true
      muda_resultado: true
    - documento: "CNAEs e objeto definidos pela contadora"
      origem: contadora
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: "data de início das atividades"
      origem: cliente
      formato: "cartão CNPJ"
      obrigatorio: true
      muda_resultado: false
    - documento: administrador
      origem: cliente
      formato: texto
      obrigatorio: true
      muda_resultado: false
    - documento: "porte (ME ou EPP) definido pela contadora"
      origem: contadora
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: foro
      origem: cliente
      formato: texto
      obrigatorio: false
      muda_resultado: false
  entrevista:
    - "qual o valor do acervo que vira capital?"
    - "as atividades mudam?"
    - "o nome vai ficar igual com LTDA?"
    - "o titular é casado e em qual regime?"
    - "o porte é ME ou EPP?"
  pare_se:
    - "cláusula do porte ainda a validar (o texto da Day cita incisos diferentes do art. 3 da LC 123)"
    - "valor do acervo sem base contábil"
    - "CNAE e objeto sem decisão da contadora"
    - "dados do titular diferentes dos documentos"
    - "falta NIRE"
  fontes:
    - id: "comum:FED-13"
      sustenta: "LC 123/2006, art. 3º: inciso I é o da microempresa e inciso II o da empresa de pequeno porte, usados na cláusula do porte"
      vigencia: "compilada com alterações até a LC 214/2025"
    - id: "societario:FED-15"
      sustenta: "Manual de Registro de Sociedade Limitada: unipessoal por transformação (Cap. II, Seção I) e declaração de ME ou EPP em cláusula assinada por todos os sócios (item 5.2)"
      vigencia: "Anexo IV da IN DREI 81/2020, com a IN DREI 01/2024"
    - id: "societario:FED-14"
      sustenta: "IN DREI 81/2020, art. 43: transformação do registro de empresário individual em Ltda"
      vigencia: "consolidada até a IN DREI/MEMP 01/2025"
    - id: "societario:FED-60"
      sustenta: "IN DREI/MEMP 1/2025: regras atuais do nome empresarial (revogou os arts. 18 a 26 da IN DREI 81/2020)"
      vigencia: "05/01/2025, DOU 08/01/2025"
    - id: "comum:dp-013"
      sustenta: "Lei 15.270/2025: retenção de 10% sobre lucros acima de R$ 50 mil por mês por sócio e tributação mínima anual (nota da contadora na cláusula de distribuição de lucros do modelo)"
      vigencia: "vigente desde 01/01/2026"
    - id: "societario:PR-12"
      sustenta: "modelos de transformação de empresário individual em Ltda da JUCEPAR, usados só como apoio"
      vigencia: "sem data"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: modelo
    caminho: "modelos/SOC-29-transformacao-ei-ltda.md"
  preparo:
    - item: pasta_escritorio
      para: "ler os documentos do titular e guardar a minuta e o pacote em Clientes/<cliente>/<AAAA-MM>/SOC-29/"
    - item: cadastro_cliente
      para: "saber CNPJ, nome empresarial, município e início das atividades"
    - item: dado
      para: "dados da transformação: nome novo, capital e base, quotas, CNAEs e objeto, administrador, porte e foro"
      modelo: "modelos/transformacao-dados.exemplo.md"
    - item: dado
      para: "qualificação do titular"
      modelo: "modelos/dados-socios.exemplo.csv"
    - item: dado
      para: "certidão simplificada com o NIRE"
      como_obter: "a contadora pede a certidão simplificada na Junta Comercial e salva na pasta do cliente"
  entrega: "minuta da alteração por transformação em sociedade limitada unipessoal preenchida, com quadro de quotas, o par porte e inciso conferido e a lista de campos marcados a validar, pronta para conferir; assinatura e protocolo na Junta só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "minuta conferida em Word e PDF, depois o registro na Junta e o novo cartão CNPJ"
  reverificar_em: "2027-05-31"
  casos_de_borda:
    - "Cláusula de porte marcada como \"a validar\" na fonte (ver passo a passo)"
  caso_teste: "evaluations/casos/SOC-29.md"
  passa_para: "SOC-27 ou SOC-28 (checklists) e SOC-13 para a assinatura antes do protocolo"
  executora: ac-societario
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, pare_se, fontes, meio, preparo, entrega, reverificar_em, caso_teste]
---

# SOC-29 · Modelo | Contrato social para desenquadramento do MEI

> **Como a IA ajuda neste POP:** preenche a minuta `modelos/SOC-29-transformacao-ei-ltda.md` com os dados da transformação, usa o par certo na cláusula do porte (ME com o inciso I, EPP com o inciso II do art. 3º da LC 123/2006) e lista o que ficou a validar. A cláusula do porte do texto abaixo está a validar pela Day. Assinatura (SOC-13) e protocolo só com o ok da contadora.

## Passo a passo (texto do POP da Day)

> **Objetivo:** alterar e transformar o registro de empresário individual em sociedade empresária limitada unipessoal, com as cláusulas da alteração e a transcrição do contrato social de constituição por transformação.

**Processo:** Alteração por transformação de empresário individual em sociedade empresária limitada unipessoal (desenquadramento do MEI)
**Departamento:** Legalização
**Tipo:** Modelo de documento · **Recorrência:** Por demanda
**Quando usar:** no desenquadramento do MEI, quando o empresário individual passa a ser sociedade empresária limitada unipessoal
**Sistemas e portais:** Junta Comercial PR (registro e arquivamento do instrumento)
**Fonte:** DOC - MODELO DE CONTRATO SOCIAL DESENQUADRAMENTO DE MEI.docx · Contabilidade Estruturada, Aula 10 (Societário)

---

### Modelo

**ALTERAÇÃO POR TRANSFORMAÇÃO DO INSTRUMENTO DE INSCRIÇÃO DE EMPRESÁRIO INDIVIDUAL EM SOCIEDADE EMPRESÁRIA LIMITADA UNIPESSOAL**

**______ (nome empresarial do empresário individual)**
**CNPJ ______ – NIRE ______**

**______ (nome do empresário)**, brasileiro(a), empresário(a), ______ (estado civil), nascido(a) em __/__/____, inscrito(a) no CPF ______, portador(a) da Carteira Nacional de Habilitação nº ______ emitida pelo DETRAN/__, residente e domiciliado(a) na ______ (endereço completo), CEP ______.

**EMPRESÁRIO INDIVIDUAL** inscrito na Junta Comercial do Paraná sob o NIRE ______ e sob o nome ______, inscrito no CNPJ ______, com sede na ______ (endereço completo), CEP ______.

Conforme previsto em Lei nº 10.406/2002, resolve alterar e transformar o seu registro de empresário individual em **SOCIEDADE EMPRESÁRIA LIMITADA UNIPESSOAL**, mediante as cláusulas e condições seguintes:

**CLÁUSULA PRIMEIRA – DA ALTERAÇÃO DA NATUREZA JURÍDICA E DO NOME EMPRESARIAL:** Fica transformada a natureza jurídica deste empresário individual em sociedade empresária limitada. Em virtude da transformação, passa a adotar o nome empresarial ______ LTDA.

**CLÁUSULA SEGUNDA – DO CAPITAL SOCIAL:** O acervo deste empresário individual, no valor de R$ ______ (______ reais), passa a constituir o capital social dessa sociedade, totalizando ______ (______) quotas, no valor nominal de R$ 1,00 (hum real) cada uma, ficando distribuído da seguinte forma:

| Nome | Quotas | % | R$ |
|---|---|---|---|
| ______ | ______ | 100% | R$ ______ |
| Total | ______ | 100% | R$ ______ |

**CLÁUSULA TERCEIRA:** Altera nesse ato o enquadramento, passando a ser enquadrada como Empresa de Pequeno Porte (EPP) de acordo com os termos da Lei Complementar n. 123 de 14/12/2006 e que não se enquadra em qualquer das hipóteses de exclusão relacionadas no art. 3º da mencionada lei. (art. 3º, II, LC nº 123, de 2006).

**CLÁUSULA QUARTA:** Altera nesse ato as atividades para:

- ______ (código CNAE) – ______ (descrição da atividade)
- ______ (código CNAE) – ______ (descrição da atividade)
- ______ (código CNAE) – ______ (descrição da atividade)

**CLÁUSULA QUINTA:** Diante das alterações das atividades citadas anteriormente, o objeto social passa a ser:

______ (descrição das atividades)

**CLÁUSULA SEXTA:** Em consequência das alterações, resolve o(a) sócio(a) transcrever o contrato social de constituição por transformação:

**CONTRATO SOCIAL DE CONSTITUIÇÃO POR TRANSFORMAÇÃO**
**______ LTDA**
**CNPJ ______**

**______ (nome do sócio)**, brasileiro(a), empresário(a), ______ (estado civil), nascido(a) em __/__/____, inscrito(a) no CPF ______, portador(a) da Carteira Nacional de Habilitação nº ______ emitida pelo DETRAN/__, residente e domiciliado(a) na ______ (endereço completo), CEP ______.

**CLÁUSULA PRIMEIRA – DO NOME EMPRESARIAL:** A sociedade adota como nome empresarial: ______ LTDA.

**CLÁUSULA SEGUNDA – DO ENDEREÇO:** A sociedade tem seu endereço na ______ (endereço completo), CEP ______.

**CLÁUSULA TERCEIRA – DO OBJETO SOCIAL:** A sociedade tem por objeto social o exercício das seguintes atividades:

______ (descrição das atividades)

**CLÁUSULA QUARTA – DO INÍCIO DAS ATIVIDADES E DO PRAZO DE DURAÇÃO:** A sociedade iniciou suas atividades em __/__/____ e seu prazo de duração é por tempo indeterminado.

**CLÁUSULA QUINTA – DO CAPITAL SOCIAL:** O capital social da empresa, que é de R$ ______ (______ reais), dividido em ______ (______) quotas, totalmente integralizadas em moeda corrente do país, é distribuído da seguinte forma:

| Nome | Quotas | % | R$ |
|---|---|---|---|
| ______ | ______ | 100% | R$ ______ |
| Total | ______ | 100% | R$ ______ |

**CLÁUSULA SEXTA – DA ADMINISTRAÇÃO:** A administração da sociedade será exercida pelo(a) sócio(a) ______, que representará legalmente a sociedade e poderá praticar todo e qualquer ato de gestão pertinente ao objeto social.

**PARÁGRAFO PRIMEIRO:** Não constituindo o objeto social, a alienação ou a oneração de bens imóveis depende de autorização da maioria.

**PARÁGRAFO SEGUNDO:** O(A) sócio(a) administrador(a) responde pelo cumprimento de todos os atos previstos nos artigos 1.010 da Lei 10.406/2002.

**PARÁGRAFO TERCEIRO:** O(A) sócio(a) administrador(a) declara, sob as penas da lei, que não está impedido(a) de exercer a administração da sociedade, por lei especial, ou em virtude de condenação criminal, ou por se encontrar sob os efeitos dela, a pena que vede, ainda que temporariamente, o acesso a cargos públicos; ou por crime falimentar, de prevaricação, peita ou suborno, concussão, peculato, ou contra a economia popular, contra o sistema financeiro nacional, contra normas de defesa da concorrência, contra as relações de consumo, fé pública, ou a propriedade.

**CLÁUSULA SÉTIMA – DO PRÓ-LABORE:** O(A) sócio(a) poderá fixar uma retirada mensal, a título de pró-labore, para o(a) sócio(a) administrador(a), observando as disposições regulamentares pertinentes.

**CLÁUSULA OITAVA – DA DISTRIBUIÇÃO DE LUCROS:** A sociedade poderá levantar balanços intermediários ou intercalares e distribuir lucros evidenciados nos mesmos.

**CLÁUSULA NONA – DO PORTE EMPRESARIAL:** A sociedade declara, para os fins do artigo 3º da lei Federal nº 123/2006, que se enquadra na situação de EMPRESA DE PEQUENO PORTE - EPP, o valor da receita bruta anual não excede o limite fixado no inciso I do artigo 3º da Lei Federal nº 123/2006; e que não se enquadra em qualquer das hipóteses da exclusão relacionadas no artigo 3º da mencionada lei. [A VALIDAR: a cláusula declara EPP, mas cita o inciso I do art. 3º, que é o limite da microempresa; a Cláusula Terceira da alteração cita o inciso II]

**CLÁUSULA DÉCIMA – DO FORO:** Fica eleito o Foro da Comarca de Curitiba - Paraná, para qualquer ação fundada neste contrato, renunciando-se a qualquer outro por muito especial que seja.

E por estarem em perfeito acordo, em tudo que neste instrumento particular, assinam o presente instrumento em uma única via que será destinada ao registro e arquivamento na Junta Comercial do Estado do Paraná.

______, __ de ______ de ____.

______________________________
**______ (nome do sócio)**

**Versão em PDF:** (anexo no Notion)

> **Controle:** Revisar: a cláusula do porte está a validar · dados reais tarjados no PDF · Aula 10 (Societário)
