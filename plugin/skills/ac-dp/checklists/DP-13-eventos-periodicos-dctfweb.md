# Checklist DP-13: eventos periódicos do eSocial e guia da DCTFWeb

> Meio de execução do POP DP-13 (nível E1). A IA prepara e confere; quem clica, transmite, envia ou paga é a contadora. A IA nunca pede, lê, digita ou guarda senha, token ou certificado.

## 1. O que pedir antes de começar

- [ ] folha do mês já averiguada pelo cliente (saída do DP-11)
- [ ] relatório de encargos da empresa no Domínio (Relatórios → Encargos → Empresa)

## 2. O que a IA confere

- [ ] competência e tipo da folha da tela de Eventos Periódicos iguais aos da folha averiguada
- [ ] S-1200 e S-1210 em Validados antes do S-1299
- [ ] depois do fechamento, o saldo a pagar da DCTFWeb é igual ao INSS e às retenções do relatório de encargos; diferença vira DIVERGE e o caminho é a solução DOM-118
- [ ] guia e recibo salvos na pasta do cliente com o nome da competência

## 3. Onde a contadora age (gate)

- [ ] envia S-1200 e S-1210 e depois o S-1299 com transmissão imediata da DCTFWeb no Domínio
- [ ] entra no e-CAC com o certificado (login dela), em Assinar e Transmitir DCTFWeb, emite a guia e o recibo (regra 6: nenhuma automação no e-CAC)
- [ ] envia a guia ao cliente pelo WhatsApp

## 4. Evidência para o pacote

- [ ] recibo da DCTFWeb e DARF em PDF na pasta do cliente
- [ ] conferencia-dctfweb.md com os dois totais e a situação

## 5. Pare se

- folha ainda não averiguada pelo cliente
- evento rejeitado ou parado em Processamento
- saldo da DCTFWeb diferente do relatório de encargos
- competência errada na tela

## 6. Fontes

- `dp:dp-024`: MOS do eSocial S-1.3: eventos periódicos S-1200, S-1210 e fechamento S-1299
- `dp:dp-016`: leiautes do eSocial S-1.3 dos eventos S-1200, S-1210 e S-1299
- `dp:dp-031`: DCTFWeb, Guia Rápido: antes, os eventos de fechamento do eSocial; DARF até o dia 20 (o prazo de entrega do guia, dia 15, está superado pela IN RFB 2.248/2025, dp:dp-243)
- `dp:dp-243`: IN RFB 2.248/2025: DCTFWeb até o último dia útil do mês seguinte; DARF até o dia 20
- `dp:dp-029`: página oficial da DCTFWeb (IN RFB 2.237/2024): manuais e guia
- `softwares:DOM-119`: Domínio: enviar eventos periódicos ao eSocial
- `softwares:DOM-115`: Domínio: transmitir a DCTFWeb
- `softwares:DOM-118`: Domínio: identificar diferenças da folha na DCTFWeb
- `comum:RFB-28`: IN RFB 2.320/2026: acesso ao e-CAC e procurações; nenhuma automação no e-CAC, a contadora faz o ato
