# Instalar as skills da Academia de Contadores no Claude

Guia para alunas da Mentoria Master • pacote 1.5.1 • 09/12/2026

## Comece pelo zip da área de membros

A única rota de instalação e de atualização do kit é o arquivo `academia-skills-contabeis-1.5.1.zip`, que fica na área de membros da Academia, na aula do kit. Você baixa o arquivo e o envia no Claude em Personalizar > Plugins > Adicionar > Enviar plugin. Não há link para colar, repositório para abrir nem comando para digitar.

Claude Code e Codex não são a rota oficial do kit. Se você usa um deles, chame o CS da Academia.

## O resultado esperado

Ao terminar, você terá vinte skills disponíveis (dezoito especialistas, uma de instalação e uma de feedback) na sua conta, para usar em novas conversas. Elas funcionam como especialistas que o Claude consulta conforme a tarefa. Não são contas separadas nem novos GPTs e não executam obrigações contábeis sozinhas.

O pacote foi preparado e validado estruturalmente. A instalação e o teste em sua conta ainda precisam ser feitos. O Claude pode orientar e conferir, mas não instala o plugin sozinho: o envio do zip e os cliques de consentimento, quando exigidos, são feitos por você.

## 1. Arquivos recebidos

- `academia-skills-contabeis-1.5.1.zip`: plugin com as vinte skills. É o arquivo principal e o único que você envia no Claude.
- `02-COMANDO-PARA-COLAR-NO-CLAUDE.txt`: pedido para o Claude conferir a instalação, a versão e duplicatas.
- `03-TESTE-EM-CONVERSA-NOVA.txt`: teste final de persistência.
- `06-ATUALIZAR-KIT.txt`: pedido para conferir e atualizar o kit quando sair versão nova.

Não extraia o zip do plugin antes de enviá-lo. Não renomeie o arquivo. Se baixou um kit com mais arquivos, envie só o zip do plugin.

## 2. Preparação no Windows

1. Abra o Claude Desktop atualizado e entre na SUA conta.
2. Confirme que usa o mesmo login quando acessa o Claude pelo navegador.
3. Abra Configurações > Capacidades e verifique se Execução de código e criação de arquivos está ligada. Se faltar essa opção ou estiver bloqueada em conta organizacional, o administrador precisa verificar a política.
4. Comece uma tarefa Cowork. Em versões que integram Chat e Cowork, comece a conversa e confira se as ferramentas necessárias estão disponíveis. Não é necessário instalar Claude Code para usar este pacote na conta.
5. Se precisar fornecer uma pasta, crie `Documentos/Academia-Skills` e selecione somente ela. Importar o ZIP pela interface não exige liberar todo o computador.

## 3. Permissões: configuração recomendada

| Controle | O que selecionar | Para que serve |
|---|---|---|
| Execução de código e criação de arquivos | Ligado | Permite o ambiente que carrega e usa skills |
| Aprovação da tarefa | Mantenha o modo atual | Conclua os consentimentos exigidos pelo aplicativo |
| Se o modo automático não existir | Aprovar manualmente | A instalação ainda pode ser concluída com os cliques solicitados |
| Pasta local, se necessária | Apenas Academia-Skills | Acesso aos arquivos usados nesta instalação |
| Rede para a skill RAG | Verificar acesso ao domínio específico quando necessário | Permite tentar a consulta externa |

Não é necessário selecionar “Ignorar todas as aprovações”. Essa opção remove a revisão automática e as pausas usuais; não torna a instalação permanente. Aprovar automaticamente também não garante ausência total de perguntas. A disponibilidade dos controles depende do plano e da versão.

As regras das próprias skills continuam distinguindo preparar um rascunho de enviar, protocolar, emitir, pagar, alterar sistemas ou transmitir obrigações. O pacote não liga Domínio, eSocial, WhatsApp, Drive ou outros sistemas automaticamente. Conectar esses serviços é uma configuração separada.

## 4. Instalar o plugin

