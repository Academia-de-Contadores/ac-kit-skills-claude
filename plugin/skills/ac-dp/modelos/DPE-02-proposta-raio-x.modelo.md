# Modelo DPE-02: proposta, ligação e cobrança do Raio-X 6x1

> Meio do POP DPE-02 (nível E1). O preço sai de
> `scripts/calculo_eventos.py preco-raio-x` (régua interna do método em
> `dados/regua-raio-x.json`, não é norma) e a margem é conferida no FIN-03
> antes de enviar. Os números da dor vêm só do simulador do kit, sempre como
> estimativa e arredondados para baixo. Proposta com campo entre chaves não
> sai. Quem envia, cobra e emite a NFS-e é a contadora.

## Proposta curta

**Revisão de escala e jornada · {{cliente}} · proposta nº {{numero}}**

1. **O problema:** a partir de 16/12/2026 a jornada passa a 42 horas por semana com 2 folgas
   e, a partir de 16/12/2027, a 40 horas (Emenda Constitucional 141/2026). Estimativa do
   simulador para manter a equipe como está, com hora extra: {{estimativa_manter}}.
2. **O que entregamos:** diagnóstico da equipe, simulação de custos de cada caminho, nova escala,
   relatório, recomendação por escrito, reunião de entrega, comunicado à equipe, modelo de
   aditivo de compensação quando for o caso e suporte até {{fim_suporte}}.
3. **Investimento:** {{preco}} ({{memoria_preco}}). {{implantacao}}
4. **Pagamento:** {{pagamento}}. O trabalho começa depois da primeira parcela.
5. **Limites:** não inclui {{limites}}. Aditivos e acordos são revisados pelo advogado da empresa.
6. **Validade:** {{validade}}.

## Roteiro da ligação (8 minutos)

| Tempo | Etapa | Fala |
|---|---|---|
| 0 a 1 min | Abertura | {{abertura}} |
| 1 a 2 min | Alerta | a regra nova e a data, sem prometer economia |
| 2 a 5 min | Diagnóstico | perguntas do POP (funcionários, sábado, horários, mínimo por horário, hora extra, CCT, acordos, horista, planos, quem decide) |
| 5 a 6 min | Dor | {{frase_dor}} (um número só, do simulador, como estimativa) |
| 6 a 8 min | Próximo passo | reunião: {{opcao_1}} ou {{opcao_2}} |

## Follow-up

| Dia | Mensagem |
|---|---|
| 0 | PDF da proposta: "Segue a proposta que conversamos. Qualquer dúvida, me chama." |
| 2 | áudio de 30 a 40 s retomando o ponto que mais preocupou o cliente |
| 5 | "A proposta vale até {{validade}}. Quer que eu reserve a data da entrega?" |
| 7 | ligação pedindo a decisão |
| 30 | retomada |

## Cobrança e NFS-e (separada do honorário mensal)

Descrição sugerida no kit: "Consultoria de revisão de escala de trabalho e simulação de custos
de pessoal, conforme proposta nº {{numero}}". Código de serviço: {{codigo_servico}} (a
contadora confirma no município do escritório).

## De onde vem cada campo

| Campo | Origem |
|---|---|
| `preco`, `memoria_preco`, `pagamento` | script: `calculo_eventos.py preco-raio-x` (`preco`, `memoria`, `pagamento`) |
| `estimativa_manter`, `frase_dor` | relatório do simulador do kit (entrada) |
| `cliente`, `numero`, `validade`, `fim_suporte`, `limites`, `implantacao` | contadora |
| `codigo_servico` | contadora (município do escritório) |
