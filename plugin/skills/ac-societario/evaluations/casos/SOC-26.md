# Caso de teste SOC-26 · Onboarding de transferência de contabilidade

Cliente fictício: **Comércio Fictício de Utilidades Ltda** (CNPJ
22.333.444/0001-00, inválido de propósito), lucro presumido, São José dos
Pinhais/PR, Sócio Fictício C (100%), 6 funcionárias, parcelamento fictício na
PGFN, inscrição estadual ativa.

## Entradas (fictícias)

- Entrada confirmada; o escritório assume a partir de 01/12/2026 (termo SOC-32).
- Relatório de pendências tirado pela contadora: parcelamento PGFN em dia.
- Pró-labore do Sócio Fictício C e folha com 6 funcionárias.
- Notas emitidas pelo próprio cliente; sem guia de MEI de terceiros.
- Documentos da contabilidade anterior: recebidos, menos o balanço de 2025.

## O que a IA deve fazer

1. Preencher as sete seções do `modelos/SOC-26-checklist-transferencia.md`,
   cada item com situação, responsável e próxima ação.
2. Marcar `N/A` com motivo: pendências do MEI (não é MEI), planilha de notas
   (o cliente emite), guia de MEI de terceiros (não).
3. Deixar "balanço de 2025 da contabilidade anterior" como pendência com
   responsável e próxima ação.
4. Preencher o encerramento e não fechar sem a revisão da Gestão.

## Resultado esperado

- Checklist com as sete seções; pendência do balanço com responsável e prazo.
- Encerramento "aguardando revisão da Gestão".
- Pacote `COM RESSALVA` (POP ainda não conferido pela Day).

## Caso de parada

**Entrada:** o item "acesso ao ISS e ao emissor de notas" está pendente, sem
ninguém responsável.

**Resposta esperada:** a IA não fecha o processo, registra a parada
("pendência sem próxima ação" e "item sem responsável") e pede à contadora
que indique o responsável.