1. Baixe `academia-skills-contabeis-1.5.1.zip` na área de membros, na aula do kit. Não extraia o arquivo.
2. No Claude, abra Personalizar > Plugins > Adicionar > Enviar plugin e escolha o zip.
3. Confirme que `academia-skills-contabeis` aparece na lista e está ligado.
4. Abra Personalizar > Habilidades/Skills > Meus e confira as vinte skills. Algumas versões agrupam as skills dentro do plugin.
5. Abra uma conversa nova e digite `/ac-` para ver as skills.

Baixar ou anexar o zip na conversa não instala: é preciso enviar em Personalizar > Plugins. O nome do botão pode variar com a versão do Claude e com o plano. Se não aparecer "Plugins" ou "Enviar plugin", ou se o Claude rejeitar o arquivo, não tente outra rota: anote o erro, tire um print e chame o CS.

Depois, se quiser, cole no Claude o conteúdo de `02-COMANDO-PARA-COLAR-NO-CLAUDE.txt` para conferir versão, plugin ligado e duplicatas.

## 5. Atualizar o kit

O kit não se atualiza sozinho. Quando sair versão nova, a Academia avisa no grupo e o zip novo fica na área de membros.

1. Baixe o zip novo na área de membros. Não extraia.
2. Envie em Personalizar > Plugins > Adicionar > Enviar plugin. Ele substitui o anterior.
3. Se o plugin aparecer duplicado, remova o antigo em Personalizar > Plugins.
4. Para saber a versão instalada, pergunte ao Claude: "qual versão do kit da Academia está instalada?" e compare com a versão escrita na aula.
5. Abra uma conversa nova e confira as vinte skills.

Você também pode colar `06-ATUALIZAR-KIT.txt` no Claude para ele conduzir a conferência.

## 6. Quais especialistas você pode chamar

| Especialista | Nome da skill | Para que usar |
|---|---|---|
| Fiscal | `ac-fiscal` | Triagem fiscal, notas/XML, matriz de conferência e pré-apuração revisável. |
| Departamento Pessoal | `ac-dp` | Admissão, folha, ponto, férias, afastamentos, rescisão, eSocial, SST e pró-labore: checklists e simulações revisáveis. |
| Societário | `ac-societario` | Abertura, alteração, baixa, viabilidade, documentos e minutas para revisão. |
| Lançamentos e OFX | `lancamentos-contabeis` | Concilia extrato bancário em PDF ou planilha, sugere contas pelo seu plano de contas e gera XLSX e OFX para importar no Domínio. |
| Notas fiscais (NFS-e) | `ac-notas-fiscais` | Prepara o lote de NFS-e no Emissor Nacional ou do MEI, confere com a ficha do cliente e guarda número, PDF e XML como evidência. A emissão só acontece depois do ok da contadora. |
| Contábil | `ac-contabil` | Fechamento contábil, lançamentos, ECD e integração da folha a partir dos POPs do escritório, com o que conferir no fim. |
| Gerente do escritório | `ac-assistente-escritorio` | Acha o POP certo para o pedido, monta o calendário do mês do cliente e chama o departamento e a executora. |
| Coleta de documentos | `ac-coleta-documentos` | Monta um pedido único ao cliente com o que cada POP precisa e confere o que chegou. |
| Portais do governo | `ac-portais-governo` | Prepara e guia o preenchimento nos portais; Receita, PGFN e procuração só no modo guiado, a contadora clica. |
| Domínio | `ac-dominio-operador` | Gera e confere o arquivo de importação do Domínio e organiza XML para importar. |
| Integra Contador | `ac-integra-contador` | Prepara o checklist do serviço da Receita para a contadora fazer no portal. |
| IRPF | `ac-irpf` | Triagem da declaração, conferência dos informes contra malha e registro do recibo. |
| Processos do Escritório | `ac-processos-escritorio` | Transforma uma rotina real em processo, checklist, matriz de responsabilidades e plano de teste. |
| Conteúdo D.A.I. | `ac-estrategista-conteudo-dai` | Rascunhos completos de carrosséis, Reels, anúncios, sequências, CTAs e revisão de promessas. |
| Reforma com consulta à base Day | `ac-reforma-tributaria-rag` | Consulta o corpus Day quando a rede e o serviço estão disponíveis; apresenta fontes, lacunas e apoio local quando necessário. |
| Concierge do Combo da Reforma Sem Surto | `ac-concierge-combo-reforma-sem-surto` | Explicação prática de IBS/CBS/IS, adequação, documentos fiscais, ERP e comunicação com clientes. |
| Entrada de Clientes (beta) | `ac-entrada-clientes` | Cliente novo e transferência de contabilidade: checklist por departamento, acessos, riscos e handoffs. |
| Gestão no Notion | `notion-home-negocio` | Clientes, onboarding, tarefas do time e pergunta do dia no template Home do Negócio 2.0. Exige o Notion conectado. |
| Instalação e atualização | `ac-instalar-skills` | Ajuda a instalar e atualizar o kit pelo zip da área de membros, confere versão, duplicatas e se a instalação ficou na conta. |

