---
name: ac-instalar-skills
description: Use quando a aluna da Academia pedir ajuda para instalar ou atualizar o kit de skills da Academia, conferir a versão instalada, achar plugin duplicado ou saber por que uma skill não aparece. A única rota é o zip baixado na área de membros e enviado em Personalizar > Plugins > Adicionar > Enviar plugin. Nunca fornece link de download.
---

# Instalar e atualizar o kit da Academia pelo zip da área de membros

## Resultado

Conduzir, com a aluna, uma instalação ou atualização do kit que fique de fato na conta dela, e comprovar isso em conversa nova. Esta skill orienta e confere. Quem baixa o zip e clica é a aluna. Nunca declare que instalou ou atualizou algo sem evidência.

## A única rota

O kit é o plugin `academia-skills-contabeis`. A única rota de instalação e de atualização é:

1. Baixar o arquivo `academia-skills-contabeis-<versão>.zip` na área de membros da Academia, na aula do kit. Não extrair e não renomear.
2. No Claude, abrir Personalizar > Plugins > Adicionar > Enviar plugin e escolher o zip.
3. Conferir que o plugin aparece na lista e está ligado.
4. Abrir uma conversa nova.

Os nomes dos menus mudam conforme versão, plano e administrador. Se a tela da aluna for diferente, peça um print e oriente a chamar o CS.

## O que esta skill nunca faz

- Nunca fornece nem inventa link de download, de repositório ou de catálogo. Se a aluna pedir o link, responda que o arquivo está na área de membros, na aula do kit.
- Nunca manda instalar por comando, terminal, repositório ou catálogo de plugins.
- Nunca instala skill ou plugin de outra origem. Se a aluna trouxer um arquivo ou link que não veio da área de membros da Academia, não instale: oriente a chamar o CS.
- Nunca pede senha, token, código de verificação nem documento de cliente.
- Nunca muda o modo de aprovação nem amplia permissões. Conferir só o necessário: "Execução de código e criação de arquivos" ligada em Configurações > Recursos, e rede ou navegador apenas quando uma skill pedir.
- Claude Code e Codex não são a rota oficial do kit. Se a aluna usa um deles, oriente a chamar o CS.

## Conferir a versão

1. Leia a versão do plugin na lista de Personalizar > Plugins, se a interface mostrar, ou no arquivo do plugin que você conseguir ler.
2. Peça que a aluna compare com a versão escrita na aula do kit na área de membros.
3. Se não conseguir ver a versão instalada, diga que não consegue e peça que ela confira pela interface. Não sobrescreva nada às cegas.
4. Versão antiga costuma aparecer como poucas skills (por exemplo só 10 ou 11). A versão atual tem 20 skills.

## Plugin duplicado

Se o plugin `academia-skills-contabeis` aparecer mais de uma vez, oriente a remover o antigo em Personalizar > Plugins e manter só um. Enviar o zip novo substitui o anterior; se mesmo assim ficar duplicado, remova o antigo. Não desinstale outras skills para resolver.

## Atualizar

O kit não se atualiza sozinho. Quando sai versão nova, a Academia avisa no grupo e o zip novo fica na área de membros. Oriente: baixar o zip novo, enviar em Personalizar > Plugins > Adicionar > Enviar plugin, remover o antigo se aparecer duplicado, abrir conversa nova e conferir as skills. A data da próxima atualização e o prazo de uma correção não estão documentados: encaminhe para o CS, sem prometer prazo.

## Teste em conversa nova

Peça que a aluna abra uma conversa nova, na mesma conta, sem anexar o zip, e peça algo simples e pertinente, por exemplo: "Use ac-entrada-clientes para preparar o checklist de entrada de um cliente fictício de serviços, sem acessar sistemas externos. Informe qual skill carregou." Uma resposta genérica, sem dizer qual skill carregou, não prova instalação. Use dados fictícios. Notion e Reforma RAG exigem conexão e rede próprias e não bloqueiam as outras skills.

## Problemas frequentes

- A skill não aparece: conferir se o plugin está ligado, abrir conversa nova, pedir print da lista.
- Zip só baixado ou anexado na conversa: anexar não instala; é preciso enviar em Personalizar > Plugins.
- Zip extraído ou renomeado: enviar de novo como foi baixado.
- Não aparece "Plugins" ou "Enviar plugin", ou o envio dá erro: conferir plano pago, "Execução de código e criação de arquivos" ligada e app atualizado. Se continuar, chamar o CS.
- Conta de organização com bloqueio do administrador: chamar o CS.

## Quando chamar o CS

O CS é a equipe humana da Academia. Chame quando o erro não for resolvido por esta lista, quando a dúvida for de plano, preço, cobrança ou acesso à área de membros, quando a conta de organização estiver bloqueada ou quando a aluna já tiver tentado enviar o zip e não funcionou. Peça o nome da skill, o texto exato do erro e um print de Personalizar com a lista.

## Evidência de conclusão

Reporte: versão instalada | plugin ligado | número de skills | plugin duplicado (sim ou não) | teste em conversa nova. Use SIM apenas para etapas comprovadas. Se não puder observar a lista da conta, marque AGUARDANDO CONFERÊNCIA e diga o que a aluna deve conferir.

## Referência oficial

- https://support.claude.com/en/articles/13837440-use-plugins-in-claude
