# Checklist DP-15: fechamento do DP de cliente sem movimento (eSocial)

> Meio de execução do POP DP-15 (nível E1). A IA prepara e confere; quem clica, transmite, envia ou paga é a contadora. A IA nunca pede, lê, digita ou guarda senha, token ou certificado.

## 1. O que pedir antes de começar

- [ ] lista dos clientes zerados da competência (planilha do fechamento)
- [ ] confirmação escrita de cada cliente: sem empregado, sem pró-labore, sem autônomo no mês

## 2. O que a IA confere

- [ ] CNPJ da lista igual ao do cadastro do cliente
- [ ] competência certa
- [ ] cliente da lista não tem folha calculada no Domínio na competência (senão não é zerado)
- [ ] folha aparece como Fechada no eSocial depois do ato

## 3. Onde a contadora age (gate)

- [ ] entra no eSocial com o certificado do escritório (login dela), perfil Procurador de Pessoa Jurídica, e encerra a folha com a solicitação de transmissão imediata da DCTFWeb
- [ ] assina no Assinadoc

## 4. Evidência para o pacote

- [ ] confirmação do cliente registrada no pacote
- [ ] situação da folha 'Fechada' (print ou anotação)

## 5. Pare se

- cliente não confirmou que ficou sem movimento
- há pró-labore ou empregado no mês
- folha já fechada ou com eventos enviados
- tela do eSocial diferente da descrita no POP

## 6. Fontes

- `dp:dp-024`: MOS do eSocial S-1.3: fechamento da folha (S-1299) sem movimento
- `dp:dp-101`: Manual do Usuário Web Geral do eSocial: Gestão da Folha e Encerrar Folha
- `softwares:DOM-57`: Domínio: enviar eSocial sem movimento (alternativa pelo sistema)
