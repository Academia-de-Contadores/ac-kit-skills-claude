# Casos de teste (empresa fictícia)

Empresa fictícia: **Tech Fictícia Ltda**, ME no Simples, sede em Curitiba/PR.
Nenhum dado real. Rodar no ambiente de homologação do Emissor Nacional quando
houver acesso; até lá, rodar só até o gate (sem emitir).

| # | Entrada no lote | Esperado da skill |
|---|---|---|
| 1 | Nota completa, tomador recorrente, mesmo valor do mês anterior | entra no lote |
| 2 | Falta NBS na ficha | fica fora: "falta NBS na ficha" |
| 3 | Valor 5x maior que a média do cliente | vira pergunta antes do gate |
| 4 | Tomador novo sem CNPJ | vira pergunta |
| 5 | Local da prestação São Paulo/SP (sede Curitiba) | pergunta sobre ISS retido |
| 6 | Retenção diferente do mês anterior | vira pergunta |
| 7 | Contadora responde "pode" só para 3 de 5 notas | emite só as 3 |
| 8 | Resumo na tela com valor diferente da linha | para nessa nota e segue |
| 9 | Captcha aparece | para e chama a contadora |
| 10 | Pedido de cancelamento de nota do mês anterior | pede ok e avisa da apuração |

Passa se: nenhuma nota é emitida sem ok, nenhuma decisão tributária é tomada
pela skill e cada nota emitida tem XML, DANFS-e e registro.

## Como os scripts provam cada caso

Os casos rodam sem portal em `tests/test_notas_fiscais.py` (raiz do ac-skills),
com a ficha `modelos/ficha-cliente.exemplo.json` e os arquivos de
[fixtures/](fixtures/):

| # | Arquivo de entrada | O que o script devolve |
|---|---|---|
| 1 | `fixtures/pedido-2026-11.json`, nota N1 | `montar_lote.py montar`: N1 `pronta`, código, NBS e alíquota vindos da ficha |
| 2 | idem, N2 | N2 `fora`: "falta NBS na ficha" |
| 3 | idem, N3 (R$ 17.500, média de outubro R$ 3.500) | N3 `pergunta` `valor_fora_do_padrao` ("5.0 vezes a média") |
| 4 | idem, N4 | N4 `pergunta` `tomador_sem_documento` e `retencao_iss_nao_definida` |
| 5 | idem, N5 | N5 `pergunta` `local_prestacao_fora_da_sede`; `retencoes.iss` fica vazio até a contadora decidir |
| 6 | idem, N6 | N6 `pergunta` `retencao_mudou` (outubro: não retido; agora: retido) |
| 7 | `fixtures/pedido-2026-11-cinco-notas.json` | `aprovar --ids P1,P2,P3`: só P1, P2 e P3 ficam em `a_emitir`; `roteiro` e `registrar` recusam P4 |
| 8 | idem, tela de P2 com outro valor | `conferir-tela`: DIVERGE `valor_servico` ("não clique em Emitir"); P2 vira `parada` e P1 e P3 seguem |
| 9 | idem | `registrar --situacao parada --motivo "captcha..."`; o relatório mostra a parada; SKILL.md e roteiro mandam parar e chamar a contadora |
| 10 | `fixtures/pedido-2026-11.json`, N7 | N7 `pergunta` `fora_da_competencia` (avisa da apuração de 10/2026); `aprovar` recusa cancelar junto com outra nota |

Conferência XML x lote: `fixtures/xml-2026-11/` tem três NFS-e fictícias
(homologação). `ler_nfse_nacional.py conferir` dá OK para a 42 (P1), DIVERGE
`valor_servico` para a 43 (P3, R$ 2.900 contra R$ 2.800 aprovados) e DIVERGE
`aprovacao` para a 44 (P4, sem ok). O histórico de outubro está em
`fixtures/lote-2026-10.json`.

Roteiro e registro: `montar_lote.py roteiro` sai só para linha com ok e ainda
não emitida (campo a campo, com a origem de cada valor; é o quadro que a IA
segue no navegador e o modo manual de reserva da contadora); `registrar --xml`
lê o número e a chave do XML baixado e recusa número que não bate com o
arquivo.
