# Changelog

Todas as mudanças relevantes deste agente serão registradas aqui.

## Unreleased

- 2026-12-10, auditoria de legislação: nova instrução `instructions/current-2026-12-10.md`
  com a premissa de 11,3% (CBS 11,2% e IBS 0,1%) para colar no GPT online; o
  perfil `current` e `agent.yaml` passam a apontar para ela. A captura ao vivo
  de 24/09/2026 (9,21%) fica como histórico. Correções mínimas em
  `knowledge/original/` (PIS e Cofins extintos em 2027, projeções 8,8% e 17,7%
  superadas, cashback, cesta básica, IPI/ZFM, NT 2025.002 v1.60, NFS-e,
  Decreto 13.194 e Res. CGIBS 23) e em `references/cbs-2027-simulation.md`
  (Acórdão TCU 2.933/2026, situação no Senado em 10/12, Res. CGSN 194 de
  25/09/2026, Imposto Seletivo em 01/02/2027, cronograma noticiado do split).
- Confirma a release 0.2.0 como `validated`: o confronto P1–P5 com artefatos
  originais verificou as atribuições materiais de P1–P4 e o fallback sem fonte
  de P5.
- Marca a primeira comparação como histórica/superada, preserva o PASS
  comportamental r2 e acrescenta o gate de proveniência aprovado.
- Corrige README/HOW-TO-USE para instalação seletiva dos oito itens
  distribuíveis, sem checkout completo dentro da pasta de skills.
- Adiciona manual operacional, referência completa da estrutura e guia de contribuição expandido.
- Torna os documentos operacionais obrigatórios na validação.

- Estrutura inicial do template canônico.

## 0.2.2 — 2026-11-20

- Troca o cenário principal de 2027 de 9,21% (premissa de 2026-09-24) para a
  referência de 11,3% calculada pelo TCU em 28/10/2026, pendente de resolução
  do Senado (prazo de 15/12/2026): CBS de 11,2% e IBS de 0,1% em 2027.
  9,21% passa a ser comparação histórica.
- Marca data e fonte de cada número e separa o que é cálculo oficial, conta
  derivada, estimativa (IBS de 18,7%, alíquota média de 8,5%) e projeção
  (IVA dual de cerca de 30%).
- Acrescenta os prazos oficiais do Simples Nacional para 2027, inclusive o
  cancelamento da opção pelo regime regular de IBS/CBS até 20/12/2026.
- Exige busca de notícias recentes em fonte oficial antes de qualquer número
  de Reforma em simulação ou texto técnico.
- Não altera a captura do GPT online (`instructions/current-live-2026-09-24.md`)
  nem o corpus RAG; essas mudanças ficam listadas para o responsável pelo RAG.

## 0.2.1 — 2026-09-24

- Atualiza o GPT online e a skill para incluir a premissa contábil estimada de
  9,21% em simulações de 2027, sem afirmar alíquota oficial da CBS.
- Separa, no cenário padrão, CBS estimada de 9,11% após ajuste de 0,1 ponto
  percentual e IBS transitório de 0,10%; restringe 3,65% ao PIS/Cofins
  cumulativo aplicável em 2026.
- Preserva os oito anexos e a Action do GPT, registra captura e teste de
  regressão da mudança.

## 0.2.0 — 2026-09-20

- Promove o agente para `validated` após reteste funcional independente com PASS 5/5 frente às respostas reais preservadas do GPT de referência.
- Preserva a comparação r2, quatro retornos novos do endpoint, respostas completas e fallback local de indisponibilidade com explicação e checklist provisórios.
- Registra a captura atual, a instalação verificada e a comparação r2 no manifesto; mantém skill, contrato, Knowledge, schema, GPT e instalação sem alterações nesta rodada.
- Mantém a versão 0.2.0 e as evidências da rodada anterior para rastreabilidade.
