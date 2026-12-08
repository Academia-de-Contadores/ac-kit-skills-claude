# Checklist DPE-03: entrega da revisão de escala e implantação

> Meio de execução do POP DPE-03 (nível E1). A IA prepara e confere; quem clica, transmite, envia ou paga é a contadora. A IA nunca pede, lê, digita ou guarda senha, token ou certificado.

## 1. O que pedir antes de começar

- [ ] Aceite escrito e comprovante da primeira parcela (sem eles, não começa).
- [ ] Jornada de cada funcionário por dia (modelo `jornada-atual.exemplo.csv`) e horário de abertura e fechamento.
- [ ] Equipe com função, tipo de contrato e casos especiais (modelo `DPE-03-equipe.exemplo.csv`).
- [ ] Convenção coletiva do cliente (Mediador) e acordos de compensação ou banco de horas assinados.
- [ ] Relatório do simulador do kit (só a aba Relatório).

## 2. O que a IA confere

- [ ] Data de dados completos anotada (é dela que conta o prazo).
- [ ] Escala de hoje e escala nova de cada grupo rodadas no script `calculo_eventos.py jornada`: semana, repousos, dia acima de 8 horas, intervalo e as regras de 16/12/2026 e 16/12/2027.
- [ ] Escala nova sem redução de salário: as horas por semana não sobem sem acordo e o salário não cai.
- [ ] Casos especiais separados: estagiário não cobre escala; aprendiz sem hora extra nem banco de horas; menor de 18, gestante, noturno e cargo de confiança tratados à parte.
- [ ] Cláusulas da CCT sobre jornada, compensação, banco de horas, domingo e feriado anotadas; dia acima de 8 horas só com base coletiva.
- [ ] Nenhum dado estimado em solução apresentada como pronta.

## 3. Contas (só por script)

Toda conta de horas sai de `scripts/calculo_eventos.py jornada` (uma rodada por escala e por data). Custos dos caminhos: só do simulador do kit.

## 4. Onde a contadora age (gate)

- [ ] A contadora faz a revisão técnica e conduz a reunião de entrega.
- [ ] Ata, relatório, escala, comunicado e checklist de implantação enviados pela contadora, com pedido de confirmação escrita.
- [ ] Na implantação: aditivos assinados antes do início, ponto ajustado, alteração no eSocial com o tipo de jornada da NT 08/2026 e folha conferida.

## 5. Evidência para o pacote

- [ ] Pasta do cliente com as 5 subpastas.
- [ ] Saídas do script da escala de hoje e da nova.
- [ ] Ata e aceite escrito da entrega.
- [ ] Parcela final cobrada.

## 6. Pare se

- sem aceite ou sem primeira parcela
- falta a convenção coletiva
- jornada diária acima de 8 horas sem base coletiva
- aditivo não assinado antes do início
- qualquer sugestão de reduzir salário ou piso
- dado estimado usado como solução pronta

## 7. Fontes

- `dp:dp-014`: EC 141/2026: 42 horas semanais e 2 repousos a partir de 16/12/2026 e 40 horas a partir de 16/12/2027, sem redução de salário; cláusulas coletivas incompatíveis perdem efeito em 2 meses (art. 3º)
- `dp:dp-001`: CLT: jornada de 8 horas por dia (art. 58) e até 2 horas extras por dia, com adicional de no mínimo 50% (art. 59)
- `dp:dp-081`: Lei 605/1949: repouso semanal remunerado de 24 horas (art. 1º), a regra de 1 repouso que vale até 15/12/2026
- `dp:dp-036`: Mediador do MTE: CCT ou ACT registrada do cliente, com vigência e cláusulas de jornada, compensação e banco de horas
- `dp:dp-040`: Portaria MTP 671/2021 compilada: registro e controle de ponto (REP)
- `dp:dp-044`: eSocial, NT S-1.3 nº 08/2026: novos tipos de jornada (tpJornada 13 a 19) para a EC 141/2026, em produção a partir de 01/12/2026
