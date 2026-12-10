# Checklist DP-14: fechamento de cliente sem colaborador (eSocial e DCTFWeb zerada)

> Meio de execução do POP DP-14 (nível E1). A IA prepara e confere; quem clica, transmite, envia ou paga é a contadora. A IA nunca pede, lê, digita ou guarda senha, token ou certificado.

## 1. O que pedir antes de começar

- [ ] lista dos clientes zerados da competência (planilha do fechamento)
- [ ] confirmação escrita de cada cliente: sem empregado, sem pró-labore, sem autônomo no mês

## 2. O que a IA confere

- [ ] CNPJ da lista igual ao do cadastro do cliente
- [ ] competência certa
- [ ] cliente da lista não tem folha calculada no Domínio na competência (senão não é zerado)
- [ ] folha aparece como Fechada no eSocial depois do ato; recibo da DCTFWeb zerada com saldo a pagar R$ 0,00

## 3. Onde a contadora age (gate)

- [ ] entra no eSocial com o certificado do escritório (login dela), perfil Procurador de Pessoa Jurídica, e encerra a folha com a solicitação de transmissão imediata da DCTFWeb
- [ ] assina no Assinadoc
- [ ] entra no e-CAC (login dela), salva o Recibo de Entrega da DCTFWeb zerada e põe no Drive e no Portal do Cliente (regra 6: nenhuma automação no e-CAC)

## 4. Evidência para o pacote

- [ ] confirmação do cliente registrada no pacote
- [ ] situação da folha 'Fechada' (print ou anotação)
- [ ] recibo da DCTFWeb zerada

## 5. Pare se

- cliente não confirmou que ficou sem movimento
- há pró-labore ou empregado no mês
- folha já fechada ou com eventos enviados
- tela do eSocial diferente da descrita no POP

## 6. Fontes

- `dp:dp-024`: MOS do eSocial S-1.3: fechamento da folha (S-1299) sem movimento
- `dp:dp-101`: Manual do Usuário Web Geral do eSocial: Gestão da Folha e Encerrar Folha
- `softwares:DOM-57`: Domínio: enviar eSocial sem movimento (alternativa pelo sistema)
- `softwares:DOM-127`: Domínio: DCTFWeb sem movimento
- `dp:dp-031`: DCTFWeb, Guia Rápido: antes, os eventos de fechamento do eSocial; DARF até o dia 20 (o prazo de entrega do guia, dia 15, está superado pela IN RFB 2.248/2025, dp:dp-243)
- `dp:dp-243`: IN RFB 2.248/2025: DCTFWeb até o último dia útil do mês seguinte; DARF até o dia 20
- `comum:RFB-28`: IN RFB 2.320/2026: acesso ao e-CAC e procurações; nenhuma automação no e-CAC, a contadora faz o ato
