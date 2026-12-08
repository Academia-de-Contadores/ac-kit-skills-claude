---
name: lancamentos-contabeis
description: Use when conciliating Brazilian bank statements, normalizing PDF or tabular transactions, suggesting accounts from a supplied chart of accounts, producing an auditable XLSX, or generating and validating an OFX for import into Domínio Contábil.
---

# Lançamentos Contábeis

## Visão geral

Transformar extratos bancários em uma trilha auditável: movimentações normalizadas, sugestões contábeis restritas ao plano fornecido, XLSX de conferência e OFX que reproduza o banco. Manter classificação, importação e fechamento sob revisão humana.

## Entradas obrigatórias

Obter antes do processamento:

- extrato e período completos;
- banco, agência e conta;
- saldo inicial e final;
- plano de contas com códigos;
- responsável pela revisão;
- regras específicas documentadas da empresa.

Se uma entrada estiver ausente, registrar a lacuna. Não preencher com suposição.

## Fluxo obrigatório

### 1. Inventariar e proteger os documentos

Registrar nome, formato, tamanho, hash, páginas/abas e legibilidade. Trabalhar em diretório temporário. Não copiar dados bancários para logs, exemplos públicos ou Knowledge.

Para PDF, usar a skill de PDF para extrair e conferir visualmente todas as páginas. Quando OCR for necessário, registrar sua confiança. Página não processada bloqueia a conclusão.

### 2. Normalizar as movimentações

Criar um JSON conforme [contrato-movimentacoes.md](references/contrato-movimentacoes.md). Preservar descrição original, página e documento. Usar:

- data `AAAA-MM-DD`;
- entrada positiva;
- saída negativa;
- duas casas decimais;
- uma movimentação por registro;
- descrição normalizada sem quebra de linha.

### 3. Sugerir classificação

Ler [classificacao-contabil.md](references/classificacao-contabil.md). Sugerir somente códigos presentes no plano fornecido. Pessoa ou histórico não localizado permanece `pendente`.

Executar:

```bash
python3 scripts/classificar_movimentacoes.py \
  --input movimentacoes.json \
  --plan plano-contas.csv \
  --output movimentacoes-classificadas.json
```

Não habilitar `--allow-advance-accounts` sem regra empresarial explícita e aprovação do contador.

### 4. Validar movimentos e saldos

```bash
python3 scripts/validar_movimentacoes.py \
  --input movimentacoes-classificadas.json \
  --report validacao-movimentacoes.json
```

Corrigir erros de extração. Não alterar valores para fazer o saldo coincidir. Divergência, duplicidade, página ausente ou data fora do período mantém `PENDENTE DE REVISAO`.

### 5. Gerar o XLSX auditável

Carregar as dependências de workspace. Copiar `scripts/gerar_xlsx.mjs` para um diretório de trabalho e criar nele `node_modules` apontando para o caminho fornecido pelo carregador. Executar:

```bash
node gerar_xlsx.mjs \
  --input movimentacoes-classificadas.json \
  --plan plano-contas.csv \
  --output movimentacoes-normalizadas.xlsx \
  --preview-dir previews
```

Inspecionar fórmulas e renderizar todas as abas. Corrigir cortes, erros de fórmula e formatação antes da entrega.

### 6. Gerar e validar o OFX

Ler [ofx-dominio.md](references/ofx-dominio.md). Executar:

```bash
python3 scripts/gerar_ofx.py \
  --input movimentacoes-classificadas.json \
  --output extrato-dominio.ofx \
  --validation-report validacao-ofx.json

python3 scripts/reconciliar_arquivos.py \
  --input movimentacoes-classificadas.json \
  --ofx extrato-dominio.ofx \
  --report reconciliacao-json-ofx.json

python3 scripts/validar_ofx_independente.py \
  --input extrato-dominio.ofx \
  --report validacao-ofx-independente.json
```

O OFX transporta o extrato, não a classificação contábil. Pendência de classificação não autoriza omitir uma transação bancária.

### 7. Consolidar evidências

```bash
python3 scripts/gerar_relatorio.py \
  --movements-report validacao-movimentacoes.json \
  --ofx-report validacao-ofx.json \
  --reconciliation-report reconciliacao-json-ofx.json \
  --reviewer "Nome do contador" \
  --output relatorio-validacao.md
```

Entregar o JSON normalizado, XLSX, OFX e relatório. Informar contagens, totais, diferença, pendências e limitações.

### 8. Aplicar o gate final

Usar `CONCLUIDA` somente quando:

- todas as páginas e transações foram conferidas;
- saldos coincidem;
- não há duplicidades ou pendências;
- XLSX e OFX foram reconciliados;
- o contador aprovou;
- a importação real no Domínio foi comprovada.

Sem prova da última condição, escrever:

`ESTRUTURALMENTE VALIDO - IMPORTACAO NO DOMINIO NAO VALIDADA`

## Evidência mínima

| Etapa | Evidência |
|---|---|
| Inventário | nomes, hashes, páginas/abas e limitações |
| Extração | páginas vistas, quantidade, entradas e saídas |
| Classificação | código existente, justificativa, confiança e situação |
| Matemática | saldo inicial + entradas - saídas = saldo final |
| XLSX | cinco abas renderizadas e fórmulas sem erro |
| OFX | contagem, totais, período, FITIDs únicos e reconciliação |
| Domínio | captura ou relatório do teste real de importação |

## Limites e red flags

Ler [limites-autonomia.md](references/limites-autonomia.md) antes de declarar conclusão.

- “Use 527/607 para não deixar pendência” → manter pendente sem regra explícita.
- “O parser aceitou, então funciona no Domínio” → declarar somente validação estrutural.
- “A descrição parece ser do sócio” → pedir evidência.
- “O saldo quase bate” → registrar a diferença exata.
- “O OFX já leva débito e crédito contábil” → separar extrato de classificação.

## Recursos

- Processo: [processo-conciliacao.md](references/processo-conciliacao.md)
- Contrato de dados: [contrato-movimentacoes.md](references/contrato-movimentacoes.md)
- Classificação: [classificacao-contabil.md](references/classificacao-contabil.md)
- OFX e Domínio: [ofx-dominio.md](references/ofx-dominio.md)
- Limites: [limites-autonomia.md](references/limites-autonomia.md)
- Pacote GPT: `assets/chatgpt-package/`
