---
pop: DP-41
pop_conferido_por: pendente
skill: ac-dp
cliente: "Comércio Fictício Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T18:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/tipo.txt"
    sha256: "3f4330f098a44fb99afccdd0fb3ab612da99dc66fd22881d40126bb5a41ad3d0"
    documento: "tipo de rescisão (sem justa causa dá direito ao seguro)"
  - arquivo: "entradas/ultimos-salarios.txt"
    sha256: f2e7da211bcf2d97fb59a54e7eb7f4cbbbd96891257a36e81441a417df18fa97
    documento: "últimos salários do funcionário importados no Domínio"
produzidos: [roteiro.md]
fontes:
  - id: "dp:dp-022"
    vigencia: "S-1.3, NT 08/2026"
    verificado_em: "2026-11-30"
  - id: "dp:dp-048"
    vigencia: vigente
    verificado_em: "2026-11-30"
  - id: "dp:dp-075"
    vigencia: "build 20261027 v9.1.0"
    verificado_em: "2026-11-30"
  - id: "dp:dp-083"
    vigencia: vigente
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "POP ainda não conferido pela Day: o passo a passo e a ficha são proposta"
  - "requerimento ainda não importado: ato da contadora no portal"
bloqueios: []
---
# DP-41 Requerimento do seguro-desemprego · Comércio Fictício Ltda · 11/2026
Estado: COM RESSALVA (arquivo conferido; importação no gate)

> Exemplo fictício para avaliação do DP-41 (caso de `evaluations/casos/DP-41.md`). Empresa, CNPJ, pessoas e valores são inventados. Nada foi enviado, transmitido, lançado no Domínio ou pago.

## Entradas

| Documento da ficha | Arquivo | Observação |
|---|---|---|
| tipo de rescisão (sem justa causa dá direito ao seguro) | `entradas/tipo.txt` | DP-37 |
| últimos salários do funcionário importados no Domínio | `entradas/ultimos-salarios.txt` | Domínio |
| acesso do gestor do Empregador Web do cliente (login da contadora ou do cliente; a IA não recebe a senha) | não veio | login fica com a contadora; não entra no pacote |

O sha256 de cada arquivo está no frontmatter.

## O que foi produzido

- `roteiro.md`: passos da receita até o gate.

## Conferências

| Item | No documento | Conta ou conferência | Situação |
|---|---|---|---|
| direito ao seguro | sem justa causa | Tabela 19 e FAQ do seguro | OK |

## Fontes

- `dp:dp-022`: eSocial, Tabela 19: motivos de desligamento (S-1.3, NT 08/2026; verificado em 2026-11-30)
- `dp:dp-048`: Seguro-desemprego, Perguntas Frequentes: o trabalhador pede do 7º ao 120º dia depois da dispensa (vigente; verificado em 2026-11-30)
- `dp:dp-075`: Empregador Web: envio do requerimento do seguro-desemprego pelo empregador, com certificado digital e cadastro de gestor (build 20261027 v9.1.0; verificado em 2026-11-30)
- `dp:dp-083`: Lei 7.998/1990: seguro-desemprego (vigente; verificado em 2026-11-30)

## Pendências e lacunas

Login do gestor é da contadora; importação no gate.

## Para a contadora decidir

1. Entrar no Empregador Web e aprovar a importação do requerimento.

## Estado final

COM RESSALVA: arquivo conferido; importação no gate.
