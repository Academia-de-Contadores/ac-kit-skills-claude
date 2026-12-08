# Modelo DP-03: cadastro de novo funcionário

> Formulário da Day (seções 1 a 5 do POP) com cada campo trocado por
> `{{campo}}`. A IA preenche a partir das fotos e PDFs e marca cada campo como
> **lido** (do documento) ou **faltando**. Quem confere e lança no Domínio
> (DP-09) é a contadora. Exemplo de preenchimento:
> `modelos/ficha-funcionario.exemplo.csv` e `modelos/dependentes.exemplo.csv`.

## 1. Dados pessoais
- Nome completo: {{nome}}
- CPF: {{cpf}}
- Data de nascimento: {{nascimento}}
- País de nacionalidade: {{nacionalidade}}
- Município: {{municipio_nascimento}} · UF: {{uf}}
- Escolaridade: {{escolaridade}}
- Estado civil: {{estado_civil}}

## 2. Carteira de trabalho
- CTPS: {{ctps}} · Série: {{serie}} · PIS: {{pis}}
- Data de expedição: {{ctps_expedicao}} · UF: {{ctps_uf}}

## 3. Identidade (RG)
- RG: {{rg}} · Emissão: {{rg_emissao}} · Órgão: {{rg_orgao}}
- Mãe: {{mae}} · Pai: {{pai}} · Cidade de nascimento: {{municipio_nascimento}}

## 4. Endereço
- CEP: {{cep}} · Rua: {{rua}} · Número: {{numero}}
- Bairro: {{bairro}} · Cidade: {{cidade}} · UF: {{uf_endereco}}

## 5. Dependentes
| CPF | Nome completo e data de nascimento |
|---|---|
| {{cpf_dependente}} | {{nome_dependente}}, {{nascimento_dependente}} |

## De onde vem cada campo

| Campo | Origem | Situação |
|---|---|---|
| nome, cpf, nascimento, mae, pai, rg, rg_* | RG ou CNH | lido ou faltando |
| ctps, serie, pis, ctps_* | CTPS digital ou física; PIS no Meu INSS | lido ou faltando |
| escolaridade, estado_civil, nacionalidade | informado pelo funcionário; certidão de casamento | lido ou faltando |
| cep, rua, numero, bairro, cidade | comprovante de endereço | lido ou faltando |
| dependentes | certidões e CPF dos dependentes | lido ou faltando |

Pare se: CPF ou nome diferente entre documentos, documento ilegível ou
vencido, dependente sem CPF.
