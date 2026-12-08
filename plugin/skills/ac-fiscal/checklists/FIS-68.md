# Checklist FIS-68: certidão de débitos federais (CND)

**Serviço da Receita Federal e da PGFN: a contadora faz.** A IA não opera a
emissão nem o e-CAC (IN RFB 2.320/2026, art. 13, `comum:RFB-28`; Termo de Uso
da RFB, item 7.2.2, `softwares:ECAC-06`). Serviço gov.br da certidão conjunta
RFB e PGFN: `comum:RFB-30`. A validade se lê na própria certidão.

Antes: a IA lê o pedido (modelo `modelos/pedido-certidao.exemplo.csv`: CNPJ, motivo, data em que precisa valer).

1. **Contadora:** abre o serviço da certidão de pessoa jurídica (serviço gov.br `comum:RFB-30`).
2. **Contadora:** informa o CNPJ com 14 dígitos, {cliente.cnpj} → **Consultar**, e lê para a IA a tela de resultado.
3. **IA:** se a tela diz que as informações são insuficientes para a certidão pela internet, não há certidão: a contadora consulta as pendências no e-CAC e a IA registra o resultado como `insuficiente`.
4. **Contadora (ato externo):** se a certidão sai, ela clica para emitir e salva o PDF.
5. **IA, depois do ato:** lê no PDF o tipo (negativa ou positiva com efeito de negativa), o código de controle, a data e a validade.
6. **IA, depois do ato:** registra com `python3 scripts/controle_certidoes.py registrar --tipo cnd_federal --cnpj {cliente.cnpj} --resultado <negativa|efeito_negativa|positiva|insuficiente> --numero <código de controle> --emissao <data> --validade <data> --necessaria-em <data do pedido> --controle certidoes.json` e deixa pronta a mensagem ao cliente.
7. **Contadora (gate):** confere o registro e a mensagem e decide enviar a certidão ao cliente.

Pare se: a certidão não sai, sai positiva ou com efeito de negativa (a contadora avalia); o CNPJ não é encontrado; a validade vence antes da data de uso.
