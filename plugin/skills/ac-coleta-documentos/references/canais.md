# Canais: como pedir, receber e guardar os documentos

Esta nota serve a `montar_pedido.py` e `conferir_recebidos.py`. Ela diz por
onde o cliente manda, o que precisa de ok da contadora e onde cada arquivo
fica. Nenhuma regra fiscal ou legal está aqui; por isso não há id de fonte.

## Ato externo e ok da contadora

| Ação | É ato externo? | Regra |
|---|---|---|
| Montar o pedido, a mensagem e a cobrança | não | a IA faz sozinha |
| Ler a pasta de entradas e abrir os arquivos que chegaram | não | só leitura, no computador da contadora |
| Mandar o pedido ou a cobrança (WhatsApp ou e-mail) | **sim** | só depois de `montar_pedido.py aprovar`; o ok vale para aquele texto e aquela lista (hash) |
| Pedir ao cliente que reenvie um arquivo ilegível | **sim** | é cobrança: mesmo ok |
| Copiar o arquivo recebido para a pasta do mês | não | `conferir_recebidos.py registrar-no-pacote` |
| Responder dúvida do cliente fora do pedido | **sim** | rascunho para a contadora; a IA não improvisa promessa, prazo ou preço |

Quem envia: a contadora, ou a IA pelo conector que ela liberou (Gmail, Drive,
WhatsApp), com o login dela. Depois de enviar, registre com
`marcar-enviado --via contadora` ou `--via conector`. O script recusa sem ok
válido ou se o texto mudou depois do ok.

## Drive (conector)

1. A contadora conecta o Drive no Claude e diz qual pasta é do escritório.
2. O cliente sobe os arquivos na pasta dele, ou a contadora baixa do WhatsApp
   e do e-mail e coloca lá.
3. A IA lista a pasta do mês, baixa para a pasta local de entradas e roda
   `conferir`. Não apaga, não move e não compartilha nada do Drive sem pedido.
4. Sem conector: a contadora copia os arquivos para `entradas/` do mês e a IA
   trabalha só com a pasta local.

## E-mail

- O cliente responde o e-mail do pedido com anexos. A contadora (ou a IA, com
  o conector de e-mail dela) salva os anexos em `entradas/`.
- Anexo com nome genérico (`scan001.pdf`, `IMG_2031.jpg`): a IA abre, descobre
  o que é e grava no `recebidos.json` (mapa) em qual documento do pedido ele
  entra.

## WhatsApp

- O cliente manda foto, PDF ou áudio. A contadora exporta os arquivos e salva em
  `entradas/`. A IA não lê a conversa inteira: só o que a contadora separar.
- Foto cortada, tremida ou sem dados legíveis: marque `legivel: false` no mapa
  com a observação; a cobrança já sai pedindo outra.
- Valor ou informação dita por áudio (por exemplo, "o capital é 10 mil"): a IA
  anota no mapa como observação e a contadora confirma por escrito.

## Nomes e pastas

Pasta do escritório da contadora (nunca no GitHub nem no kit):

```text
Clientes/<cliente>/<AAAA-MM>/entradas/      tudo que o cliente mandou no mês
Clientes/<cliente>/<AAAA-MM>/<CÓDIGO>/      pacote de cada POP (entrega.md, entradas/)
```

- Nome do arquivo: `<documento>-<AAAA-MM>.<ext>`, em minúsculas, sem acento,
  com hífen (`planilha-ponto-2026-11.xlsx`, `cnh-socio-a.jpg`). Nome assim
  casa sozinho com o documento do pedido; nome genérico exige o mapa.
- Não renomeie o original sem avisar: o hash (sha256) do controle é do arquivo
  como chegou. Se renomear, rode `conferir` de novo.
- O mesmo arquivo serve a vários POPs: guarde uma vez em `entradas/` do mês e
  rode `registrar-no-pacote` para cada pacote.

## LGPD em uma linha

Peça e guarde só o que o POP precisa, na pasta do escritório; nada de cliente
(arquivo, nome real ou mensagem) vai para o GitHub, para o kit ou para teste.
Base legal e prazo de guarda: LACUNA DE FONTE OFICIAL (a AC define com quem
responde pela LGPD).
