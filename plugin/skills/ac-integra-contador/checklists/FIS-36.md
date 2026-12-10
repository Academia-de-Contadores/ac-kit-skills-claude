# FIS-36 · Checklist da apuração do Simples com movimento (PGDAS-D)

> Meio do POP FIS-36 (nível A). Enquanto não houver contrato do Integra Contador
> (Serpro), quem faz o ato no sistema da Receita é a contadora, com o login dela
> (ou o cliente, com o dele). A IA prepara, confere antes e depois e monta o
> pacote. Ela não abre o e-CAC nem o PGDAS-D, não clica, não digita e não lê tela logada:
> sistemas da Receita Federal ficam sem automação (IN RFB 2.320/2026, art. 13,
> `comum:RFB-28`; Termo de Uso da RFB, item 7.2.2, `softwares:ECAC-06`).
> A IA nunca pede, lê, digita ou guarda senha, código de acesso ou certificado.

## O que pedir antes

| O que | De onde vem | Obrigatório |
|---|---|---|
| competência (mês e ano) | rotina do mês | sim |
| XML das notas de serviço do mês exportado do ISS (Curitiba ou São José dos Pinhais) | portal da prefeitura (FIS-34 ou rotina da contadora) | sim |
| confirmação do cliente de que não há notas de mercadoria nem outras receitas no mês | cliente | sim |
| relatório do Fator r e folha dos 12 meses (FS12): nos PA 11/2026 e 12/2026 de todas as atividades; nos outros meses, se a empresa tem Fator r | FIS-32 (`fator_r.py` da ac-fiscal) e DP | nos PA 11 e 12/2026, sempre; fora deles, quando tiver Fator r |

## Passos

1. **IA:** Somar as notas do XML de {competencia_br} e comparar com a receita que o Domínio apurou (tolerância de R$ 0,01).
2. **IA:** Se a empresa tem Fator r, conferir que o FIS-32 já rodou na competência e que o anexo (III ou V) está igual no Domínio.
   Nos PA 11/2026 e 12/2026 o PGDAS-D pede a FS12 de todas as atividades, mesmo sem Fator r, e não há mais escolha entre caixa e competência (`softwares:SN-03`): sem a FS12, parar.
3. **IA:** Conferir retenções de ISS nas notas (serviço com ISS retido muda o DAS).
4. **IA:** Montar o quadro para a contadora: receita por anexo, ISS retido, Fator r e valor do DAS que o Domínio mostrou.
5. **IA:** Não calcular o DAS: as tabelas dos Anexos não estão na base (LACUNA DE FONTE OFICIAL); o valor vem do Domínio e do PGDAS-D.
6. **Contadora:** Importa o XML e apura no Domínio (Movimentos, Apuração).
7. **Contadora (ato externo, gate):** Entra no e-CAC com o certificado dela, declara no PGDAS-D o período {competencia_br} do CNPJ {cnpj} ({razao_social}), transmite e gera o DAS.
8. **Contadora:** Baixa a declaração e o recibo e salva no portal do cliente e no Drive.
9. **IA, depois do ato:** Ler o recibo e a declaração: competência, receita declarada e valor do DAS batem com o quadro.
10. **IA, depois do ato:** Diferença entre o DAS do PGDAS-D e o do Domínio: parar e mostrar à contadora (Central de Soluções 654, `softwares:DOM-105`).
11. **IA, depois do ato:** Mensagem ao cliente com o DAS só depois do ok.

## Evidência que vai para o pacote

- recibo e declaração do PGDAS-D da competência
- DAS em PDF
- quadro de conferência salvo no pacote

## Pare se

- receita do XML diferente da apurada no Domínio
- Fator r abaixo de 28% ou não conferido no mês
- cliente não confirmou que não houve outras receitas
- captcha, certificado, erro ou tela diferente no e-CAC (a contadora resolve)

## Quando houver contrato do Integra Contador

Serviço PGDASD da API (`fiscal:FIS-KB-019`): declarar e gerar o DAS pela chamada oficial. Até lá, este checklist é o meio. A troca para a API só entra com o ok da
AC (contrato, certificado e procuração por serviço: `softwares:IC-02`).