## 7. Comandos prontos para o dia a dia

Você pode chamar pelo nome, em português, sem decorar comandos com barra. Nos plugins, o Claude pode apresentar nomes com prefixo, como `academia-skills-contabeis:ac-fiscal`. Se a sua interface oferecer `/`, selecione a skill que aparecer na lista. Um modo como `/pre-apuracao` citado dentro de uma skill não é necessariamente um comando global do aplicativo.

### Fiscal

> Use a skill ac-fiscal para montar um checklist de pré-apuração mensal. Liste documentos, conferências e pendências; não calcule imposto sem dados.

### Departamento Pessoal

> Use a skill ac-dp para organizar a admissão de um empregado fictício. Monte documentos, etapas, responsáveis e pontos que dependem da CCT.

### Societário

> Use a skill ac-societario para preparar um checklist de alteração de endereço. Informe os dados de UF e município necessários e o que depende de validação local.

### Processos do Escritório

> Use a skill ac-processos-escritorio. Minha rotina é: receber documentos por e-mail, conferir uma lista e pedir faltantes. Transforme essas etapas em um processo com responsável e evidência. Marque lacunas sem inventar prazo.

### Conteúdo D.A.I.

> Use a skill ac-estrategista-conteudo-dai para criar um carrossel de 6 slides sobre organização do escritório contábil, sem prometer resultado garantido.

### Concierge do Combo da Reforma Sem Surto

> Use a skill ac-concierge-combo-reforma-sem-surto para preparar uma explicação introdutória da Reforma do Consumo para um cliente. Separe regra confirmada de ponto a validar.

### Reforma com consulta à base Day

> Use a skill ac-reforma-tributaria-rag. Consulte a base para listar dados necessários à análise de créditos de CBS. Informe se a consulta ocorreu e suas lacunas. Não use dados reais de cliente.

### Usar duas especialidades em sequência

> Use ac-fiscal para listar as conferências desta rotina. Depois, use ac-processos-escritorio para organizar essas conferências em etapas, responsáveis e evidências. Separe o que foi informado do que precisa de validação.

### Entrada de Clientes (beta)

> Use a skill ac-entrada-clientes. Um cliente fictício de comércio e serviços, com 2 funcionários, vem de outra contabilidade. Monte o checklist por departamento, os acessos pendentes e os handoffs. Não peça senhas.

### Gestão no Notion

Exige o Notion conectado em Configurações > Conectores e uma cópia do template Home do Negócio 2.0.

> Use a skill notion-home-negocio. Esta é a Home da minha cópia: [link]. Identifique onde ficam clientes, onboarding, tarefas do time e os controles de DP, Fiscal, Contábil e Legalização. Me mostre os links e o que não conseguiu confirmar. Não altere nada.

Se uma skill citar Contábil, Captação ou Guia de Operação, isso pode ser um encaminhamento previsto no conteúdo. Esses agentes NÃO fazem parte deste pacote. Não considere que foram instalados apenas porque apareceram na resposta.

## 8. Teste obrigatório em outra conversa

