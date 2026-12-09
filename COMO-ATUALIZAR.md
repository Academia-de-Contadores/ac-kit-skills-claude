# Manutenção do kit

Este repositório é a distribuição pública. `plugin/skills/` contém as cópias revisadas entregues às alunas. As origens e commits ficam em `plugin/FONTES.json`.

## Alterar o kit

1. Edite a skill, guia ou comando pertinente. Para uma nova skill, crie `plugin/skills/<nome>/SKILL.md` com frontmatter name/description e recursos necessários.
2. Atualize a versão em `plugin/.claude-plugin/plugin.json`, o catálogo/guia e a origem em `plugin/FONTES.json` quando mudar o conteúdo distribuído. O build também registra o commit, distinguindo revisões.
3. Rode `python3 -m pip install -r requirements.txt` e `python3 scripts/build.py`. O diretório dist é gerado e não é versionado.
4. Revise o conteúdo e faça commit/push em main (ou revise uma PR antes de mesclar).
5. Aguarde o workflow “Validar e publicar kit” ficar verde. O zip do plugin que vai para a área de membros é o `academia-skills-contabeis.zip` gerado em `dist/`, renomeado com a versão (por exemplo `academia-skills-contabeis-1.5.1.zip`). A aluna só recebe o arquivo pela área de membros.

O workflow roda em push de main e manualmente. Cada commit publicado recebe uma release `kit-<SHA completo>`, preservando versões anteriores. A release é só um arquivo de trabalho da equipe; a aluna não a usa. Uma repetição do mesmo workflow não sobrescreve uma release existente.

## Atualizações nos repositórios de origem

Alterar ac-agente-fiscal ou outra origem não atualiza este pacote sozinho. Traga deliberadamente a versão escolhida para plugin/skills, preserve as adaptações Claude, atualize FONTES.json e valide antes de publicar. Isso evita propagar uma mudança incompatível sem revisão. Nenhum agendamento externo foi criado.

## Permissões

O pacote não altera permissões de contas, não distribui credenciais, não contém hooks de autoaprovação e não remove validações profissionais. O modo automático é selecionado pela aluna na interface quando disponível.

## Retorno a uma versão anterior

Use o zip da versão anterior, guardado pela Academia, e envie-o em Personalizar > Plugins > Adicionar > Enviar plugin, preservando personalizações. Não apague releases para corrigir uma nova versão: corrija o conteúdo e gere outro zip.

## Instalação e atualização (1.5.1)

A única rota ensinada à aluna é o zip da área de membros, enviado em Personalizar > Plugins > Adicionar > Enviar plugin. O fluxo canônico está em INSTALL.md. Mantenha README, os arquivos de docs/ e ac-instalar-skills alinhados com ele. Nenhum texto do kit deve mandar a aluna para link, catálogo, endereço de repositório ou comando de terminal. Rode `python3 -m unittest discover -s tests -v` e `python3 scripts/build.py`. Teste o zip enviando-o numa conta Claude real e registre o resultado separadamente.
