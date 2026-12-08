---
pop: FIS-55
pop_conferido_por: pendente
skill: ac-notas-fiscais
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T16:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/listagem-2026-11.csv"
    sha256: "5080077f32f91c0ea76744804a4168366dd1a10b95fb5ba142cc2fea1d5dc96a"
    documento: "listagem do mês com as 7 colunas do modelo (cliente, CPF ou CNPJ, endereço, e-mail, descrição, valor em reais e quer nota)"
produzidos: [conferencia.json, pedido.json, mensagem-cliente.md]
fontes: []
reverificar_em: null
ressalvas:
  - "linha 4 sem CPF ou CNPJ (Padaria Nova Fictícia): pedir ao cliente"
  - "linha 5 duplicada com a linha 2 e sem 'quer nota?': confirmar com o cliente"
bloqueios: []
---
# FIS-55 Listagem de notas fiscais do mês · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; duas linhas aguardam o cliente)

> Exemplo fictício. Nenhum dado real (CNPJ e CPF com dígito verificador inválido de
> propósito). Gerado com os scripts da skill.

## Entradas

| Documento da ficha | Arquivo | sha256 (início) |
|---|---|---|
| listagem do mês com as 7 colunas do modelo (cliente, CPF ou CNPJ, endereço, e-mail, descrição, valor em reais e quer nota) | `entradas/listagem-2026-11.csv` | `5080077f32f9` |

## O que foi produzido

- `conferencia.json` (`listagem_notas.py conferir`): situação de cada linha, total e pendências.
- `pedido.json` (`listagem_notas.py --pedido`): L1 e L2, no formato do `montar_lote.py` do FIS-63, com o serviço `suporte-ti` escolhido pela contadora.
- `mensagem-cliente.md`: rascunho do que pedir ao cliente (a contadora envia).

## Conferências

| Item | Documento | Script | Situação |
|---|---|---|---|
| Linha 1 Cliente Recorrente Fictício | R$ 3.500,00, sim | ok | OK |
| Linha 2 Varejo Fictício | R$ 2.800,00, sim | ok | OK |
| Linha 3 Pessoa Fictícia Um | R$ 300,00, não | sem_nota | fica fora do pedido |
| Linha 4 Padaria Nova Fictícia | sem CPF ou CNPJ | incompleta | pedir ao cliente |
| Linha 5 Varejo Fictício | R$ 2.800,00, quer nota em branco | pergunta (duplicada com a 2) | pedir ao cliente |
| Total | TOTAL da planilha R$ 10.000,00 | soma R$ 10.000,00 | OK |

## Fontes

Sem fonte legal: a listagem é planilha interna (`fontes_nao_se_aplica` da ficha). As regras da emissão ficam no FIS-63.

## Pendências e lacunas

- Linha 4: CNPJ ou CPF da Padaria Nova Fictícia.
- Linha 5: confirmar se é segunda nota ou linha repetida.

## Para a contadora decidir

1. Mandar a `mensagem-cliente.md` ao cliente.
2. Dar o ok para o pedido de L1 e L2 seguir para o lote do FIS-63.

## Estado final

COM RESSALVA: a ficha do FIS-55 ainda está pendente de conferência da Day e duas linhas aguardam o cliente. L1 e L2 estão prontas para o FIS-63.