1. Termine a instalação.
2. Abra uma conversa nova, na mesma conta, sem anexar o pacote novamente.
3. Cole o conteúdo de `03-TESTE-EM-CONVERSA-NOVA.txt`.
4. Confira a lista da conta e, quando a interface mostrar, a leitura/ativação da skill durante a execução. Uma resposta “instalei” sozinha não serve como comprovação.

Critério de conclusão: vinte skills visíveis/ativas na conta ou dentro do plugin habilitado; uma skill carregada e usada em conversa nova; RAG marcada separadamente como consulta externa testada ou pendente. A leitura de um ZIP na conversa original comprova apenas acesso ao arquivo.

## 9. Teste da Reforma RAG

A skill contém as instruções e os schemas da consulta, mas não instala uma Action do ChatGPT nem um servidor MCP. Ela pode usar HTTP quando o ambiente permitir.

Domínio: `day-rag-chroma-actions.onrender.com`.

Peça ao Claude para seguir o contrato empacotado, testar `/health` e uma consulta pública em `/rag/search`. Nenhum dado de cliente é necessário para o teste. Uma liberação de rede não corrige serviço fora do ar ou retorno inválido. Se o plano apresentar lista de domínios permitidos e esse for o bloqueio, ajuste apenas o domínio necessário. Em conta organizacional, o administrador pode precisar fazer o ajuste.

Se falhar: as demais skills continuam utilizáveis; a RAG deve registrar a indisponibilidade e oferecer o apoio local permitido pelo contrato, sem alegar que consultou a base. Reavalie fatos normativos atuais em fonte oficial. Uma estimativa de cenário não é automaticamente uma alíquota oficial nem carga efetiva: em 20/11/2026, a CBS de 11,3% para 2027 é o cálculo do TCU, ainda pendente de resolução do Senado, e os 9,21% antigos do acervo estão superados.

## 10. Problemas comuns

| Situação | Próxima ação |
|---|---|
| “Só consigo usar neste chat” | Enviar o zip em Personalizar > Plugins > Adicionar > Enviar plugin; não basta anexar |
| “SKILL.md não encontrado” | Enviar o zip do kit em Personalizar > Plugins, não no importador de uma skill só |
| Habilidade desativada/cinza | Verificar execução de código, ativação e política da organização |
| Não aparece Plugins ou Enviar plugin | Atualizar o app, conferir plano e política da conta; se continuar, chamar o CS |
| RAG com erro/timeout | Registrar erro; distinguir rede, serviço e contrato; não reinstalar todas as skills |
| Limite de uso atingido | Aguardar a renovação do plano ou avaliar as opções da própria conta; mudar permissões não remove limites |
| Skill menciona outro agente | Confirmar se esse agente realmente está instalado; encaminhamento não é instalação |

Ao pedir ajuda à Mentoria, envie o nome da skill, o texto exato do erro e um print de Personalização com a lista. Não envie senha, token nem documentos reais de clientes para diagnosticar a instalação.

## 11. Quando chegar skill nova ou versão nova

A skill `ac-instalar-skills` fica instalada junto das demais. Ela ajuda a conferir a versão, achar plugin duplicado e confirmar que a instalação ficou na conta.

Pedido curto: “Use ac-instalar-skills para conferir se o kit da Academia está instalado certo e sem duplicata.”

Skill nova ou correção chega sempre num zip novo do kit na área de membros, e você o envia do mesmo jeito (seção 5). Instale só arquivo enviado pela Academia pela área de membros. Se aparecer outro arquivo ou link de outra origem, não instale e chame o CS. Se algo travar, envie ao CS o nome da skill, o texto exato do erro e um print de Personalização com a lista.

## Referências de configuração

- [Usar skills no Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
- [Criar e empacotar skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)
- [Instalar plugins na conta](https://support.claude.com/en/articles/13837440-use-plugins-in-claude)
- [Permissões do Cowork](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork)
- [Execução de código e rede](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude)

As origens do conteúdo estão no arquivo FONTES.json do plugin. O pacote é uma cópia versionada: mudanças só chegam a você num zip novo na área de membros.
