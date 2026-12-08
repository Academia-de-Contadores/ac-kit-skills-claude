---
codigo: FIS-38
titulo: "POP | Assinatura de documentos com certificado digital"
departamento: Fiscal
skill_executora: ac-fiscal
nivel: E0
onda: 3
fonte_notion: 1ca5eecff008820e8c2001eeec249aee
status: rascunho-convertido
ficha:
  versao_ficha: 2
  gatilho: "sempre que um documento em PDF precisar ser assinado com certificado digital; o original faz parte do checklist de onboarding"
  aplica_a:
    periodicidade: sob_demanda
    meses: []
    dia_limite: null
    regimes: []
    condicoes: []
  entradas:
    - documento: "arquivo PDF a assinar, final e já conferido"
      origem: escritorio
      formato: PDF
      obrigatorio: true
      muda_resultado: true
    - documento: "indicação de quem assina (sócio ou escritório) e em que campo"
      origem: contadora
      formato: texto
      obrigatorio: true
      muda_resultado: true
    - documento: "certificado digital válido instalado no computador da contadora (nunca enviar o arquivo ou a senha do certificado)"
      origem: contadora
      formato: "certificado instalado no computador da contadora"
      obrigatorio: true
      muda_resultado: false
    - documento: "pasta do cliente para salvar o arquivo assinado"
      origem: escritorio
      formato: pasta
      obrigatorio: true
      muda_resultado: false
  entrevista:
    - "quem assina o documento?"
    - "o PDF é a versão final?"
    - "o certificado é do sócio, do escritório ou do cliente?"
    - "o documento exige assinatura de mais de uma pessoa?"
  pare_se:
    - "o PDF não é a versão final ou tem dado em branco"
    - "o certificado está vencido ou é de outra pessoa que a esperada"
    - "o documento é contrato ou procuração e a contadora ainda não conferiu o texto"
    - "seria preciso receber a senha ou o arquivo do certificado"
  fontes: []
  fontes_nao_se_aplica: "operação de software do escritório (assinar PDF com certificado no Adobe Acrobat); não há regra legal a citar no passo a passo"
  calculo:
    script: null
    dados: []
    descricao: "não se aplica"
  meio:
    tipo: checklist
    caminho: "checklists/FIS-38.md"
  preparo:
    - item: pasta_escritorio
      para: "ler o PDF final a assinar e guardar o assinado na pasta do cliente"
    - item: dado
      para: "PDF final a assinar e quem assina"
      como_obter: "a contadora indica o arquivo final na pasta do cliente e o campo da assinatura"
  entrega: "PDF final conferido e pronto para assinar, com o campo da assinatura indicado e o nome do arquivo padronizado; a assinatura com o certificado é feita pela contadora no Adobe Acrobat DC, e o envio só depois do ok"
  ato_externo: false
  gate_humano: "a contadora aprova antes de qualquer envio, emissão, transmissão ou pagamento"
  evidencia:
    - "arquivo assinado salvo na pasta do cliente com o painel de assinatura válido, nome padronizado e data"
  reverificar_em: null
  casos_de_borda:
    - "documento com mais de um signatário"
    - "certificado A3 em token"
    - "PDF protegido ou escaneado"
    - "documento que exige assinatura do cliente, não do escritório"
    - "assinatura sem bloquear o documento"
  caso_teste: "evaluations/casos/FIS-38.md"
  passa_para: "FIS-39 e FIS-40 (checklist de entrada do cliente) ou o POP que pediu a assinatura"
  executora: ac-fiscal
  conferido_por: pendente
  a_conferir: [aplica_a, entradas, entrevista, pare_se, fontes, fontes_nao_se_aplica, calculo, meio, preparo, entrega, evidencia, casos_de_borda, caso_teste, passa_para]
---

# FIS-38 · POP | Assinatura de documentos com certificado digital

> **Como a IA ajuda neste POP:** a IA confere se o PDF é a versão final, sem campo em branco, indica o campo da assinatura e padroniza o nome do arquivo. A assinatura com o certificado é feita pela contadora no Adobe Acrobat; a IA nunca recebe o arquivo nem a senha do certificado.

## Passo a passo (texto do POP da Day)

> **Objetivo:** assinar um arquivo em PDF com o certificado digital, pelo Adobe Acrobat DC.

### Informações do processo

- **Processo:** Assinatura de documentos em PDF com certificado digital
- **Departamento:** Fiscal (também usado pela Legalização)
- **Tipo:** POP (passo a passo) · **Recorrência:** Por demanda
- **Quando usar:** sempre que um documento em PDF precisar ser assinado com certificado digital; o original faz parte do checklist de onboarding
- **Sistemas e portais:** Adobe Acrobat DC e certificado digital instalado no computador
- **Fonte:** PDF - MANUAL ASSINATURA DE CERTIFICADO DIGITAL.pdf · Contabilidade Estruturada, Aula 12 (Fiscal parte 1); o mesmo arquivo nas Aulas 10 (Societário) e 16 (Legalização e mapeamento, como PDF - POP MANUAL DE ASSINATURA DE CERTIFICADO DIGITAL.pdf); MANUAL\_ASSINATURA\_DE\_CERTIFICADO\_DIGITAL.pdf · POP do Fiscal que já estava no Notion

---

### Passo a passo

1. Ter o certificado digital no seu computador.
2. Ir na pasta onde está o arquivo em PDF → clicar com o botão direito do mouse → **Abrir com** → **Adobe Acrobat DC**.
3. Com o arquivo aberto, clicar em **Ferramentas**.
4. Em **Ferramentas**, clicar em **Certificados** → **Abrir**.
5. Clicar em **Assinar Digitalmente**: o mouse vira uma setinha para você inserir o quadrado de onde quer colocar a assinatura.
6. Com o mouse, fazer o quadrado onde quer inserir a assinatura.
7. Na janela **Assinar com uma ID digital**, escolher o certificado digital que se refere ao documento → selecioná-lo → **Continuar**.
8. Conferir os dados do certificado na janela **Assinar como** (nela aparecem a aparência da assinatura, a opção **Bloquear o documento depois de assinar** e os botões **Voltar** e **Assinar**).
9. Salvar o arquivo. Finalizado.

---

> **Critério de conclusão:** o arquivo assinado com o certificado digital foi salvo.

### Versão em PDF

(anexo no Notion)

> **Controle:** Pronto · dados reais tarjados no PDF · Aula 12 (Fiscal parte 1); cópias nas Aulas 10 (Societário) e 16 (Legalização e mapeamento)
