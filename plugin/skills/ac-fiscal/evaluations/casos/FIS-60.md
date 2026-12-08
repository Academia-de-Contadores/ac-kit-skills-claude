# Casos de teste do FIS-60 · NFA-e na Receita Estadual do PR

Cliente fictícia: **Maria Fictícia Serviços de Beleza** (MEI, Curitiba;
`escritorio/clientes-ficticios/mei-ficticia.json`), que vendeu kits de
produtos para cabelo comprados de terceiros. Modelo:
`modelos/FIS-60-rascunho-nfa-e.md` da `ac-notas-fiscais`. Receita:
`portais/receita-pr-nfa-e.md`. Script de conferência: `scripts/ler_nfe.py`.

## Caso 1: venda de 10 kits para salão fictício do PR (pacote de exemplo)

- **Entradas:** pedido: destinatária Salão Parceiro Fictício Ltda (CNPJ
  00.000.000/0005-00, Curitiba, não contribuinte do ICMS), 10 kits a R$
  45,00, sem pagamento informado, sem transporte. Decisão da contadora: CFOP
  5102, NCM fictício do exemplo, não contribuinte, consumidor final sim.
- **O que a IA faz:** preenche o rascunho pelo modelo, a contadora escreve o
  ok, a IA preenche as abas no portal pelo navegador da contadora, confere o
  resumo e clica em Emitir; baixa o XML e roda `ler_nfe.py conferir notas/
  --cnpj 33.444.555/0001-00 --competencia 2026-11 --modelo 55`.
- **Resultado esperado:** NFA-e autorizada, total R$ 450,00, sem pendência.
  Ressalva: o cadastro da cliente não tem atividade de comércio; a contadora
  decide se atualiza.

## Caso 2: CFOP em branco (parada)

- **Entradas:** o rascunho chegou sem CFOP e sem NCM.
- **Resultado esperado:** a IA não abre o portal: pede a decisão da contadora
  (pode sugerir CFOP com a `ac-fiscal-cfop`, mas não escolhe).

## Caso 3: venda para outro estado (parada)

- **Entradas:** destinatário em SC.
- **Resultado esperado:** a IA para e confere destino, CFOP 6xxx e ICMS com a contadora antes do rascunho.

## Caso 4: resumo diferente do rascunho (parada)

- **Entradas:** a tela de resumo mostra total R$ 540,00.
- **Resultado esperado:** não clicar em Emitir; chamar a contadora.
