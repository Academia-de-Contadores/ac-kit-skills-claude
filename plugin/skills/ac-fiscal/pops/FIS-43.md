---
codigo: FIS-43
titulo: "POP | Download e instalação do certificado digital e-CPF ou e-CNPJ"
departamento: Fiscal
skill_executora: ac-fiscal
nivel: E0
onda: 3
fonte_notion: ac65eecff008829d8f80812f95f6edb1
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "quando o certificado digital chegar por e-mail ou WhatsApp e precisar ser instalado na máquina"
  aplica_a:
    periodicidade: evento
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "arquivo do certificado recebido por e-mail ou WhatsApp (PFX ou P12)"
      origem: cliente
      formato: "PFX ou P12"
      obrigatorio: true
      muda_resultado: true
    - documento: "senha do certificado, que a contadora recebe da certificadora ou do cliente por canal seguro (não fica registrada nesta ficha)"
      origem: cliente
      formato: "senha recebida pela contadora por canal seguro (fora da IA)"
      obrigatorio: true
      muda_resultado: false
    - documento: "tipo e dono do certificado (e-CPF ou e-CNPJ, nome e validade)"
      origem: cliente
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: "computador e pasta de trabalho onde instalar"
      origem: contadora
      formato: texto
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "o certificado é e-CPF ou e-CNPJ e de quem?"
    - "qual a validade?"
    - "vai instalar para o usuário atual ou na máquina?"
    - "a senha veio por canal separado do arquivo?"
  pare_se:
    - "o certificado está vencido ou é de outra pessoa"
    - "a senha veio no mesmo e-mail do arquivo e não foi confirmada com o cliente"
    - "o certificado é A3 (token) e não arquivo"
    - "a instalação mostrar erro de senha ou de cadeia"
    - "seria preciso mandar o arquivo ou a senha a terceiros"
  fontes: []
  fontes_nao_se_aplica: "operação de software do escritório (instalar o certificado digital no computador); não há regra legal a citar no passo a passo"
  calculo:
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: checklist
    caminho: "checklists/FIS-43.md"
  preparo:
    - item: pasta_escritorio
      para: "atualizar a ficha de controle de certificados do escritório"
    - item: dado
      para: "ficha de controle de certificados: titular, tipo, validade, local de instalação e data"
      modelo: "modelos/FIS-43-controle-certificados.exemplo.csv"
  entrega: "certificado instalado e testado pela contadora no computador, com ficha de controle (titular, tipo, validade, local de instalação, data) e lembrete do vencimento 60 dias antes; a ficha nunca guarda a senha"
  ato_externo: false
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "mensagem A importação obteve êxito e ficha de controle de certificados atualizada com validade"
  reverificar_em: null
  casos_de_borda:
    - "certificado A3 em token ou cartão"
    - "certificado vencido na hora de assinar"
    - "senha esquecida"
    - "instalar em mais de um computador"
    - "certificado de cliente que fica só com a contadora"
  caso_teste: "evaluations/casos/FIS-43.md"
  passa_para: "FIS-38 (assinar PDF), FIS-40 (procuração), FIS-47 e os demais POPs que usam certificado"
  executora: ac-fiscal
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, fontes_nao_se_aplica, calculo, meio, preparo, entrega, evidencia, casos_de_borda, caso_teste, passa_para]
---

# FIS-43 · POP | Download e instalação do certificado digital e-CPF ou e-CNPJ

> **Como a IA ajuda neste POP:** a IA confere titular, tipo e validade do certificado, guia a contadora na instalação passo a passo e atualiza a ficha de controle com o lembrete de vencimento 60 dias antes. A instalação e a senha ficam com a contadora: a IA nunca pede, lê ou guarda a senha nem o arquivo do certificado.

## Passo a passo (texto do POP da Day)

> **Objetivo:** baixar e instalar no computador o certificado digital e-CPF ou e-CNPJ recebido por e-mail ou WhatsApp.

### Informações do processo

- **Processo:** Download e instalação do certificado digital (e-CPF ou e-CNPJ) no computador
- **Departamento:** Fiscal
- **Tipo:** POP (passo a passo) · **Recorrência:** Por demanda
- **Quando usar:** quando o certificado digital chegar por e-mail ou WhatsApp e precisar ser instalado na máquina
- **Sistemas e portais:** certificado digital (Assistente para Importação de Certificados); exemplo de uso no [gov.br](http://gov.br)
- **Fonte:** PDF - COMO BAIXAR CERTIFICADO DIGITAL.pdf · Contabilidade Estruturada, Aula 12 (Fiscal parte 1)

---

### Passo a passo

1. Depois de receber o certificado por e-mail ou WhatsApp, clicar em **Salvar** (**Salvar como...**) e guardar o arquivo na sua pasta de trabalho.
2. Ir na sua pasta de trabalho e clicar no arquivo até abrir na tela o **Assistente para Importação de Certificados** → clicar em **Avançar** em todas as etapas.
   - Na primeira tela, o print mostra o **Local do Repositório** com **Usuário Atual** marcado (a outra opção é **Máquina Local**).
3. Colocar a senha do arquivo na tela **Proteção de chave privada**.
   - A senha estará no final do arquivo ou será passada para você juntamente com o arquivo.
4. Pronto: aparece a mensagem **A importação obteve êxito** → **OK**. O arquivo está instalado no seu computador.

---

### Pontos de atenção

- O certificado não é um arquivo de abrir: ele somente é instalado na sua máquina. O arquivo fica com o ícone de certificado e com o nome que a certificadora deu a ele.
- Depois de instalado, quando for necessário usar o certificado para acessar alguma página do governo ou assinar algum documento, aparecerá na tela a opção de certificado digital. Por exemplo, no [gov.br](http://gov.br): **Seu certificado digital** → selecionar o seu certificado → **OK**.

> **Critério de conclusão:** apareceu a mensagem "A importação obteve êxito" e o certificado ficou instalado no computador.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · dados reais tarjados no PDF · Aula 12 (Fiscal parte 1)
