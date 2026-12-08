# Operar o navegador da contadora

Protocolo para qualquer receita de portal. Serve para o navegador integrado do
app Claude, para o Claude in Chrome e para o uso do computador (a IA vê a tela
e age com mouse e teclado). Use o que estiver liberado na sessão. Se nenhum
estiver, siga o modo guiado: a contadora clica e a IA só lê o que ela mandar
(texto copiado, captura de tela ou arquivo baixado).

## Antes de começar

1. Confirme que a IA está no computador da contadora, onde estão o certificado
   e o login dela. Nunca num navegador na nuvem.
2. Peça que ela já entre no portal na aba aberta (gov.br, certificado ou o
   acesso do órgão). **A IA nunca digita, lê, pede ou guarda senha, token,
   código de dois fatores ou certificado.**
3. Rode `roteiro_portal.py montar` e responda as perguntas pendentes. Com
   `gate`, só siga com o ok da contadora gravado (`aprovar`).
4. Combine a pasta de downloads: os arquivos vão para a pasta do pacote
   (`Clientes/<cliente>/<AAAA-MM>/<CÓDIGO>/`).

## Regras de operação

1. **Leia a página antes de agir.** Primeiro o texto da página (ou a árvore
   dela, se a ferramenta der), depois, se faltar, a captura de tela. Diga em
   uma linha onde está e o que viu.
2. **Uma ação por vez.** Clique ou preencha um campo, leia de novo, confira. Não
   encadeie ações sem ler o resultado de cada uma.
3. **Siga a receita, passo a passo.** O passo é o do roteiro. Tela diferente da
   receita, menu que não existe, campo novo, mensagem de erro ou aviso: pare e
   chame a contadora. Não adivinhe o caminho.
4. **Confira a tela com o roteiro.** Antes do passo `gate`, leia o resumo na
   tela, grave `tela.json` e rode `roteiro_portal.py conferir-tela`. Só aja com
   OK. DIVERGE ou RECUSADO: não faça o ato.
5. **Pare e chame a contadora** em captcha, dois fatores, pedido de certificado
   ou senha, janela do sistema, aviso de segurança, sessão expirada, mudança de
   perfil ou de empresa, e qualquer pedido de pagamento. Não contorne nem tente
   resolver o captcha.
6. **Nada de ato sem ok.** Emitir, gerar guia, transmitir, protocolar, pagar,
   enviar e assinar só depois do ok gravado e da conferência OK da tela.
7. **Não clique em dois lugares ao mesmo tempo** nem abra várias abas de
   portais diferentes. Uma aba por portal.
8. **Fim da sessão.** Diga o que foi feito e o que ficou parado. Não saia do
   portal por conta própria: a contadora decide.

## Baixar e salvar arquivos

1. Guias, certidões, recibos e protocolos são baixados pelo botão do próprio
   portal, para a pasta combinada. Se o portal abrir o PDF numa aba, peça que a
   contadora use "Salvar como".
2. Confira o nome e o tamanho do arquivo baixado. Arquivo vazio ou página de
   erro salva como PDF: não conta.
3. Para guia com código de pagamento, leia a linha digitável do PDF e rode
   `conferir_guia.py conferir` com o valor e o vencimento esperados. INVALIDA
   costuma ser erro de leitura: leia de novo. DIVERGE: não encaminhe a guia.
4. Registre com `roteiro_portal.py registrar --arquivo ...`. Ele grava nome e
   sha256. Depois, `pacote_entrega.py` leva isso ao `entrega.md`.

## Modo guiado (RFB, PGFN e procuração)

Portais da RFB e da PGFN não têm automação (IN RFB 2.320/2026, art. 13; Termo
de Uso da RFB, `softwares:ECAC-06`). Nesses portais, e em qualquer receita que
peça guiado:

1. A contadora clica e digita. A IA nunca toca no portal.
2. A IA diz, um passo por vez e com frases curtas, onde clicar ("clique em
   Certidões", "confira se o CNPJ é o do cliente", "me avise quando abrir").
3. A contadora responde, cola o texto da tela ou manda uma captura. A IA lê e
   confere com o roteiro. Se não bater, diz qual campo e para.
4. No passo do ato (gate), a IA pede o resumo da tela, confere (`conferir-tela`)
   e só então diz "pode clicar".
5. Depois do ato, a contadora salva o arquivo na pasta do pacote e avisa o nome.
   A IA lê o arquivo, confere o que dá (linha digitável, valores, nome do
   cliente) e registra.
6. **Procuração e autorização de acesso no e-CAC: a contadora sempre faz tudo.**
   A IA só explica e confere o resultado depois.

## O que a IA diz quando não pode seguir

Sempre em uma frase com o motivo e o que a contadora precisa fazer, por
exemplo: "O portal pediu o código do segundo fator. Digite você e me avise
quando a tela mudar." Nunca peça o código para a IA digitar.
