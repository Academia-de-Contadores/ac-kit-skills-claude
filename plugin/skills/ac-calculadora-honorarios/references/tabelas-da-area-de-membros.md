# Tabelas da área de membros (referências com data)

Materiais baixados da área de membros em 09/12/2026. São valores do escritório da Day (Soluconte) ou sugestões de material de aula. Servem para a aluna comparar com a conta pelo custo, nunca como tabela de mercado nem preço obrigatório. Os números saem do script (`scripts/precificar.py`), com os dados em `dados/tabelas-area-membros-2026.json`.

## Tabela praticada do Simples Nacional (aula A5, Precificação Estratégica)

Comando: `python3 scripts/precificar.py tabela --faturamento 42000 --funcionarios 3`

| Faturamento mensal | Honorário base |
|---|---|
| até R$ 30 mil | R$ 497 |
| R$ 35 a 50 mil | R$ 597 |
| R$ 55 a 80 mil | R$ 697 |
| R$ 85 a 100 mil | R$ 797 a 897 |

- A base já inclui pró-labore e até 1 funcionário. Cada funcionário a partir do 2º: + R$ 47.
- Fórmula do material: honorário = base + (funcionários − 1) × R$ 47. Exemplos do material: R$ 42 mil com 3 funcionários = R$ 691; R$ 28 mil com 6 = R$ 732; R$ 90 mil com 2 = R$ 844.
- O material não cobre faturamento entre faixas (30 a 35, 50 a 55, 80 a 85 mil), acima de R$ 100 mil, Lucro Presumido, Lucro Real nem MEI. O script devolve "entre_faixas" ou "fora_da_tabela": nesses casos calcule pelo custo (`proposta`) e use a tabela só para comparar.
- Compare sempre com o sugerido pelo custo. Se a tabela der mais que o custo, ótimo; se der menos, o escritório da aluna é mais caro que o da Day e o preço dela é o do custo.

## Pacotes de serviço (aula A5, Como montar seus pacotes)

- **Essencial** (empresa pequena ou no início): escrituração fiscal básica, apuração, declarações obrigatórias, folha simples, suporte limitado, até X notas por mês.
- **Profissional** (operação regular): tudo do Essencial, mais volume, folha maior, relatórios gerenciais, reuniões trimestrais, suporte ampliado.
- **Premium** (cliente complexo ou estratégico): tudo do Profissional, planejamento tributário básico, reuniões mensais, acompanhamento de crescimento, prioridade, revisões de enquadramento, análises financeiras.
- **Inativo**: acompanhamento cadastral, declarações quando aplicável, monitoramento fiscal, certificado. Preço no mínimo da planilha.
- Todo pacote tem limite escrito: notas, funcionários, pró-labores, contas bancárias, reuniões, tipo de suporte e prazo de entrega.
- Preço de cada pacote: horas por mês × custo hora + margem, e conferir se faz sentido no mercado. O que estoura o pacote vira extra.

## Serviços fora do honorário mensal (tabela da Soluconte, 07/07/2026)

Comando: `python3 scripts/precificar.py extras` lista as 34 chaves; `extras --servico rescisao-extra --quantidade 2 --urgente` calcula.

Alguns valores: atualização de guia R$ 30 a partir da 2ª (1ª é cortesia); parcelamento R$ 250; reparcelamento R$ 300; certidões R$ 150 (uma grátis a cada 3 meses); admissão extra R$ 50; rescisão extra R$ 180; reprocessar folha por atraso do cliente R$ 150; balancete ou DRE extra R$ 250; consultivo ou reunião extra R$ 350 por hora; fiscalização a partir de R$ 500. Urgência (mesmo dia ou fora da fila): + 50%.

Política de cobrança dos adicionais (literal do material):
1. Serviço previsto no contrato mensal não é cobrado de novo.
2. Todo adicional é aprovado pelo cliente antes da execução.
3. Urgência pode ter acréscimo de 50%.
4. Órgão público, diligência, intimação, fiscalização ou alta complexidade: orçar antes.
5. Serviço gerado por atraso, informação incompleta ou erro do cliente pode ser cobrado pela tabela.
6. Serviço que depende de análise técnica pode ser ajustado pela complexidade.
7. Registrar a cobrança antes da execução, vinculada ao cliente.

Mensagem ao cliente (modelo do material): "Esse serviço não está incluso na rotina mensal contratada. O valor para execução é de R$ XX,XX, conforme nossa tabela de serviços adicionais. Podemos seguir com a execução?"

Atenção: a aula de mentalidade diz que a guia se cobra a partir da 3ª atualização; a tabela de 07/07/2026 diz a partir da 2ª. Use a regra do contrato da aluna e, se ela não tiver, mostre as duas.

## Urgência do IRPF (Bônus IRPF Sem Surto)

Comando: `python3 scripts/precificar.py urgencia --base 197`

Vale nos 5 dias úteis finais antes do prazo da Receita. Honorário = base × (1 + acréscimo): 5 ou mais dias antes, 0%; 4 dias, +30%; 3 dias, +50%; 2 dias, +75%; último dia, +100% e sem garantia de entrega. Base mínima recomendada no material: R$ 197 (o Guia de Precificação IRPF sugere R$ 200 a 250 para a declaração simples). A régua precisa estar na política de atendimento enviada ao cliente antes da temporada. Não somar com a urgência de 50% da tabela de extras.

Frase do material para o +30%: "Como estamos dentro da semana do deadline, sua declaração entra na tabela de urgência conforme combinado na Política de Atendimento: honorário com 30 por cento de acréscimo. Total: [valor]. Confirma pra eu começar?"

## Projeto de revisão de escala 6x1 (Raio-X 6x1 Lucrativo, material 09)

Comando: `python3 scripts/precificar.py projeto-6x1 --funcionarios 12 [--convencoes 2] [--implantacao]`

Projeto pago uma vez, fora do honorário mensal. Régua sugerida: R$ 500 até 5 funcionários (piso, mesmo com 1) + R$ 50 por funcionário a partir do 6º. Mais de uma convenção coletiva: cerca de + 20%. Implantação (folha, ponto e eSocial): régua + R$ 300. Acompanhamento mensal: a partir de R$ 150. Pagamento: à vista até R$ 750; 50% no aceite e 50% na entrega acima disso. Na primeira conversa, uma oferta só. Custo de entrega do material: cerca de 5 h (3 h de analista e 2 h da contadora), R$ 305 no exemplo; refaça com o custo hora da aluna.
