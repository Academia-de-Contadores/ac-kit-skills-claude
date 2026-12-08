---
pop: SOC-16
pop_conferido_por: pendente
skill: ac-societario
cliente: "Comércio Fictício de Utilidades Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/contrato-e-termo.md"
    sha256: "adfc2553efb842ee8f465416634ceaf67276d8e6b894990f7e32109fc70e265a"
    documento: "contrato social e alterações; termo de aprovação SOC-01 com aceite da baixa"
  - arquivo: "entradas/balancete-e-pendencias.md"
    sha256: "a625004443e14c74ed6192f0f681b0764538b9946aa99c59a27117382f95c8da"
    documento: "balancete até a data do encerramento; lista de pendências de impostos e parcelamentos"
produzidos: [checklist-executado.md, distrato-conferencia.md, mensagem-pendencias.md]
fontes:
  - id: "societario:FED-15"
    vigencia: "compilado até a IN DREI 01/2024; vigente em 30/11/2026"
    verificado_em: "2026-11-30"
  - id: "societario:PR-06"
    vigencia: "guia de 2022 com telas até jul/2021"
    verificado_em: "2026-11-30"
  - id: "societario:RFB-10"
    vigencia: "atualizada em 02/04/2025"
    verificado_em: "2026-11-30"
  - id: "societario:FED-10"
    vigencia: "Texto visto traz alterações até Lei 14.195/2021; não confirmei alteração 2022-2026"
    verificado_em: "2026-11-30"
reverificar_em: "2027-05-31"
ressalvas:
  - "cancelamento de alvará e licenças em São José dos Pinhais sem roteiro na base (societario:PR-27 não lido): confirmar com a prefeitura"
  - "POP SOC-16 ainda não conferido pela Day"
bloqueios: []
---
# SOC-16 Checklist de baixa de empresa · Comércio Fictício de Utilidades Ltda · 11/2026
Estado: COM RESSALVA (2 ressalva(s))

> Pacote de exemplo com cliente fictício: nenhum dado aqui é de cliente real.

## Entradas

- entradas/contrato-e-termo.md (contrato social e alterações; termo de aprovação SOC-01 com aceite da baixa; sha256 adfc2553efb8)
- entradas/balancete-e-pendencias.md (balancete até a data do encerramento; lista de pendências de impostos e parcelamentos; sha256 a625004443e1)

## O que foi produzido

- checklist-executado.md
- distrato-conferencia.md
- mensagem-pendencias.md

## Conferências

| Conferência | Resultado |
|---|---|
| Funcionários rescindidos | sim (6) |
| Balancete até a data do encerramento | fechado |
| Cláusulas obrigatórias do distrato (FED-15, Seção V, item 2.2) | 3 de 3 |
| Cliente ciente das pendências | mensagem pronta, a enviar |

## Fontes

- societario:FED-15 (Manual de Registro de Sociedade Limitada (Anexo IV da IN 81)), vigência: compilado até a IN DREI 01/2024; vigente em 30/11/2026, verificada em 2026-11-30
- societario:PR-06 (JUCEPAR: Guia 'Extinção de Empresas: LTDA' (baixa no Empresa Fácil)), vigência: guia de 2022 com telas até jul/2021, verificada em 2026-11-30
- societario:RFB-10 (Orientações gerais para solicitação de atos perante o CNPJ pela internet (Coletor Nacional 4.8 / DBE)), vigência: atualizada em 02/04/2025, verificada em 2026-11-30
- societario:FED-10 (Lei 11.598/2007 (Redesim)), vigência: Texto visto traz alterações até Lei 14.195/2021; não confirmei alteração 2022-2026, verificada em 2026-11-30

## Pendências e lacunas

- nenhuma

## Para a contadora decidir

1. cancelamento de alvará e licenças em São José dos Pinhais sem roteiro na base (societario:PR-27 não lido): confirmar com a prefeitura
2. POP SOC-16 ainda não conferido pela Day
3. Aprovar e enviar a mensagem de pendências ao sócio (a IA não envia)
4. Seguir para o SOC-17 (DBE pela contadora e baixa no Empresa Fácil)

## Estado final

COM RESSALVA. Ato externo: mensagens ao cliente, DBE, assinatura e protocolo ficam com a contadora.
