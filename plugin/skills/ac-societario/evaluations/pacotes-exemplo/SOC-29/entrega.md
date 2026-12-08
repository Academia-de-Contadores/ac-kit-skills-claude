---
pop: SOC-29
pop_conferido_por: pendente
skill: ac-societario
cliente: "Maria Fictícia Serviços de Beleza"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/dados-transformacao.md"
    sha256: "1432642e79af6b52cde23160f035723efac21ae5ad8339bbd3d5a7abbf481170"
    documento: "nome empresarial, CNPJ e NIRE do empresário individual; qualificação completa do titular: nome, estado civil, data de nascimento, CPF, CNH e endereço; valor do acervo que vira capital social e número de quotas; CNAEs e objeto definidos pela contadora; porte (ME ou EPP) definido pela contadora"
produzidos: [minuta-transformacao.md, a-validar.md]
fontes:
  - id: "comum:FED-13"
    vigencia: "Alterada pela LC 214/2025 (CGSIM→Fazenda, enquadramento); LC 227/2026 e LC 238/2026 aparecem como 'Vide'"
    verificado_em: null
  - id: "societario:FED-15"
    vigencia: "Incorpora INs 55/2021, 112/2022, 88/2022 e 01/2024; mais de 150 págs"
    verificado_em: "2026-11-30"
  - id: "societario:FED-14"
    vigencia: "Consolidada até IN DREI/MEMP 01/2025 (05/01/2025); incorpora 55/2021, 112/2022, 11/2022, 88/2022, 01/2024"
    verificado_em: null
  - id: "societario:PR-12"
    vigencia: "Sem data; modelos de EI 'conforme IN DREI 81/2020, sujeito à alteração'"
    verificado_em: "2026-11-30"
reverificar_em: "2027-05-31"
ressalvas:
  - "cláusula do porte do POP da Day a validar (EPP com inciso I na cláusula nona); a minuta usa o par certo, ME com inciso I"
  - "POP SOC-29 ainda não conferido pela Day"
  - "fonte sem verificado_em (catálogo parcial ou só busca): comum:FED-13, societario:FED-14"
bloqueios: []
---
# SOC-29 Contrato social para desenquadramento do MEI · Maria Fictícia Serviços de Beleza · 11/2026
Estado: COM RESSALVA (3 ressalva(s))

> Pacote de exemplo com cliente fictício: nenhum dado aqui é de cliente real.

## Entradas

- entradas/dados-transformacao.md (nome empresarial, CNPJ e NIRE do empresário individual; qualificação completa do titular: nome, estado civil, data de nascimento, CPF, CNH e endereço; valor do acervo que vira capital social e número de quotas; CNAEs e objeto definidos pela contadora; porte (ME ou EPP) definido pela contadora; sha256 1432642e79af)

## O que foi produzido

- minuta-transformacao.md
- a-validar.md

## Conferências

| Conferência | Resultado |
|---|---|
| Par porte e inciso nas cláusulas terceira e nona | ME com inciso I nas duas |
| Capital e quotas iguais nas duas tabelas | sim |
| Nome, CNPJ e NIRE iguais em todo o texto | sim |
| Campo {{}} aberto | nenhum |

## Fontes

- comum:FED-13 (Lei Complementar 123/2006 (Estatuto ME/EPP/MEI) compilada), vigência: Alterada pela LC 214/2025 (CGSIM→Fazenda, enquadramento); LC 227/2026 e LC 238/2026 aparecem como 'Vide', verificada em PENDENTE
- societario:FED-15 (Manual de Registro de Sociedade Limitada (Anexo IV da IN 81)), vigência: Incorpora INs 55/2021, 112/2022, 88/2022 e 01/2024; mais de 150 págs, verificada em 2026-11-30
- societario:FED-14 (IN DREI 81/2020 versão consolidada (jan/2025): normas gerais do Registro Público de Empresas), vigência: Consolidada até IN DREI/MEMP 01/2025 (05/01/2025); incorpora 55/2021, 112/2022, 11/2022, 88/2022, 01/2024, verificada em PENDENTE
- societario:PR-12 (JUCEPAR: Modelos sugeridos (EI, transformação EI↔LTDA, Empresa Simples de Crédito)), vigência: Sem data; modelos de EI 'conforme IN DREI 81/2020, sujeito à alteração', verificada em 2026-11-30

## Pendências e lacunas

- nenhuma

## Para a contadora decidir

1. cláusula do porte do POP da Day a validar (EPP com inciso I na cláusula nona); a minuta usa o par certo, ME com inciso I
2. POP SOC-29 ainda não conferido pela Day
3. fonte sem verificado_em (catálogo parcial ou só busca): comum:FED-13, societario:FED-14
4. Aprovar a minuta e seguir para a assinatura (SOC-13) e o protocolo

## Estado final

COM RESSALVA. Ato externo: assinatura e protocolo na Junta só com o ok da contadora.
