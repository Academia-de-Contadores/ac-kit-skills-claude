# Qualidade das skills do kit

Gerado por `python3 scripts/check_catalogo.py --relatorio`. Os critérios estão em [CONTRIBUTING.md](../CONTRIBUTING.md).

| Departamento | Skill | Linhas do SKILL.md | Caracteres da description | Arquivos | Cenários de teste | Observações |
|---|---|---|---|---|---|---|
| Contábil | `ac-contabil` | 59 | 189 | 90 | sim | beta |
| Contábil | `lancamentos-contabeis` | 162 | 243 | 23 | não | description começa em inglês; sem cenários de teste; beta |
| Departamento Pessoal | `ac-dp` | 164 | 208 | 526 | sim | description começa em inglês |
| Escritório e execução | `ac-assistente-escritorio` | 184 | 349 | 56 | sim | beta |
| Escritório e execução | `ac-coleta-documentos` | 151 | 183 | 11 | sim | beta |
| Escritório e execução | `ac-dominio-operador` | 197 | 198 | 30 | sim | beta |
| Escritório e execução | `ac-integra-contador` | 153 | 230 | 22 | sim | beta |
| Escritório e execução | `ac-irpf` | 124 | 165 | 18 | sim | beta |
| Escritório e execução | `ac-portais-governo` | 206 | 263 | 28 | sim | beta |
| Fiscal | `ac-fiscal` | 142 | 432 | 676 | sim | ok |
| Fiscal | `ac-fiscal-cfop` | 112 | 533 | 25 | não | sem cenários de teste; beta |
| Fiscal | `ac-notas-fiscais` | 151 | 270 | 67 | sim | beta |
| Gestão e Processos do Escritório | `ac-calculadora-honorarios` | 63 | 604 | 26 | sim | beta |
| Gestão e Processos do Escritório | `ac-entrada-clientes` | 99 | 289 | 27 | sim | description começa em inglês; beta |
| Gestão e Processos do Escritório | `ac-processos-escritorio` | 94 | 145 | 83 | sim | description começa em inglês |
| Gestão e Processos do Escritório | `notion-home-negocio` | 55 | 461 | 8 | não | sem cenários de teste |
| Instalação e Atualização | `ac-feedback` | 39 | 331 | 5 | sim | beta |
| Instalação e Atualização | `ac-instalar-skills` | 77 | 268 | 1 | não | sem cenários de teste |
| Marketing e Conteúdo | `ac-estrategista-conteudo-dai` | 102 | 231 | 115 | sim | description começa em inglês |
| Reforma Tributária | `ac-concierge-combo-reforma-sem-surto` | 59 | 237 | 72 | sim | ok |
| Reforma Tributária | `ac-reforma-tributaria-rag` | 109 | 231 | 147 | sim | ok |
| Societário e Legalização | `ac-societario` | 162 | 198 | 301 | sim | description começa em inglês |

## Erros

Nenhum.

## Avisos (não bloqueiam a publicação)

- ac-dp: description começa em inglês ('Use when...'); padronizar em português
- ac-entrada-clientes: description começa em inglês ('Use when...'); padronizar em português
- ac-estrategista-conteudo-dai: description começa em inglês ('Use when...'); padronizar em português
- ac-fiscal-cfop: sem pasta evaluations/ com cenários de teste
- ac-instalar-skills: sem pasta evaluations/ com cenários de teste
- ac-processos-escritorio: description começa em inglês ('Use when...'); padronizar em português
- ac-societario: description começa em inglês ('Use when...'); padronizar em português
- lancamentos-contabeis: description começa em inglês ('Use when...'); padronizar em português
- lancamentos-contabeis: sem pasta evaluations/ com cenários de teste
- notion-home-negocio: sem pasta evaluations/ com cenários de teste
