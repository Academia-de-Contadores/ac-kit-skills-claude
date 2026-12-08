---
pop: FIS-34
pop_conferido_por: pendente
skill: ac-portais-governo
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T16:00:00-03:00"
estado: BLOQUEADO
entradas:
  - arquivo: "entradas/pedido-dam.md"
    sha256: "55bcf2e3e6de50440f12cf9453eb9a64f86aeddb5e7596bb99f5b5b9101fc120"
    documento: "competência do ISS: 2026-11, pedido da contadora"
  - arquivo: "entradas/cliente.json"
    sha256: "573a60ac1f59da3647c125cd442a210021e9e959017ea2466fa5e633e0135cf6"
    documento: "CNPJ, inscrição municipal e regime do cliente: cadastro do cliente (Simples, Curitiba)"
  - arquivo: "entradas/notas-2026-11.csv"
    sha256: "1d6a05d6ffb04bc22d53c96360fd3878fd0050a2f4d4db298c6e4cf90232010d"
    documento: "planilha das NFS-e do mês (número, data, valor, alíquota, ISS, retenção, situação)"
produzidos: [conferencia-dam.json]
fontes:
  - id: "fiscal:FIS-KB-001"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-010"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-021"
    verificado_em: "2026-11-30"
  - id: "fiscal:FIS-KB-053"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas: []
bloqueios:
  - "cliente do Simples Nacional: o ISS entra no DAS (LC 123/2006, art. 13, VIII); não emitir DAM e seguir o FIS-36"
---
# FIS-34 DAM do ISS de Curitiba · Tech Fictícia Ltda · 11/2026
Estado: BLOQUEADO (cliente do Simples: o ISS vai no DAS e não se emite DAM)

> Exemplo fictício. Nenhum dado real (CNPJ e CPF com dígito verificador inválido de
> propósito). Gerado com os scripts da skill.

## Entradas

| Documento da ficha | Arquivo | sha256 (início) |
|---|---|---|
| competência do ISS: 2026-11, pedido da contadora | `entradas/pedido-dam.md` | `55bcf2e3e6de` |
| CNPJ, inscrição municipal e regime do cliente: cadastro do cliente... | `entradas/cliente.json` | `573a60ac1f59` |
| planilha das NFS-e do mês (número, data, valor, alíquota, ISS,... | `entradas/notas-2026-11.csv` | `1d6a05d6ffb0` |

## O que foi produzido

- `conferencia-dam.json` (`conferir_dam_iss.py --regime simples`): situação `nao_emitir`.
- Nenhum roteiro de portal: a receita `portais/fis-34-dam-curitiba.md` não foi aberta.

## Conferências

| Item | Documento | Script | Situação |
|---|---|---|---|
| Regime do cliente | cliente.json: simples | regime simples | o ISS vai no DAS |
| Notas do mês | 3 NFS-e (42, 43 e 44) | lidas | OK |
| DAM a emitir | nenhum | `nao_emitir` | BLOQUEADO para o DAM |

## Fontes

- `fiscal:FIS-KB-001`: LC 123/2006, art. 13, VIII: o ISS do optante pelo Simples é recolhido no DAS (por isso cliente do Simples não leva DAM) (compilada da base; artigo não relido nesta frente)
- `fiscal:FIS-KB-010`: Curitiba: índice da legislação tributária do ISS e da NFS-e (onde buscar a regra municipal do DAM)
- `fiscal:FIS-KB-021`: Curitiba: Código Tributário Municipal (LC 40/2001), base do ISS do município
- `fiscal:FIS-KB-053`: Curitiba: manuais e orientações do sistema do ISS (telas do DAM) (não aberto na base; telas conferidas pelo POP da Day)

## Pendências e lacunas

- Cliente do Simples: não há DAM. O ISS das notas entra na apuração do Simples (FIS-36).

## Para a contadora decidir

1. Confirmar o regime do cliente no cadastro.
2. Seguir pelo FIS-36 (apuração do Simples com movimento).

## Estado final

BLOQUEADO: cliente do Simples Nacional, o ISS vai no DAS (LC 123/2006, art. 13, VIII) e não se emite DAM. O pacote mostra a parada correta.
