# Processo de conciliação

## Sequência

1. Inventariar documentos e confirmar o período.
2. Extrair todas as páginas e preservar a origem de cada movimento.
3. Normalizar datas, sinais, valores e descrições.
4. Detectar duplicidades, campos inválidos e páginas ausentes.
5. Cruzar descrições com contas existentes.
6. Separar ambiguidades e documentos necessários.
7. Demonstrar `saldo inicial + entradas - saídas = saldo final`.
8. Gerar e renderizar o XLSX.
9. Gerar o OFX e reconciliá-lo com a origem normalizada.
10. Submeter classificação e importação ao contador.

## Fontes internas

- `CE-FONTE-DAY-0004`, seção “Conciliação Bancária”: conferir saldo inicial, movimentos, aplicações, resgates, tarifas, PIX/TED, boletos, cartões e antecipações.
- `CE-PROC-CON-0009`: conferir extratos de todas as contas, documentos complementares, transferências, empréstimos, capital e retiradas de sócios antes do fechamento.
- `CE-PROC-CON-0006/0007`: lançamentos exigem critério contábil e revisão.

## Situações que exigem pergunta

- transferências entre contas próprias;
- movimentos de sócios;
- empréstimos, aportes e retiradas;
- estornos e devoluções;
- recebimentos agrupados;
- pagamentos sem favorecido;
- tarifas, aplicações e resgates;
- lançamentos potencialmente duplicados.

Para cada pendência, registrar data, descrição, valor, dúvida, documento necessário e responsável pela resposta.
