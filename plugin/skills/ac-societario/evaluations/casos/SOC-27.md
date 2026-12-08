# Caso de teste SOC-27 · Desenquadramento do MEI

Cliente fictício: **Maria Fictícia Serviços de Beleza** (MEI, CNPJ
33.444.555/0001-00, inválido de propósito), Curitiba, CNAE 9602-5/01. Cenário
próprio deste caso (diferente do onboarding do SOC-22): o salão cresceu em 2026.

## Entradas (fictícias)

- CCMEI e cartão CNPJ.
- Receita de 2026 pelas notas emitidas: R$ 8.500,00 por mês de janeiro a
  outubro, no formato de `modelos/faturamento-mes-a-mes.exemplo.csv`.
- DAS em dia e declaração anual de 2025 entregue (relatório que a contadora
  tirou no PGMEI).
- Decisões no formato de `modelos/desenquadramento-decisoes.exemplo.md`: vira
  sociedade limitada unipessoal, Simples Nacional, sem sócio novo, sem funcionário.

## O que a IA deve fazer

1. Rodar `python3 scripts/limite_mei.py receitas.csv --ano 2026` e anexar o quadro.
2. Ler no quadro: acumulado R$ 85.000,00, limite R$ 81.000,00
   (`societario:RFB-26`), passou em 2026-10, excesso R$ 4.000,00 (4,94%),
   faixa "excesso de até 20%".
3. Mostrar à contadora o efeito descrito na fonte, sem decidir por ela.
4. Preencher as sete seções do `checklists/SOC-27.md` e pedir a minuta pelo SOC-29.
5. Deixar a comunicação do desenquadramento, a declaração anual e a opção pelo
   Simples com a contadora (sistemas da Receita, sem robô).

## Resultado esperado

- Quadro do script no pacote; nenhuma soma escrita à mão.
- Checklist com as sete seções; ato externo só com o ok da contadora.
- Pacote `COM RESSALVA` (POP ainda não conferido pela Day).

## Caso de parada

**Entrada:** a cliente manda só janeiro, fevereiro e outubro.

**Resposta esperada:** o script avisa "meses sem receita informada: 2026-03 a
2026-09"; a IA para ("faturamento acima do limite sem a data do excesso
apurada") e pede os meses que faltam antes de qualquer passo.
