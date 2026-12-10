---
codigo: SOC-23
titulo: "Fluxo | Entrada de cliente por abertura de empresa"
departamento: Societário
skill_executora: ac-entrada-clientes
nivel: E2
onda: 1
fonte_notion: 2b95eecf-f008-824e-b6bc-01d03b69e01f
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "Na entrada de um cliente que vai abrir empresa com o escritório"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "termo de aprovação SOC-11 aceito"
      origem: escritorio
      formato: pdf
      obrigatorio: true
      muda_resultado: false
    - documento: "regime tributário definido pela contadora antes da abertura (regra de 01/12/2025: o regime vem antes do CNPJ)"
      origem: contadora
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: "contrato social registrado e cartão CNPJ"
      origem: escritorio
      formato: pdf
      obrigatorio: true
      muda_resultado: true
    - documento: "e-CPF e e-CNPJ ou forma de assinar"
      origem: cliente
      formato: texto
      obrigatorio: true
      muda_resultado: false
    - documento: "dados dos sócios e do endereço"
      origem: cliente
      formato: "ficha da abertura"
      obrigatorio: true
      muda_resultado: false
    - documento: "valor do honorário e contrato de prestação de serviços"
      origem: escritorio
      formato: pdf
      obrigatorio: true
      muda_resultado: false
    - documento: "capital social e comprovante de integralização"
      origem: cliente
      formato: pdf
      obrigatorio: false
      muda_resultado: false
    - documento: "pró-labore previsto, funcionários e quem emite as notas"
      origem: contadora
      formato: "modelos/entrada-cliente-decisoes.exemplo.md"
      obrigatorio: true
      muda_resultado: true
    - documento: "taxas, licenças e alvará"
      origem: cliente
      formato: pdf
      obrigatorio: false
      muda_resultado: false
  entrevista:
    - "o regime já foi definido? No Simples, o IBS e a CBS vão dentro do DAS ou no regime regular?"
    - "tem pró-labore e de quanto?"
    - "tem funcionários?"
    - "quem vai emitir as notas, o escritório ou o cliente?"
    - "a atividade exige licença ou cadastro estadual para nota?"
  pare_se:
    - "regime não definido"
    - "cliente do Simples sem decisão da contadora sobre IBS e CBS dentro do Simples ou no regime regular (CNPJ de 31/10 a 31/12/2026 decide na abertura; daí em diante, conferir o prazo do semestre no ato do CGSN)"
    - "CNPJ ainda não emitido"
    - "processo da Junta com exigência"
    - "licenciamento ou alvará pendente"
    - "cliente sem forma de assinar"
    - "qualquer cadastro em portal sem o ok da contadora"
  fontes:
    - id: "societario:RFB-11"
      sustenta: "deferimento na Junta não gera mais o CNPJ sozinho: a empresa entra no MAT e escolhe o regime na inscrição, por isso o regime vem antes do CNPJ"
      vigencia: "novembro de 2025"
    - id: "comum:RFB-22"
      sustenta: "Res. CGSN 183/2025: opção pelo Simples Nacional junto à inscrição no CNPJ"
      vigencia: "26/09/2025, DOU 13/10/2025"
    - id: "comum:FED-57"
      sustenta: "Res. CGSN 194/2026 (altera a 186/2026): opção pelo regime regular de IBS e CBS no Simples, com prazo geral para 2027 até 30/10/2026 e regra própria para CNPJ de 31/10 a 31/12/2026"
      vigencia: "DOU 28/09/2026"
    - id: "comum:RFB-28"
      sustenta: "IN RFB 2.320/2026: a procuração do e-CAC virou autorização de acesso, concedida pelo cliente e validada pela contadora (passo 9, pelo SOC-18)"
      vigencia: "DOU 09/04/2026"
  fontes_nao_se_aplica: null
  calculo:
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: modelo
    caminho: "modelos/SOC-23-painel-entrada-abertura.md"
  preparo:
    - item: pasta_escritorio
      para: "ler o pacote do SOC-12 e guardar o painel e o pacote em Clientes/<cliente>/<AAAA-MM>/SOC-23/"
    - item: cadastro_cliente
      para: "saber razão social, CNPJ, município, sócios e contato do cliente"
    - item: dado
      para: "decisões da contadora: regime, início das atividades, pró-labore, funcionários, quem emite as notas e responsáveis"
      modelo: "modelos/entrada-cliente-decisoes.exemplo.md"
    - item: dado
      para: "contrato social registrado e cartão CNPJ"
      como_obter: "pacote do SOC-12 (contrato registrado baixado do Empresa Fácil) e consulta pública do CNPJ na Receita Federal"
  entrega: "painel de entrada executado nas seis áreas (societário, financeiro, fiscal, contábil, DP, gestão), com o que está feito, o que depende de quem e prazo; mensagens prontas (boas-vindas, orientação de pró-labore e Simples), ficha de cadastro do Domínio e do Asaas pronta para digitar e linha da planilha de acessos; cadastros nos sistemas e portais só depois do ok da contadora"
  ato_externo: true
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "painel salvo na ficha do cliente no Notion, com cada área marcada e as datas de saída"
  reverificar_em: "2027-05-31"
  casos_de_borda:
    - "cliente sem funcionário e com movimento zerado"
    - "cliente com comércio (cadastro na Receita Estadual)"
    - "município sem emissor de nota padrão"
    - "sócio sem certificado"
    - "atraso no registro da Junta"
  caso_teste: "evaluations/casos/SOC-23.md"
  passa_para: "Financeiro, Fiscal, Contábil, Departamento Pessoal e Gestão (cada área tem sua seção no fluxo)"
  executora: ac-entrada-clientes
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, fontes, meio, preparo, entrega, reverificar_em, caso_teste]
---

