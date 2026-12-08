# Casos de teste do FIS-42 · acesso ao Receita/PR

Receita: `portais/fis-42-cadastro-receita-pr.md` da ac-portais-governo. Modelo:
`modelos/FIS-42-solicitacao-acesso.exemplo.csv` da ac-fiscal.

## Caso 1: sócio com e-CPF (pacote de exemplo)

- **Cliente:** Comércio Fictício de Utilidades Ltda (contribuinte do ICMS no PR).
- **Entradas:** solicitante Sócio Fictício C (CPF 333.444.555-00), tem e-CPF.
- **O que a IA faz:** preenche o formulário no navegador da contadora, confere
  com o cadastro e para no gate; o sócio assina com o e-CPF dele.
- **Resultado esperado:** formulário conferido e termo pronto para assinar;
  ressalva de LACUNA DE FONTE OFICIAL (norma do termo não está na base).

## Caso 2: sem e-CPF

- **Resultado esperado:** termo impresso, lista de passos (firma, postagem em
  até 30 dias, custo do solicitante) e a contadora avisada do prazo.

## Caso 3: solicitante que não é sócio nem contadora (parada)

- **Resultado esperado:** pendência; a contadora confirma quem é o usuário.
