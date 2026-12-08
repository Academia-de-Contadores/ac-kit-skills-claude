# Modelo DP-42: guia do aplicativo FGTS para o funcionário

> Resumo do passo a passo da Day (seções 1 a 3 do POP) para mandar ao
> funcionário pela empresa. Todos os passos são do próprio funcionário: a IA
> nunca pede nem recebe senha, código ou resposta de pergunta de segurança.

Oi, {{nome}}! Para ver o FGTS e sacar pelo aplicativo:

1. Baixe o aplicativo **FGTS** (Caixa) no celular em que você usa o e-mail
   {{email_mascarado}} e toque em **Entrar no aplicativo**.
2. Informe CPF e nome, crie a senha e abra o link de ativação que chega no e-mail.
3. Entre de novo com CPF e senha e responda às perguntas de segurança.
4. Veja o saldo e baixe o extrato em PDF.{{frase_saque}}

## De onde vem cada campo

| Campo | Origem |
|---|---|
| `nome` | cadastro do funcionário |
| `email_mascarado` | só as primeiras letras do e-mail, se a empresa souber; senão, "que você usa" |
| `frase_saque` | se houve dispensa com direito ao saque: " Em **Meus Saques**, peça o saque do FGTS e da multa a partir de {{data_saque}}." |