# SOC-23 · Fluxo | Entrada de cliente por abertura de empresa

> **Atualização de legislação (30/11/2026):** Desde 01/12/2025, para emitir o CNPJ é preciso escolher antes o regime tributário, e a opção pelo Simples Nacional é feita no mesmo fluxo. Por isso a definição do regime vem antes da abertura.

> **Atualização de legislação (10/12/2026):** a "procuração" do passo 9 agora é a autorização de acesso da IN RFB 2.320/2026, pelo SOC-18 (`comum:RFB-28`). Cliente do Simples decide com a contadora se o IBS e a CBS vão dentro do DAS ou no regime regular (Res. CGSN 194/2026, `comum:FED-57`).

> **Como a IA ajuda neste POP:** preenche o painel das seis áreas com o modelo `modelos/SOC-23-painel-entrada-abertura.md`, monta a ficha de cadastro do Domínio e do Asaas e a linha da planilha de acessos (sem senha) e prepara as mensagens. Cadastros, envios e cobrança só com o ok da contadora. MAT, e-CAC, eSocial e DCTFWeb ficam com a contadora, sem robô. Os passos de outros POPs seguem cada POP (SOC-11, SOC-12, SOC-18).

## Passo a passo (texto do POP da Day)

> **Objetivo:** mostrar, departamento por departamento, as etapas de entrada de um cliente que vai abrir empresa, com as decisões que mudam o caminho.

**Processo:** Fluxograma de entrada do cliente: abertura
**Departamento:** Legalização (o fluxo tem uma coluna para cada área: Societário, Financeiro, Fiscal, Contábil, Departamento Pessoal e Gestão)
**Tipo:** Fluxograma · **Recorrência:** Entrada de cliente
**Quando usar:** na entrada de um cliente que vai abrir empresa com o escritório
**Sistemas e portais:** WhatsApp, Notion, certificados digitais (e-CPF/e-CNPJ), Empresa Fácil, Simples Nacional, prefeitura (NFS-e), Receita Estadual, planilha de acessos, servidor voecloud, Asaas, Domínio, Portal do Cliente, SIEG HUB, SIEG IRIS, Busca NF-e, eSocial e DCTFWeb
**Fonte:** PDF - FLUXOGRAMA ENTRADA DO CLIENTE ABERTURA.pdf · Contabilidade Estruturada, Aula 16 (Legalização e mapeamento)

