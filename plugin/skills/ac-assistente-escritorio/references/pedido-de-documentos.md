# Pedido de documentos e briefing

## De onde sai a lista

A lista sai da ficha do POP (o bloco `ficha:` no começo do arquivo do POP), não
da memória. Depois de achar o POP, rode:

```bash
python3 scripts/buscar_pop.py --documentos FIS-63
```

A saída traz quatro partes, e cada uma tem um uso:

| Parte da ficha | O que fazer com ela |
|---|---|
| `entradas` | Um item numerado por entrada, na ordem da ficha. Use `origem` e `formato` quando estiverem preenchidos. Entrada com `muda_resultado: true` ou `obrigatorio: true` que não chegar para o trabalho. |
| `entrevista` | Perguntas que mudam o resultado. Faça no máximo 3 numa mensagem e só as que os documentos ainda não respondem. |
| `pare_se` | Situações em que você para e chama a contadora. Confira cada uma no que chegou antes de passar o trabalho à skill. |
| `entrega` | O que a contadora recebe no final. Vai no briefing e no pacote de entrega. |

Se a saída disser "Ficha não encontrada", use a coluna `entradas` do mapa e o
passo a passo do POP, e avise que a lista não foi conferida.

## Mensagem para a contadora

Curta, em português do dia a dia, numerada. Exemplo para FIS-63 (emitir NFS-e
no Emissor Nacional):

> Para emitir as notas de novembro da Padaria Sol, preciso de:
>
> 1. Lista das notas a emitir: tomador (CNPJ ou CPF), descrição do serviço,
>    valor e data. Pode ser planilha ou print.
> 2. Ficha fiscal do cliente com código de tributação nacional, NBS e alíquota
>    do ISS. Se não tiver ficha, me diga e eu peço para a skill fiscal montar.
> 3. Se houver retenção (ISS, INSS, IR), o contrato ou o pedido do tomador.
>
> Com isso eu deixo o lote pronto para você conferir. A emissão só acontece
> depois do seu ok, no seu computador, com você já logada no portal.

Regras:

- Diga para que serve cada documento só quando não for óbvio.
- Peça o formato que a skill consegue ler: XML de nota, PDF de extrato ou
  OFX, planilha. Foto só quando não houver outro jeito.
- Nunca peça senha, token ou certificado. Peça para a contadora estar logada.
- Se `entradas` na ficha do POP estiver vazio ou listado em `a_conferir`, termine com:
  "Lista montada a partir do POP, ainda não conferida pela Day."
- Junte as perguntas da `entrevista` que faltam (no máximo 3) no fim da mesma
  mensagem, para a contadora responder tudo de uma vez.

## Conferência do que chegou

| Documento | Situação | Observação |
|---|---|---|
| 1. Lista das notas | recebido | 12 notas, competência 11/2026 |
| 2. Ficha fiscal | faltando | muda o resultado: não sigo sem ela |
| 3. Contrato do tomador | não se aplica | sem retenção |

"Muda o resultado" é tudo que altera valor, tributo, cliente, competência ou o
que vai para um órgão. Isso para o trabalho. O resto segue marcado. Quando a
ficha marca a entrada com `muda_resultado: true`, ela para o trabalho mesmo que
pareça pequena.

Depois da tabela, passe pela lista `pare_se` da ficha. Se alguma situação
aparecer no que chegou (por exemplo, no FIS-63, "cliente MEI (usar FIS-59)"),
pare, diga qual foi e chame a contadora. Não passe o trabalho à skill.

## Briefing para a skill

Passe para a skill do departamento, nesta ordem:

1. POP: código, título e caminho do arquivo.
2. Cliente e competência.
3. O que a contadora quer receber no final (o produto do POP).
4. Documentos recebidos, com o nome de cada arquivo.
5. Respostas da entrevista do POP.
6. Lacunas e o que foi decidido sobre elas.
7. Se há ato externo (`ato_externo` da ficha), o gate (`gate_humano`) e qual
   executora faz, ou se é manual.
8. Onde gravar o pacote de entrega:
   `Clientes/<cliente>/<AAAA-MM>/<CÓDIGO-POP>/entrega.md`, no formato do
   `contrato-entrega.md` da skill do departamento.

Peça à skill que entregue o serviço feito, não um checklist. O serviço só
termina quando o pacote de entrega está gravado. Se a ficha diz que o POP não
foi conferido (`conferido_por: pendente`), o pacote sai no máximo COM RESSALVA. Se ela não puder
fechar algum ponto (classificação final, regra sem fonte oficial), ela marca
só aquele ponto para a contadora decidir e entrega o resto pronto.
