---
pop: CON-02
pop_conferido_por: pendente
skill: ac-contabil
cliente: "Comércio Fictício de Utilidades Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/zeramento-dados.md"
    sha256: "f79697394294afa190e6ca2a921a5367197ef4851f3aa83e589531fe79d71a2a"
    documento: "periodicidade do cliente (mensal, trimestral ou anual) e a data de zeramento correspondente; regime e forma de apuração do IRPJ e da CSLL, definidos pela contadora; informação se o cliente entrega ECD e ECF; histórico de zeramento do Domínio"
  - arquivo: "entradas/balancete-3t2026.md"
    sha256: "0057e7522b6d0317b3c4391f7f18ccc427345ad932f1e8b5338c05170a3c8369"
    documento: "balancete do período conferido e liberado pela gestora"
produzidos: [roteiro-zeramento.md]
fontes:
  - id: "contabil:ctb-012"
    vigencia: "Leiaute 9 (a partir do AC 2020); manual jan/2026; ADE Cofis 01/2026 | Atualizado jan/2026 (ADE Cofis 1/2026); "
    verificado_em: "2026-11-30"
  - id: "contabil:ctb-014"
    vigencia: "Leiaute 12 (AC 2025 e sit. esp. 2026) | Atualização 23/07/2026 (ADE Cofis 2/2026)"
    verificado_em: "2026-11-30"
  - id: "contabil:ctb-021"
    vigencia: "codigo 7584"
    verificado_em: "2026-11-30"
  - id: "contabil:ctb-006"
    vigencia: "ITG 2000 (R1) (texto consolidado; item 10b alterado pela R1); 2 de 6 páginas lidas"
    verificado_em: "2026-11-30"
reverificar_em: "2027-05-31"
ressalvas:
  - "LACUNA DE FONTE: o zeramento não tem arquivo de importação; a IA entrega roteiro, não arquivo"
  - "POP CON-02 ainda não conferido pela Day"
bloqueios: []
---
# CON-02 Encerramento contábil (zeramento) · Comércio Fictício de Utilidades Ltda · 11/2026
Estado: COM RESSALVA (2 ressalva(s))

> Pacote de exemplo com cliente fictício: nenhum dado aqui é de cliente real.

## Entradas

- entradas/zeramento-dados.md (periodicidade do cliente (mensal, trimestral ou anual) e a data de zeramento correspondente; regime e forma de apuração do IRPJ e da CSLL, definidos pela contadora; informação se o cliente entrega ECD e ECF; histórico de zeramento do Domínio; sha256 f79697394294)
- entradas/balancete-3t2026.md (balancete do período conferido e liberado pela gestora; sha256 0057e7522b6d)

## O que foi produzido

- roteiro-zeramento.md

## Conferências

| Conferência | Resultado |
|---|---|
| Periodicidade igual à apuração do IRPJ e da CSLL | sim, trimestral |
| Balancete liberado pela gestora | sim, 20/10/2026 |
| Lançamentos do período finalizados | sim, contadora |
| Número calculado pela IA | nenhum; resultado lido do balancete |

## Fontes

- contabil:ctb-012 (Manual de Orientação do Leiaute 9 da ECD (jan/2026)), vigência: Leiaute 9 (a partir do AC 2020); manual jan/2026; ADE Cofis 01/2026 | Atualizado jan/2026 (ADE Cofis 1/2026); , verificada em 2026-11-30
- contabil:ctb-014 (Manual de Orientação do Leiaute 12 da ECF (PDF/Word)), vigência: Leiaute 12 (AC 2025 e sit. esp. 2026) | Atualização 23/07/2026 (ADE Cofis 2/2026), verificada em 2026-11-30
- contabil:ctb-021 (Domínio Central de Soluções 7584 - importador de lançamentos em TXT), vigência: codigo 7584, verificada em 2026-11-30
- contabil:ctb-006 (ITG 2000 (R1) - Escrituração Contábil), vigência: ITG 2000 (R1) (texto consolidado; item 10b alterado pela R1); 2 de 6 páginas lidas, verificada em 2026-11-30

## Pendências e lacunas

- a contadora roda o zeramento no Domínio e salva o balancete depois para a conferência

## Para a contadora decidir

1. LACUNA DE FONTE: o zeramento não tem arquivo de importação; a IA entrega roteiro, não arquivo
2. POP CON-02 ainda não conferido pela Day
3. Confirmar o histórico de zeramento e rodar Utilitários > Zeramento

## Estado final

COM RESSALVA. Zeramento ainda não rodado; a conferência do balancete depois fecha o POP.
