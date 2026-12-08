# Checklist FIS-73: DARF da parcela do parcelamento da Lei 12.996/2014 no e-CAC

**Sistema da Receita Federal: a contadora faz tudo.** A IA não entra no e-CAC
(IN RFB 2.320/2026, art. 13, `comum:RFB-28`; Termo de Uso da RFB, item 7.2.2,
`softwares:ECAC-06`). Serviço de parcelamento pelo nome na lista do e-CAC
(`softwares:ECAC-04`). **LACUNA DE FONTE OFICIAL:** a Lei 12.996/2014 e as
regras de rescisão não estão na base; o aviso de rescisão vem da tela.

Antes: `python3 scripts/controle_parcelas.py conferir --parcelas parcelas.csv --mes {competencia} --negociacao <número>` (modelo `modelos/FIS-69-parcelas.exemplo.csv`). Parcela vencida sem pagamento: parar.

1. **Contadora:** entra no e-CAC pelo acesso do procurador e muda o perfil para {cliente.cnpj}, ou entra no acesso da empresa.
2. **Contadora:** abre **Pagamentos e Parcelamentos** → **Pagamento/Parcelamento Lei 12.996/14 - débitos até 31/12/2013** (bloco **Parcelamentos Especiais**).
3. **Contadora:** clica no item do DARF e escolhe a modalidade da tabela de controle (por exemplo **Previdenciários**, em débitos administrados pela PGFN).
4. **Contadora:** lê para a IA o aviso de rescisão da tela.
5. **Contadora:** clica **Darf para Parcela Mensal** (antecipação só com decisão dela, fora deste checklist).
6. **Contadora:** escolhe o mês {competencia_br} → **Continuar** e lê para a IA a parcela, o valor corrigido e o principal.
7. **IA:** confere com a tabela de controle. Valor do principal sem clareza: parar.
8. **Contadora (ato externo, gate):** com o ok, clica **Continuar** para emitir o DARF e salva o PDF em `Clientes/<cliente>/{competencia}/FIS-73/`.
9. **IA, depois do ato:** registra a guia com `python3 scripts/controle_parcelas.py registrar --parcelas parcelas.csv --negociacao <número> --parcela <n> --vencimento <data do DARF> --valor <valor do DARF>`.

Pare se: há parcela em atraso; o parcelamento não é o da Lei 12.996/2014; o valor do principal não está claro; a tela estiver diferente.
