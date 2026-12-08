---
portal: "Prefeitura de Curitiba, portal do ISS (NFS-e antigas)"
url: "https://www.curitiba.pr.gov.br"
modo: guiado
login: senha_contadora
saidas: ["XML das NFS-e da competência", "relatório do portal", "inventario.json"]
---
# Receita: XML de NFS-e antigas no portal do ISS de Curitiba (POP FIS-56)

> **Uso (30/11/2026):** Curitiba migrou a emissão para o Emissor Nacional
> (aderente com convênio ativo desde 30/08/2023, `fiscal:FIS-KB-024`) e o
> Simples emite só pelo Emissor Nacional desde 01/11/2026 (Res. CGSN 191/2026,
> `comum:RFB-23`). Este portal fica para **notas antigas**, emitidas antes da
> migração. XML de nota nova: baixar no Emissor Nacional (receita
> `emissor-nacional.md`, FIS-63). **Modo guiado até a Day confirmar o uso:** a
> contadora clica e a IA guia e confere.

Base: POP FIS-56 "Download do XML das notas de serviço em Curitiba" (Central de
Processos, Controle Pronto; Aula 12). Manual do portal municipal
(`fiscal:FIS-KB-053`) ainda não aberto na base: o que não está no POP vira
"conferir na primeira execução".

Endereço: https://www.curitiba.pr.gov.br

## Quem opera

**A contadora clica**, com o acesso do ISS dela (usuário, senha e caracteres de
validação). A IA lê o passo a passo para ela, confere a tela pelo que ela
descreve ou mostra e confere o arquivo baixado. Enquanto a Day não confirmar
que o escritório ainda usa este portal, a IA não opera a tela.

- A IA nunca pede, lê, digita ou guarda usuário, senha ou os caracteres de
  validação.

## Antes de entrar (a IA prepara)

| O que | De onde vem |
|---|---|
| CNPJ e inscrição municipal do cliente | cliente.cnpj, cliente.inscricao_municipal |
| Exercício e mês das notas pedidas (anteriores à migração) | entrada.pedido |
| Quantidade de notas esperada, se o cliente souber | entrada.pedido |

## Baixar, campo a campo

| Passo | Tela / campo | O que fazer | De onde vem |
|---|---|---|---|
| 1 | https://www.curitiba.pr.gov.br → **Acesso ao Sistema** | a contadora entra (Usuário, Senha, caracteres de validação, **Entrar**) | contadora |
| 2 | **NFS-e** | clicar | — |
| 3 | menu **Nota Fiscal de Serviços Eletrônica** → **Pesquisar NFS-e emitidas/Cancelar NFS-e** | clicar; não usar **Cancelar** | — |
| 4 | **Exercício** e **Mês** | ano e mês pedidos | entrada.pedido |
| 5 | **Gerar Arquivo XML** | a contadora clica depois de conferir exercício e mês; salvar o arquivo na pasta do pacote, em `xml/` | gate |
| 6 | **Gerar Relatório** (opcional) | salvar para comparar a quantidade de notas | — |

Não usar **Gerar Links NFS-e** nem **Impressão em Massa de NFS-e** sem pedido.

## Conferir o que baixou

```sh
python3 scripts/inventario_xml.py xml/ --cnpj <CNPJ> [--esperado <quantidade do relatório>] \
  --saida inventario.json
```

O leiaute do XML municipal não está na base: o script só registra arquivo,
sha256, se o XML abre, quantos elementos de nota tem e se o CNPJ do cliente
aparece. A quantidade se confere com o relatório do portal ou com o cliente.

## Evidência

- XML em `xml/` com sha256 (`inventario.json`).
- Relatório do portal, quando gerado.

## Pare se

- o pedido for de nota emitida depois da migração (usar o Emissor Nacional, FIS-63);
- o portal mostrar tela, menu ou aviso diferente desta receita (conferir na primeira execução);
- o XML não abrir, vier sem notas ou sem o CNPJ do cliente (`inventario_xml.py` com pendência);
- a quantidade não bater com o relatório.

## Critério de conclusão (do POP)

O XML das notas da competência selecionada foi gerado em Gerar Arquivo XML.
Para a skill: salvo no pacote **e** inventariado.
