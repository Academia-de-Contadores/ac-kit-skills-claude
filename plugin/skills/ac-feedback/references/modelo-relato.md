# Modelo do relato

Use exatamente estes campos, nesta ordem, uma linha cada. Máximo de 900 caracteres no total, para o link do WhatsApp abrir com o texto inteiro.

```
#FEEDBACK-IA
Tipo: <não fez | fez errado | fez pela metade | travou | sugestão | elogio>
Skill: <nome da skill, ou "não identificada">
Pedi: <o que a aluna pediu, em uma frase, sem dados de cliente>
Aconteceu: <o que o Claude fez ou respondeu, em uma ou duas frases>
Esperava: <o que deveria ter acontecido>
Ambiente: <chat | Cowork | Claude Code> · <Windows | Mac | não identificado> · kit <versão ou "não identificada">
```

## Exemplo (fictício)

```
#FEEDBACK-IA
Tipo: fez pela metade
Skill: ac-dp
Pedi: checklist de admissão de um funcionário CLT de um cliente do comércio
Aconteceu: listou os documentos, mas não trouxe os prazos do eSocial e parou sem avisar
Esperava: checklist completo com prazos e o que eu preciso pedir ao cliente
Ambiente: chat · Windows · kit 1.4.4
```

Para `sugestão` e `elogio`, o campo "Aconteceu" descreve o que funcionou ou a situação, e "Esperava" traz a sugestão. Se um campo não se aplica, escreva "não se aplica".
