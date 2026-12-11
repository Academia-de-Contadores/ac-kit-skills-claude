# Academia — Skills Contábeis

Vinte e uma skills: dezenove especialistas, ac-instalar-skills e ac-feedback, com seus arquivos de apoio. Consulte .claude-plugin/plugin.json para a versão do pacote e VERSION.json no ZIP publicado para o commit da distribuição.

| Especialista | Nome da skill | Para que usar |
|---|---|---|
| Fiscal | `ac-fiscal` | Triagem fiscal, notas/XML, matriz de conferência e pré-apuração revisável. |
| Departamento Pessoal | `ac-dp` | Admissão, folha, ponto, férias, afastamentos, rescisão, eSocial, SST e pró-labore: checklists e simulações revisáveis. |
| Societário | `ac-societario` | Abertura, alteração, baixa, viabilidade, documentos e minutas para revisão. |
| Processos do Escritório | `ac-processos-escritorio` | Transforma uma rotina real em processo, checklist, matriz de responsabilidades e plano de teste. |
| Conteúdo D.A.I. | `ac-estrategista-conteudo-dai` | Rascunhos completos de carrosséis, Reels, anúncios, sequências, CTAs e revisão de promessas. |
| Reforma com consulta à base Day | `ac-reforma-tributaria-rag` | Consulta o corpus Day quando a rede e o serviço estão disponíveis; apresenta fontes, lacunas e apoio local quando necessário. |
| Concierge do Combo da Reforma Sem Surto | `ac-concierge-combo-reforma-sem-surto` | Explicação prática de IBS/CBS/IS, adequação, documentos fiscais, ERP e comunicação com clientes. |
| Entrada de Clientes (beta) | `ac-entrada-clientes` | Cliente novo e transferência de contabilidade: checklist por departamento, acessos, riscos e handoffs. |
| Gestão no Notion | `notion-home-negocio` | Opera o Notion do escritório no template Home do Negócio 2.0: perfil da cópia, clientes, onboarding, tarefas do time e pergunta do dia. Exige o conector do Notion. |

Importe este plugin na sua conta Claude. Não contém configuração automática de permissões, conectores ou credenciais. O RAG exige transporte HTTP e serviço disponível. Consulte o guia externo.

Adaptações: menções de ambiente Codex no SKILL.md foram ajustadas para Claude; chamada $ac-* foi convertida para nome em linguagem natural. Na 1.3.0, o handoff de Reforma do Fiscal passou a apontar para ac-reforma-tributaria-rag, skill de consulta à base Day. Na 1.3.1, a IA do Combo voltou como ac-concierge-combo-reforma-sem-surto (Concierge do Combo da Reforma Sem Surto), renomeada para não confundir com a RAG. Fontes, regras de revisão e acervo preservados. Scripts de validação do repositório são materiais de origem e não precisam ser executados na instalação.

## Futuras instalações

Inclui também ac-instalar-skills, assistente de instalação e atualização por link, e ac-feedback, que prepara o relato de feedback para a aluna enviar à Academia. Total: vinte e uma skills. Não altera permissões automaticamente nem dispensa consentimentos da conta.

## Instalação por link

No Claude Code 2.1.275 ou posterior:

```text
/plugin install academia-skills-contabeis --marketplace Academia-de-Contadores/skills-escritorio-contabil-autogerenciavel-ia-alunas-producao
```

No Claude Chat/Cowork ou Codex, siga o [procedimento do kit](https://github.com/Academia-de-Contadores/skills-escritorio-contabil-autogerenciavel-ia-alunas-producao/blob/main/INSTALL.md).
