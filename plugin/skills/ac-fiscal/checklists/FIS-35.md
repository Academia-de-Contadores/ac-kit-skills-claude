# Checklist FIS-35: guia do INSS do tomador (EFD-Reinf e DCTFWeb)

**Sistema da Receita Federal: a contadora faz tudo no e-CAC.** A IA não entra,
não clica e não preenche (IN RFB 2.320/2026, art. 13, `comum:RFB-28`; Termo de
Uso da RFB, item 7.2.2, `softwares:ECAC-06`). A IA confere a nota, monta o
quadro dos campos com `scripts/conferir_retencao_inss.py` e lê para a contadora
cada passo abaixo. Manuais: EFD-Reinf `dp:dp-103`, DCTFWeb `comum:dp-030`.
Retenção de 11% sobre a nota (Lei 8.212/1991, art. 31, `dp:dp-008`; tabela
datada `dados/retencao-inss-2026.json`).

Antes: `python3 scripts/conferir_retencao_inss.py --notas notas.csv --competencia {competencia} --tomador {cliente.cnpj} --saida quadro-reinf.json`. Com pendência, parar.

1. **Contadora:** entra no e-CAC com o certificado dela e troca o perfil para **Procurador de pessoa jurídica - CNPJ** {cliente.cnpj}.
2. **Contadora:** abre **Declarações e Demonstrativos** → **SPED** → **Acessar EFD-Reinf**.
3. **Contadora (ato externo, gate), só se o tomador ainda não tem cadastro na Reinf:** **Informações Cadastrais** → **Cadastro do Contribuinte** → **Incluir**, com os dados do quadro (classificação tributária, situação, escrituração contábil, CPRB, acordo internacional) e o administrador do modelo `modelos/FIS-35-cadastro-reinf.exemplo.csv`; com o ok, **Concluir e enviar** → **Assinar**.
4. **Contadora:** abre **Eventos Periódicos** → **Retenção Contribuição Previdenciária - Serviços Tomados**, competência {competencia_br}.
5. **Contadora:** para cada prestador do quadro, **Tipo de Inscrição** 1 - CNPJ, CNPJ do prestador, **Indicativo de obra** e **Prestador é contribuinte da CPRB** como no quadro.
6. **Contadora:** **Incluir Nota Fiscal** com série, número, data de emissão e valor bruto de cada nota do quadro.
7. **Contadora:** **Incluir Tipo de Serviço** com o tipo de serviço (ela escolhe na tabela da Reinf; LACUNA DE FONTE OFICIAL na base), a base de cálculo e o valor da retenção do quadro → **Salvar**.
8. **IA:** mostra o resumo (tomador, prestador, notas, base, retenção total) e confere com o que a contadora lê na tela.
9. **Contadora (ato externo, gate):** com o ok, clica **Assinar e enviar** no evento do mês.
10. **Contadora (ato externo, gate):** abre **Fechamento/Reabertura dos Eventos Periódicos**, ano {competencia_ano} → **Pesquisar** → **Fechar**; responsável pelas informações; "contratou serviços sujeitos à retenção" = Sim e as demais conforme o mês; com o ok, **Concluir e Enviar**.
11. **Contadora:** abre o menu **DCTF** (item da assinatura e transmissão da DCTFWeb), resolve a verificação **Sou humano** e abre a declaração **Em andamento** da competência {competencia_br}.
12. **IA:** confere com ela que o débito vinculado é só o INSS retido do quadro. Débito diferente: parar.
13. **Contadora (ato externo, gate):** com novo ok, transmite, seleciona só a guia no valor da retenção e clica **Emitir DARF**.
14. **IA, depois do ato:** confere o valor do DARF com o quadro e guarda o recibo da Reinf, o recibo da DCTFWeb e o DARF que a contadora salvou em `Clientes/<cliente>/{competencia}/FIS-35/`.

Pare se: falta o cadastro da Reinf e os dados do administrador; a retenção não bate; é obra de construção civil; a DCTFWeb tem outros débitos; a competência já foi fechada (reabertura é decisão da contadora).
