---
pop: FIS-52
pop_conferido_por: pendente
skill: ac-irpf
cliente: "Cliente PF Fictício 1"
competencia: "2026-11"
gerado_em: "2026-11-30T23:55:44+00:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/clientes-irpf.csv"
    sha256: "90270e46a9ee57c8852642cb9edc5670701edef8644ee38bd9dffb2c00a1fc74"
    documento: "lista de clientes que vão declarar no exercício; o cliente entra no gov.br com ele mesmo ou a contadora usa procuração (nunca pedir login e senha do gov.br, apesar de o texto do POP original listar esse item)"
  - arquivo: "entradas/questionario-cliente-1.json"
    sha256: "51660a43307c325c13789656fa9d961bcfc8a1daa7d79deced1ccd6f6630cc75"
    documento: "questionário de triagem respondido pelo cliente"
produzidos: [triagem-cliente-1.json, triagem-cliente-1.md, lista-cliente-1.md, mensagem-pedido.md]
fontes:
  - id: "fiscal:FIS-KB-022"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-014"
    verificado_em: "2026-11-30"
  - id: "comum:RFB-28"
    verificado_em: "2026-11-30"
reverificar_em: "2027-02-01"
ressalvas:
  - "A lista corrige o POP original (sem pedido de senha do gov.br)"
  - "Obrigatoriedade do exercício 2027: LACUNA DE FONTE OFICIAL; a triagem não decide"
bloqueios: []
---
# FIS-52 Documentos para o Imposto de Renda · Cliente PF Fictício 1 · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; listas e mensagem prontas; envio depende do ok)

> Exemplo fictício, gerado pelos scripts da skill. Nenhum dado real (CNPJ e CPF com dígito
> verificador inválido de propósito). Nenhum ato externo foi feito pela IA.

## Entradas

| Documento da ficha | Arquivo |
|---|---|
| lista de clientes que vão declarar no exercício; o cliente entra no gov.br com ele mesmo ou a contadora usa procuração (nunca pedir login e senha do gov.br, apesar de o texto do POP original listar esse item) | `entradas/clientes-irpf.csv` |
| questionário de triagem respondido pelo cliente | `entradas/questionario-cliente-1.json` |

## O que foi produzido

- `triagem-cliente-1.json`: saída do `triagem_irpf.py` (skill ac-irpf).
- `triagem-cliente-1.md`: saída do `triagem_irpf.py` (skill ac-irpf).
- `lista-cliente-1.md`: preparado pela IA a partir do meio do POP (`modelos/FIS-52-lista-documentos.md`).
- `mensagem-pedido.md`: preparado pela IA a partir do meio do POP (`modelos/FIS-52-lista-documentos.md`).

## Conferências

| Item | Documento | Script ou conferência | Situação |
|---|---|---|---|
| Item 'login e senha do gov.br' do POP original | presente no POP | removido da lista | CORRIGIDO |
| Lista por perfil do Cliente PF Fictício 1 | questionário respondido | triagem_irpf.py (ac-irpf) | OK, com avisos |
| Obrigatoriedade de declarar | valores do ano informados | triagem_irpf.py: nao_da_para_afirmar | LACUNA |

## Fontes

- `fiscal:FIS-KB-022`: Lei 9.250/1995 (IRPF): rendimentos, deduções e declaração da pessoa física; Lei 9.249/1995 (IRPJ e CSLL).
- `fiscal:FIS-KB-014`: Lei 15.270/2025: tributação de dividendos e IR mínimo da pessoa física (IRPFM).
- `comum:RFB-28`: IN RFB 2.320/2026, art. 13: procuração e autorização de acesso aos serviços digitais da RFB; por isso o acesso ao sistema da Receita fica com a contadora logada, sem automação.

## Pendências e lacunas

- Cliente PF Fictício 2 sem declaração anterior: pedir cópia ao outro profissional.
- obrigatoriedade e limites do exercício 2027: a triagem usa as regras de 2025 e marca LACUNA DE FONTE OFICIAL.

## Para a contadora decidir

1. Conferir a ficha do POP (ainda pendente de conferência da Day).
2. Ler os avisos da triagem (CPF fictício, regras de 2025) e conferir as lacunas no site da Receita.
3. Aprovar a lista e a mensagem.

## Estado final

COM RESSALVA: a ficha do FIS-52 está pendente de conferência da Day; listas e mensagem prontas; envio depende do ok. Nenhum envio, transmissão, emissão ou pagamento foi feito pela IA.
