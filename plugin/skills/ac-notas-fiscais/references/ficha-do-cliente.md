# Ficha do cliente: campos obrigatórios para emitir

A nota só entra no lote se todos os campos abaixo existirem na ficha (Notion)
ou vierem aprovados pela contadora no próprio lote.

| Campo | Exemplo fictício | Quem define |
|---|---|---|
| Portal | Emissor Nacional / MEI / Curitiba / SJP / NFA-e PR | contadora |
| Regime | Simples (ME/EPP), MEI, não optante | contadora |
| Município da sede | Curitiba/PR | cadastro |
| Código de tributação nacional por serviço | 01.07.01 | contadora ou `ac-fiscal` |
| NBS por serviço | 1.1501.30.00 | contadora ou `ac-fiscal` |
| Alíquota de ISS no Simples | 2,01% | apuração do mês |
| Retenções usuais por tomador | ISS retido pelo tomador X | contadora |
| Tomadores recorrentes | CNPJ, razão social, e-mail | cliente |
| Descrição padrão | "Serviço de suporte técnico em TI, competência MM/AAAA" | cliente + contadora |
| Pasta de evidência | Clientes/<cliente>/<AAAA-MM>/notas/ | escritório |

Faltou campo: a linha sai do lote com o motivo "falta <campo> na ficha".

A ficha completa da empresa fictícia, no formato que `scripts/montar_lote.py`
lê, está em `modelos/ficha-cliente.exemplo.json`. O NBS do exemplo segue a
correlação do Anexo VIII v1.02.00 para o item 01.07 (`fiscal:FIS-KB-025`);
com `--anexo-viii`, o script avisa quando o NBS da ficha não aparece no anexo
para o item do código de tributação. Isso vira pergunta, nunca troca de NBS.
