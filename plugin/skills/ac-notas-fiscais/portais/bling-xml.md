---
portal: "Bling (ERP do cliente), exportação de XML"
url: "https://www.bling.com.br/dashboard"
modo: navegador
login: senha_contadora
saidas: ["ZIP com os XML da competência", "conferencia-xml.json"]
---
# Receita: XML das NFC-e e NF-e no Bling (POP FIS-58)

Base: POP FIS-58 "Download do XML no Bling" (Central de Processos, Controle
Pronto; Contabilidade Estruturada, Aula 12) e a central de ajuda do Bling
(`softwares:BLI-13`: Vendas > Notas Fiscais > Exportar XML, por loja e período;
o ZIP traz as notas canceladas e as cartas de correção quando marcadas).

Endereço: https://www.bling.com.br/dashboard

## Quem opera

O Bling é o sistema do cliente. Depois do ok da contadora para entrar na conta
do cliente, **a IA opera no navegador da contadora** (navegador integrado do
app Claude ou Claude in Chrome), com o login que ela abriu. Baixar XML não muda
nada no Bling; mesmo assim, qualquer outro botão (Importar XML, Inutilizar
numeração, cancelar nota) fica fora desta receita.

- **Credencial:** o usuário do Bling é do cliente ou do escritório. A IA nunca
  pede, lê, digita ou guarda senha. Se o Bling pedir login, código por e-mail
  ou SMS, pare e chame a contadora.
- **Caminho sem navegador:** o cliente pode mandar os arquivos pelo **Espaço
  Meu Contador** (`softwares:BLI-12`). Nesse caso pule para "Conferir o que
  baixou".

## Antes de entrar (a IA prepara)

| O que | De onde vem |
|---|---|
| CNPJ e nome do cliente, competência (AAAA-MM) | cliente.cnpj, cliente.razao_social, entrada.pedido |
| Primeiro e último dia da competência | entrada.competencia |
| Loja (quando o cliente tem mais de uma) | cliente.sistemas ou contadora |
| Modelo: NFC-e (65), NF-e (55) ou os dois | entrada.pedido |

## Baixar, campo a campo

| Passo | Tela / campo | O que preencher | De onde vem |
|---|---|---|---|
| 1 | https://www.bling.com.br/dashboard | a contadora entra com o login dela ou do cliente | contadora |
| 2 | **Vendas** → **Nota Fiscal de Consumidor Eletrônica (NFC-e)** | (para NF-e: **Vendas** → **Notas Fiscais**) | entrada.pedido |
| 3 | lado direito → **Exportar XML** | não clicar em **Importar XML** nem em **Inutilizar numeração** | — |
| 4 | **Data Inicial** e **Data Final** | primeiro e último dia da competência | entrada.competencia |
| 5 | **Loja** | a loja do cliente, ou todas | cliente.sistemas |
| 6 | **Exportar NFes Canceladas** e **Exportar Cartas de Correção** | marcar os dois (o script precisa dos eventos para não contar nota cancelada) | — |
| 7 | **Download** | salvar o ZIP na pasta do pacote, em `xml/` | — |

Tela diferente da descrita (nome de menu, campo a mais, aviso do Bling): pare,
descreva o que apareceu e chame a contadora. A tela de exportação da NF-e
modelo 55 não está no POP: conferir na primeira execução.

## Conferir o que baixou

```sh
python3 scripts/ler_nfe.py conferir xml/arquivo.zip --cnpj <CNPJ> --competencia <AAAA-MM> \
  --modelo 65 --saida conferencia-xml.json
```

O script confere emitente, data dentro da competência, nota sem protocolo,
chave repetida, buraco na numeração (descontando a numeração inutilizada) e o
total das autorizadas sem as canceladas. Pendência = não passar adiante sem a
contadora ver. Buraco na numeração: pedir ao cliente o XML que falta ou a
inutilização; não inventar.

## Evidência

- ZIP baixado em `xml/` com o sha256 no pacote.
- `conferencia-xml.json` do `ler_nfe.py`.
- Total das autorizadas e quantidade de canceladas no `entrega.md`.

## Pare se

- o Bling pedir login, código de verificação ou captcha (a contadora faz);
- a tela for diferente desta receita;
- `ler_nfe.py` devolver pendência (emitente de outro CNPJ, nota fora da competência, buraco, nota sem protocolo);
- o ZIP vier vazio para uma competência em que o cliente vendeu.

## Critério de conclusão (do POP)

O XML da competência selecionada foi baixado pelo botão Download. Para a
skill: baixado **e** conferido com `ler_nfe.py`.
