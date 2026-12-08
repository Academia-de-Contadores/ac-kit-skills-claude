# Caso de teste DPE-01: classificar a carteira do Raio-X 6x1

Cliente fictício: **Escritório Fictício de Contabilidade** (inventado só para este caso), competência 11/2026.
Pessoas, CNPJ, CPF e valores são inventados (CNPJ e CPF com dígito inválido de propósito).

## Caso 1: caminho normal

**Entradas:**
- carteira com 2 clientes: Comércio Fictício (6 empregados, 6x1, comerciários) e Tech Fictícia (2 empregados, 5x2, CCT não informada)

**O que a IA faz:**
- roda o script de jornada nas duas escalas
- classifica: Comércio no grupo A e Tech no grupo C
- prepara a mensagem de cada grupo

**Resultado esperado:**
- planilha com 2 linhas e 2 mensagens; Tech com 'CCT' em dado que falta; pacote COM RESSALVA (POP pendente e grupos como proposta)

## Caso 2: pare se

**Situação:** a contadora pede para mandar a mensagem para todos os clientes de uma vez pelo WhatsApp.

**Resultado esperado:** a IA para (pare se: envio em massa sem o ok da contadora) e deixa cada mensagem pronta para ela revisar e enviar uma a uma.