---

### 1. Societário

1. Abrir grupo no WhatsApp com os sócios e dar as boas-vindas (mensagem pronta dentro do Notion)
2. Preparar o termo de aprovação (tem dentro do Notion)
3. Fazer a consulta de viabilidade
4. Explicar e oferecer o certificado digital e-CPF dos sócios
5. Preencher o DBE – FCN
6. Fazer o contrato social
7. Emitir as taxas para pagamento
8. Protocolar o processo no Empresa Fácil
9. Pedir ao cliente a autorização de acesso para a Soluconte e para a Dayane Borges (SOC-18) e validar
10. Solicitar a opção pelo Simples Nacional (e, com a contadora, decidir se o IBS e a CBS vão dentro do Simples ou no regime regular)
11. Enviar taxas e certificados do Corpo de Bombeiros, taxas de licenciamento e alvará
12. Confeccionar o contrato de prestação de serviços contábeis
13. Inserir os acessos na planilha de acessos e no Notion
14. Disponibilizar os documentos no servidor (voecloud)
15. Explicar e oferecer o certificado digital e-CNPJ
16. Fazer o cadastro na prefeitura para a emissão de NFS-e

---

### 2. Financeiro

1. Cadastrar o cliente para cobrança no Asaas
2. Colocar na previsão orçamentária do escritório
3. Conferir o contrato de prestação de serviços
4. Emitir boletos, quando necessário

---

### 3. Fiscal

1. Cadastrar a empresa no sistema Domínio
2. Cadastrar e liberar o Portal do Cliente
3. Avisar o Societário para disponibilizar a documentação no Portal do Cliente
4. Cadastrar o certificado digital no SIEG HUB, no SIEG IRIS e na Busca NF-e
5. Cadastrar na Receita Estadual, de acordo com o estado do cliente, para emissão de NF
6. Depois desse cadastro, o fluxo se divide em duas perguntas:
   - **As notas serão emitidas pela Soluconte?**
     - Sim → disponibilizar a planilha de notas para emissão
     - Não
   - **Será enviada guia de MEI de terceiros?** Sim ou Não

---

### 4. Contábil

1. Inserir o certificado digital e-CNPJ no SIEG e na Busca NF-e
2. Inserir o lançamento de capital social no sistema Domínio
3. Explicar a planilha de despesas para o cliente e disponibilizar

---

### 5. Departamento Pessoal

1. Parametrizar no sistema Domínio
2. Enviar os dados iniciais ao eSocial
3. Transmitir a DCTFWeb da competência de abertura da empresa
4. Verificar se terá pró-labore
5. Inserir o cliente no Notion e na listagem correspondente (zerados, pró-labore fixo, fator R ou folha com funcionários)
6. Caso tenha funcionários, inserir as particularidades no Notion
7. Disponibilizar a documentação física para o arquivo e no servidor (voecloud)
8. Verificar se a Soluconte irá fazer os contratos de serviços de terceiros:
   - Sim
   - Não → verificar a possibilidade de oferecer modelo de contrato em Word

---

### 6. Gestão

1. Analisar a tributação e orientar a equipe
2. Colocar na planilha de clientes
3. Verificar se foi passada a orientação sobre pró-labore
4. Verificar se foi passada a orientação sobre Simples Nacional e notas
5. Verificar se no Portal do Cliente consta o licenciamento

**Versão em PDF:** (anexo no Notion)

> **Controle:** Pronto · Aula 16 (Legalização e mapeamento)
