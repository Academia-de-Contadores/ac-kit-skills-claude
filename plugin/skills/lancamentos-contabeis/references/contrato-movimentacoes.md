# Contrato de movimentações

## Estrutura

```json
{
  "metadata": {
    "bank_id": "000",
    "branch_id": "0001",
    "account_id": "12345-6",
    "currency": "BRL",
    "start_date": "2026-04-01",
    "end_date": "2026-04-30",
    "opening_balance": "1000.00",
    "closing_balance": "1070.00",
    "expected_pdf_pages": [1, 2],
    "domain_import_validated": false,
    "human_review_approved": false,
    "reviewer": "Nome do contador"
  },
  "movements": [
    {
      "source_page": 1,
      "date": "2026-04-01",
      "description_original": "PIX RECEBIDO CLIENTE ALFA",
      "description_normalized": "PIX RECEBIDO CLIENTE ALFA",
      "document": "DOC-001",
      "amount": "100.00",
      "nature": "entrada",
      "account_code": "101",
      "account_name": "Duplicatas a receber - Cliente Alfa",
      "justification": "Correspondência explícita no plano",
      "confidence": "alto",
      "status": "conciliado",
      "pending_reason": ""
    }
  ]
}
```

## Regras

- Guardar identificadores de conta como texto.
- Usar `Decimal` para cálculos; nunca ponto flutuante binário.
- `amount > 0` exige `nature=entrada`.
- `amount < 0` exige `nature=saida`.
- `status=conciliado` exige `account_code` presente no plano.
- `status=pendente` exige motivo e não recebe código inventado.
- A chave de duplicidade usa data, valor, descrição normalizada e documento.
- `expected_pdf_pages` representa todas as páginas que deveriam ser processadas.
