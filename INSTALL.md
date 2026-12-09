# Instalar o kit da Academia no Claude

Este procedimento acompanha o pedido de instalação feito pela aluna. Não amplia permissões nem autoriza ações fora dessa instalação.

## Rota única: o zip da área de membros

A única rota de instalação e de atualização do kit é o arquivo `academia-skills-contabeis-1.5.1.zip`, baixado na área de membros da Academia, na aula do kit, e enviado no Claude em Personalizar > Plugins > Adicionar > Enviar plugin. O kit tem 20 skills. Serve para o Claude (Chat, Desktop e Cowork).

Não existe outra rota: nada de link, catálogo, endereço de repositório ou comando de terminal. O assistente nunca fornece link de download. Se a aluna pedir o link, responda que o arquivo está na área de membros, na aula do kit.

Claude Code e Codex não são a rota oficial do kit. Se a aluna usa um deles, chame o CS.

## Pré-requisitos

1. Plano pago do Claude. O Pro já serve. Os recursos dependem do plano, da versão e, em conta de organização, do administrador.
2. "Execução de código e criação de arquivos" ligada em Configurações > Recursos. Skills com scripts dependem disso: `lancamentos-contabeis`, `ac-dominio-operador` e `ac-irpf`.
3. Claude no navegador ou Claude Desktop, logada na própria conta.
4. Navegador integrado só se a skill pedir: `ac-notas-fiscais` e `ac-portais-governo`, com a contadora já logada no portal. `ac-reforma-tributaria-rag` precisa de rede. `notion-home-negocio` precisa do conector do Notion e de uma cópia do Home do Negócio 2.0.
5. Não é preciso liberar o computador todo. Se uma pasta for necessária, crie `Documentos/Academia-Skills` e selecione só ela. Não mude o modo de aprovação do Claude.

## Passo a passo

Instalar exige cliques da aluna no Claude. Ninguém instala por ela, e baixar ou anexar o zip na conversa não instala.

1. Baixe `academia-skills-contabeis-1.5.1.zip` na área de membros da Academia, na aula do kit. Não extraia o arquivo e não o renomeie.
2. No Claude, abra Personalizar > Plugins > Adicionar > Enviar plugin e escolha o zip.
3. O plugin `academia-skills-contabeis` aparece na lista. Confira que está ligado.
4. Abra uma conversa nova. Digite `/ac-` para ver as skills.

Os nomes dos menus mudam conforme versão, plano e administrador. Se a tela da aluna for diferente, peça um print e chame o CS.

## Atualizar

O kit não se atualiza sozinho. Quando sai versão nova, a Academia avisa no grupo e o zip novo fica na área de membros. Baixe o zip novo e envie do mesmo jeito. Se o plugin aparecer duplicado, remova o antigo em Personalizar > Plugins. Para saber a versão instalada, pergunte ao Claude: "qual versão do kit da Academia está instalada?" e compare com a versão escrita na aula.

## Conferir a instalação

1. Abra uma conversa nova, na mesma conta, sem anexar nada.
2. Em Personalizar > Plugins, confira que o plugin está ligado e que aparecem as 20 skills. Algumas versões agrupam as skills dentro do plugin.
3. Digite `/ac-` e veja a lista. Em plugin, o nome pode aparecer com prefixo, como `academia-skills-contabeis:ac-fiscal`.
4. Teste em conversa nova, sem anexar o zip: "Use ac-entrada-clientes para preparar o checklist de entrada de um cliente fictício de serviços, sem acessar sistemas externos. Informe qual skill carregou." Uma resposta genérica, sem dizer qual skill carregou, não prova instalação.

Notion e Reforma RAG exigem conexão e rede próprias e não bloqueiam as outras skills.

## As vinte skills esperadas

- ac-fiscal
- ac-dp
- ac-societario
- lancamentos-contabeis
- ac-notas-fiscais
- ac-contabil
- ac-assistente-escritorio
- ac-coleta-documentos
- ac-portais-governo
- ac-dominio-operador
- ac-integra-contador
- ac-irpf
- ac-processos-escritorio
- ac-estrategista-conteudo-dai
- ac-reforma-tributaria-rag
- ac-concierge-combo-reforma-sem-surto
- ac-entrada-clientes
- notion-home-negocio
- ac-instalar-skills
- ac-feedback

## Erros comuns

- Extrair o zip antes de enviar. Não extraia.
- Renomear o arquivo ou mudar a extensão.
- Só baixar ou anexar o zip na conversa. Baixar ou anexar não instala: é preciso enviar em Personalizar > Plugins.
- Plugin instalado, mas desligado na lista.
- Plugin duplicado depois de enviar o zip novo: remova o antigo.
- Testar em conversa antiga em vez de abrir conversa nova.
- Plano grátis: o kit pede plano pago.

## Quando chamar o CS

Chame o CS, a equipe humana da Academia, quando:

- o erro não está nesta lista;
- a conta é de organização e o administrador bloqueou algo;
- a dúvida é sobre plano, preço, cobrança ou acesso à área de membros;
- a aluna já tentou enviar o zip e não funcionou.

Peça: nome da skill, texto exato do erro e print de Personalizar com a lista. Nunca peça senha, token nem documento de cliente.

## Fonte oficial

- Plugins no Claude: https://support.claude.com/en/articles/13837440-use-plugins-in-claude
