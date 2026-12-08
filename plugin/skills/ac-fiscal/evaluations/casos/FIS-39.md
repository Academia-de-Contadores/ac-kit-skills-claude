# Casos de teste do FIS-39 · cadastro de nova empresa no Domínio

Script: `scripts/ficha_cadastro_dominio.py` da ac-fiscal. Leiaute:
`leiautes/FIS-39-cadastro-empresa.md` da ac-dominio-operador (LACUNA DE FONTE:
cadastro na tela). Fixtures: `FIS-39-documentos-tech.json` e `FIS-39-pedido-tech.csv`.

## Caso 1: entrada da Tech (pacote de exemplo)

- **Cliente:** Tech Fictícia Ltda.
- **Entradas:** cartão CNPJ e contrato social (lidos pela IA), pedido da contadora
  (cliente desde 01/11/2026, módulos padrão, tem e-CNPJ).
- **O que a IA faz:** cruza cartão, contrato e cadastro e monta a ficha aba por aba.
- **Resultado esperado:** ficha pronta, sem pendência; aviso de estado civil do
  Sócio Fictício B não lido.

## Caso 2: capital diferente da soma das quotas (parada)

- **Resultado esperado:** pendência; a contadora confere o contrato.

## Caso 3: CNAE do cartão diferente do cadastro (parada)

- **Resultado esperado:** pendência; nada é lançado.
