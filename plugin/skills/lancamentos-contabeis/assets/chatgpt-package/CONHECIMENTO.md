# Conhecimento operacional

O OFX representa o extrato bancário. A classificação contábil fica no XLSX e pode orientar a configuração de históricos e contrapartidas no Domínio.

Campos mínimos de cada movimento:

- página;
- data;
- descrição original;
- descrição normalizada;
- documento;
- valor assinado;
- entrada/saída;
- código e conta sugeridos;
- justificativa;
- confiança;
- situação;
- pendência.

O Domínio usa `MEMO` como histórico do OFX e, na ausência, `NAME`.

Critérios de bloqueio:

- página não analisada;
- duplicidade;
- data inválida;
- sinal incompatível;
- diferença de saldo;
- conta inexistente;
- classificação ambígua;
- FITID duplicado;
- divergência XLSX↔OFX;
- importação não testada.

Fonte: https://suporte.dominioatendimento.com/central/faces/solucao.html?codigo=238
