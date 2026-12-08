---
pop: FIS-39
pop_conferido_por: pendente
skill: ac-dominio-operador
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T16:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/documentos.json"
    sha256: c4882087c9954eef8385d077cd98fb9ff0aa15553977f7ca767df9f823ea2973
    documento: "cartão CNPJ atualizado e contrato social ou requerimento de empresário com todas as alterações (lidos pela IA em documentos.json)"
  - arquivo: "entradas/pedido-cadastro.csv"
    sha256: "5a4938a6e6237ee7e2a676cb0b0ac95e6d11eb0501046eed989df0765b1104b3"
    documento: "data de abertura e data de entrada do cliente no escritório e regime tributário e módulos a usar (pedido da contadora)"
  - arquivo: "entradas/cliente.json"
    sha256: "573a60ac1f59da3647c125cd442a210021e9e959017ea2466fa5e633e0135cf6"
    documento: "inscrições estadual e municipal, quando houver (cadastro do cliente)"
produzidos: [ficha.json]
fontes:
  - id: "softwares:DOM-67"
    verificado_em: "2026-11-30"
  - id: "softwares:DOM-71"
    verificado_em: "2026-11-30"
  - id: "softwares:DOM-17"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "aviso do script: estado civil de Sócio Fictício B não lido: completar com o documento do sócio"
  - "LACUNA DE FONTE OFICIAL: não há leiaute de importação do cadastro de empresa na base; o cadastro é feito na tela, campo a campo"
bloqueios: []
---
# FIS-39 Cadastro da empresa no Domínio · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; cadastro na tela, sem leiaute de importação na base)

> Exemplo fictício. Nenhum dado real (CNPJ e CPF com dígito verificador inválido de
> propósito). Gerado com os scripts da skill.

## Entradas

| Documento da ficha | Arquivo | sha256 (início) |
|---|---|---|
| cartão CNPJ atualizado e contrato social ou requerimento de... | `entradas/documentos.json` | `c4882087c995` |
| data de abertura e data de entrada do cliente no escritório e... | `entradas/pedido-cadastro.csv` | `5a4938a6e623` |
| inscrições estadual e municipal, quando houver (cadastro do cliente) | `entradas/cliente.json` | `573a60ac1f59` |

## O que foi produzido

- `ficha.json` (`ficha_cadastro_dominio.py`): ficha aba por aba (Empresa, Atividades, Responsável Legal, Quadro Societário, Observações, Certificado Digital, Empresa Transmissora, Módulos, Onvio).

## Conferências

| Item | Documento | Script | Situação |
|---|---|---|---|
| CNPJ (cadastro, cartão e contrato) | 11.222.333/0001-00 | iguais | OK |
| CNAE principal e secundários | cartão CNPJ | iguais ao cadastro | OK |
| Capital social | R$ 50.000,00 | quotas A R$ 30.000,00 + B R$ 20.000,00 | OK |
| Participação | 60% e 40% | iguais ao cadastro | OK |
| Sócio administrador | Sócia Fictícia A | aba Responsável Legal | OK |
| Inscrição municipal (presta serviço) | 0000000-0 | presente | OK |
| Módulos | Folha, Escrita Fiscal, Contabilidade, Patrimônio | regra do POP | OK |
| Avisos | estado civil de Sócio Fictício B não lido: completar com o documento do sócio | | completar com o documento |

## Fontes

- `softwares:DOM-67`: Central de Soluções 7643: cadastro de empresa e parametrização na Escrita Fiscal (LACUNA DE FONTE OFICIAL: não há leiaute de importação do cadastro de empresa na base; o cadastro é feito na tela, campo a campo)
- `softwares:DOM-71`: Central de Soluções 7652: cadastro de empresa, parametrização e plano de contas na Contabilidade
- `softwares:DOM-17`: Central de Soluções 11565: acesso ao Domínio Web e plugin

## Pendências e lacunas

- Estado civil de sócio não lido no contrato: completar com o documento do sócio.
- O cadastro é feito na tela do Domínio (Controle > Empresas > Novo); não há arquivo de importação.

## Para a contadora decidir

1. Conferir a ficha e liberar a equipe para lançar o cadastro.
2. Carregar ela mesma o e-CNPJ na aba Certificado Digital.

## Estado final

COM RESSALVA: POP ainda não conferido pela Day; cadastro na tela, sem leiaute de importação na base.
