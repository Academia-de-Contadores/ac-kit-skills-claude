---
portal: "Caixa, Consulta Regularidade do Empregador (CRF do FGTS)"
url: "https://consulta-crf.caixa.gov.br/consultacrf/pages/consultaEmpregador.jsf"
modo: navegador
saidas: ["CRF em PDF", "certidoes.json"]
---
# Receita: Certificado de Regularidade do FGTS (POP FIS-67)

Base: POP FIS-67 "Certidão de regularidade do FGTS". Lei 8.036/1990
(`dp:dp-007`): o CRF comprova a regularidade perante o FGTS. **LACUNA DE FONTE
OFICIAL:** a página de consulta da Caixa e a regra de validade não estão na
base; a validade se lê no próprio certificado.

## Quem opera

Consulta pública, sem login. A IA preenche no navegador da contadora. **O
captcha a contadora resolve.**

## Antes de entrar (a IA prepara)

| O que | De onde vem |
|---|---|
| CNPJ com 14 dígitos | cliente.cnpj |
| Motivo e data em que a certidão precisa valer | entrada.pedido (modelo `modelos/pedido-certidao.exemplo.csv` da ac-fiscal) |

## Consultar, campo a campo

| Passo | Tela / campo | O que preencher | De onde vem |
|---|---|---|---|
| 1 | **Tipo de inscrição** | CNPJ | — |
| 2 | **Inscrição** | CNPJ só com números | cliente.cnpj |
| 3 | **UF** | deixar em branco | — |
| 4 | caracteres de validação | a contadora digita | contadora |
| 5 | **Consultar** | clicar e ler a situação | — |
| 6 | **Certificado de Regularidade do FGTS - CRF** → **Visualizar** | só se a tela disser REGULAR | — |
| 7 | certificado | salvar o PDF e ler **Validade** e **Certificado Número** | — |
| 8 | gate | mostrar à contadora validade e número antes de mandar ao cliente | gate |

## Conferir e registrar

```sh
python3 scripts/controle_certidoes.py registrar --tipo crf_fgts --cnpj <cliente.cnpj> \
  --resultado regular --numero <Certificado Número> --emissao <data> --validade <Validade> \
  --necessaria-em <data do pedido> --controle certidoes.json
```

(`scripts/` da ac-fiscal.)

## Pare se

- a consulta disser que a empresa não está regular (avisar a contadora e o DP antes de qualquer envio);
- o CNPJ não for encontrado;
- a validade vencer antes da data de uso;
- a tela estiver diferente desta receita.

## Critério de conclusão (do POP)

O certificado foi aberto em Visualizar, pronto para impressão. Para a skill:
PDF salvo e registrado no controle de certidões.
