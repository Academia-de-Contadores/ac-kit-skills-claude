---
portal: "Prefeitura de São José dos Pinhais, ISS Online (NFS-e antigas)"
url: "https://nfe.sjp.pr.gov.br/servicos/issOnline2/"
modo: guiado
login: senha_contadora
saidas: ["XML das NFS-e da competência", "inventario.json"]
---
# Receita: XML de NFS-e antigas no ISS Online de São José dos Pinhais (POP FIS-57)

> **Uso (30/11/2026):** São José dos Pinhais é aderente ao Emissor Nacional com
> convênio ativo (início de vigência 31/12/2025, `fiscal:FIS-KB-024`) e o
> Simples emite só pelo Emissor Nacional desde 01/11/2026 (Res. CGSN 191/2026,
> `comum:RFB-23`). O ISS Online fica para **notas antigas**. XML de nota nova:
> Emissor Nacional (receita `emissor-nacional.md`, FIS-63). **Modo guiado até a
> Day confirmar o uso:** a contadora clica e a IA guia e confere.

Base: POP FIS-57 "Download do XML das notas de serviço em São José dos Pinhais"
(Central de Processos, Controle Pronto; Aula 13). Legislação e manual do ISS
de São José dos Pinhais não estão na base (`fiscal:FIS-KB-049` não aberta).

Endereço: https://nfe.sjp.pr.gov.br/servicos/issOnline2/

## Quem opera

**A contadora clica**, com a inscrição municipal e a senha do cliente. A IA lê o
passo a passo, confere o que ela descreve ou mostra e confere o arquivo
baixado. A IA nunca pede, lê, digita ou guarda senha.

## Antes de entrar (a IA prepara)

| O que | De onde vem |
|---|---|
| CNPJ e inscrição municipal do cliente | cliente.cnpj, cliente.inscricao_municipal |
| Mês e ano das notas pedidas (anteriores à adesão ao Emissor Nacional) | entrada.pedido |
| Primeiro e último dia do mês | entrada.pedido |

## Baixar, campo a campo

| Passo | Tela / campo | O que fazer | De onde vem |
|---|---|---|---|
| 1 | https://nfe.sjp.pr.gov.br/servicos/issOnline2/ | a contadora entra: **Tipo de Acesso** "Inscrição Municipal - IM", **Inscrição Municipal**, **Senha**, **Entrar** | contadora |
| 2 | quadro **Competência atual** | **Mês** e **Ano** pedidos → **Alterar** | entrada.pedido |
| 3 | **Web Service** → **Exportar RPS/XML** | clicar | — |
| 4 | **Buscar Notas/XML** | clicar | — |
| 5 | tela **Exportar NFSE/XML** → **Período de Competência** | conferir do primeiro ao último dia do mês; **Nota Fiscal** de/até em branco, salvo pedido | entrada.pedido |
| 6 | quadro **Arquivo gerado** → ícone XML | baixar e salvar na pasta do pacote, em `xml/` | — |

## Conferir o que baixou

```sh
python3 scripts/inventario_xml.py xml/ --cnpj <CNPJ> [--esperado <quantidade>] --saida inventario.json
```

O leiaute do XML do ISS Online não está na base: o script registra arquivo,
sha256, se abre, quantos elementos de nota tem e se o CNPJ do cliente aparece.

## Evidência

- XML em `xml/` com sha256 (`inventario.json`).

## Pare se

- o pedido for de nota emitida pelo Emissor Nacional (usar o FIS-63);
- a tela for diferente desta receita (conferir na primeira execução);
- o arquivo gerado vier vazio, não abrir ou não tiver o CNPJ do cliente;
- a quantidade não bater com o que o cliente informou.

## Critério de conclusão (do POP)

O arquivo XML gerado foi baixado. Para a skill: salvo no pacote **e**
inventariado.
