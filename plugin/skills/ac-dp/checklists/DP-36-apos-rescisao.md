# Checklist DP-36: após a rescisão

> Meio de execução do POP DP-36 (nível E1). A IA prepara e confere; quem clica, transmite, envia ou paga é a contadora. A IA nunca pede, lê, digita ou guarda senha, token ou certificado.

## 1. O que pedir antes de começar

- [ ] recibo de rescisão calculado (DP-37), com o líquido
- [ ] data da rescisão

## 2. O que a IA confere

- [ ] data limite = 10 dias do término (CLT, art. 477, § 6º), pela saída de `calculo_eventos.py rescisao` (`pagamento_ate`)
- [ ] valor da mensagem igual ao líquido do recibo
- [ ] o que precisa ser assinado: recibo, termo de quitação e o que mais o POP pedir

## 3. Onde a contadora age (gate)

- [ ] manda a mensagem no grupo ou por e-mail (depois do ok dela)
- [ ] cobra a assinatura

## 4. Evidência para o pacote

- [ ] mensagem enviada e cobrança da assinatura registradas na pasta da rescisão

## 5. Pare se

- valor ou data diferentes do cálculo
- prazo perto de vencer
- cliente sem resposta
- funcionário que se recusa a assinar

## 6. Fontes

- `dp:dp-001`: CLT: aviso prévio (art. 487), prazo de 10 dias para pagar a rescisão (art. 477, § 6º) e férias na rescisão (art. 146)
- `dp:dp-022`: eSocial, Tabela 19: motivos de desligamento
