# ac-fiscal-cfop

Consulta de CFOP + CST/CSOSN para clientes e equipe do escritório.
Família Fiscal. Versão 0.1.0, **em desenvolvimento**: não vai para o pacote
de produção sem o ok da AC.

## Ideia

A IA conversa, a tabela decide, o escritório aprova. Sem RAG: as tabelas são
pequenas (619 CFOPs, 11 CST, 10 CSOSN, 9 origens, 28 regras) e ficam em
`dados/` como arquivos versionados, lidos por script.

## O que tem aqui

| Pasta | Conteúdo |
|---|---|
| `SKILL.md` | Instruções da skill (fluxo, formato de resposta, travas) |
| `dados/` | Tabelas oficiais, regras da SEFAZ, matriz de operações e versão |
| `cardapio/` | Modelo de cardápio por cliente e exemplo fictício |
| `references/` | Perguntas em linguagem de cliente, guia de CST/CSOSN, rejeições, modelos de resposta, perguntas frequentes, atualização e reforma |
| `scripts/` | `cfop.py` (consulta e conferência), `atualizar_tabela.py`, `autoteste.py` |
| `testes/` | 45 casos de conferência com resultado esperado |

## Instalar no Claude (chat) para testar

1. Gerar o zip da pasta `ac-fiscal-cfop` (o zip contém a pasta, com o
   `SKILL.md` dentro dela). No repositório:
   `python3 scripts/build_release.py --output dist/packages`.
2. No Claude, ligar "Code execution and file creation" em Settings >
   Capabilities.
3. Em Customize > Skills, clicar em "+", depois "+ Create skill" e
   "Upload a skill", e enviar o zip.
4. Abrir uma conversa nova e testar com as perguntas de
   `references/perguntas-frequentes.md`.

## Instalar no Codex ou Claude Code

`python3 scripts/install.py ac-fiscal-cfop --dest ~/.codex/skills` (na raiz do
repositório). Para o Claude Code, use `~/.claude/skills` como destino.

## Conferir antes de usar

```
python3 scripts/autoteste.py
```

## Pendências

- A responsável técnica validar a matriz de operações e aprovar a tabela em
  `dados/versao.json`.
- 30 a 50 perguntas reais de clientes para virar teste.
- Montar o cardápio dos primeiros clientes (fora do repositório).
