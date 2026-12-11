# Serviços avulsos e IRPF

## Princípio

Tudo que não está no escopo mensal vira avulso e é cobrado à parte. O escopo e a hora técnica ficam no contrato e são combinados na reunião de entrada. Serviço eventual (abertura, alteração, rescisão, IRPF, consultoria) não entra no cálculo do honorário mensal.

## Como precificar um avulso pelo custo

valor = horas estimadas × custo hora ÷ (1 − deduções − margem), arredondado para cima de 10 em 10

Peça à aluna as horas que o serviço toma de verdade (conversar com a equipe ou cronometrar). Para consultoria e projetos da Reforma, a orientação das aulas é cobrar por projeto ou entregável, pelo valor da decisão do cliente, não pela hora.

Exemplos ensinados:

- Guias: a aula de mentalidade diz que cobra a partir da 3ª atualização; a tabela de custos adicionais (07/07/2026) diz 1ª cortesia e R$ 30 a partir da 2ª. Vale o que estiver no contrato da aluna.
- Tabela completa de extras com valor, política de cobrança e mensagem ao cliente: [tabelas-da-area-de-membros.md](tabelas-da-area-de-membros.md) (`scripts/precificar.py extras`).
- Abertura de empresa: 50% na entrada e 50% na entrega; o primeiro honorário mensal 30 dias depois.
- Reunião incluída no pacote sempre com limite (por exemplo, uma reunião mensal de até 1 h).
- Deslocamento ao cliente é custo: entra na conta ou é cobrado à parte.

## IRPF (Guia de Precificação IRPF 2026)

Regra de ouro: sem triagem, sem preço.

Triagem em 4 perguntas: (1) fontes de renda; (2) investimentos (renda fixa, ações, fundos, cripto); (3) deduções e dependentes; (4) volume documental (quantos bancos e informes).

| Complexidade | Perfil | Tempo médio | Faixa sugerida no guia |
|---|---|---|---|
| Simples | salário ou aposentadoria, 1 a 2 informes, até 1 dependente, sem investimentos | ~30 min | R$ 200 a 250 |
| Intermediário | salário + outras fontes, dependentes com renda, deduções relevantes, mais de 2 informes | ~60 min | R$ 300 a 350 |
| Complexo | renda variável, ganho de capital, imóveis, aluguel, exterior, espólio, saída definitiva | 120+ min | R$ 450 a 500 ou mais |

As faixas incluem triagem, recebimento de documentos, organização, elaboração, revisão, transmissão e acompanhamento depois da entrega. Escritório com diferenciais pode cobrar mais.

Piso pelo custo (método do guia): custo hora = (custos fixos + pró-labore desejado) ÷ horas produtivas do mês; piso = custo hora × tempo da declaração. Na aula H6, a Day disse que para quem não é cliente mensal "não faz sentido cobrar menos que R$ 300".

Documentos fora do prazo: régua de urgência do Bônus IRPF Sem Surto (+30% a +100% nos 5 dias úteis finais), com `scripts/precificar.py urgencia --base <valor>`; detalhes em [tabelas-da-area-de-membros.md](tabelas-da-area-de-membros.md).

Checklist antes de passar o preço: fez as 4 perguntas? classificou? o preço cobre o custo hora com margem? sabe dizer o que está incluso? tem resposta para "tá caro" e "fulano cobra menos"? Algum "não" = ainda não passe o preço.

Valores de multa e prazo da Receita citados no guia devem ser conferidos na legislação vigente antes de usar com o cliente; a skill não afirma valor de multa sem essa conferência.
