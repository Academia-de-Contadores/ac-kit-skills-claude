# Manifesto do Knowledge do GPT

## Estado online atual

- **GPT:** `ac.reforma-tributaria-rag`
- **Editor:** https://chatgpt.com/gpts/editor/g-6a1b93a521b4819189fda957bcf00115
- **Arquivos:** 8/8
- **Última comprovação binária:** 2026-09-09
- **Nova confirmação visual de nomes e contagem:** 2026-09-20
- **Local preservado:** `live-2026-08-22/`

Em 2026-09-20 o Builder autenticado voltou a exibir os mesmos oito nomes. A
interface de inventário não expõe hashes; portanto, os SHA-256 abaixo são os da
última comparação byte a byte, concluída em 2026-09-09. Os arquivos locais
continuam iguais a esses hashes.

| Nome original exibido no GPT | SHA-256 conhecido | Bytes |
| --- | --- | ---: |
| `01-uso-obrigatorio-action.md` | `caa4d777c848e2c3bb76821c78c58438e88afd5764d1b3120affc80549c1a7c2` | 551 |
| `02-contrato-ciclo-vida.md` | `05a592e8d1cf83cf9eb1d219e5429c459cbfd90ea3d01e301803304d397b3bd5` | 544 |
| `03-hierarquia-fontes.md` | `405981cdcec01733ebf7a66b3ceef68cef5c644aa103f63ed972d5800d28dfe4` | 467 |
| `04-dfe-erp-classificacao.md` | `a5c9f68d2ee0a5a396ad8aa64ed8f6d8c950bed31de65832c7214f45f5475e7d` | 407 |
| `05-calculos-e-projecoes.md` | `fbbfea7fb20e7a2a39cbf16fd773254539da2e8308d76d3b6cbe40933ed33049` | 410 |
| `06-pedagogia-e-resposta-cliente.md` | `e7967beb43a7d075fafd7fc9c45e1d85a935b92aca0b61eb13c3f52abc1089ba` | 415 |
| `07-cronograma-e-lacunas.md` | `43eb7c0f2ebed41fc0de5900d9e21b10fcd768ce5c8324583d9a3b754e504ce8` | 294 |
| `08-resposta-segura.md` | `4c85b53f3f85bd0c07df540a0320ac29d0cb2c150e911cfae31c6d7c540c0002` | 355 |

## Captura histórica preservada

`original/` registra a cópia privada do GPT
`g-6a7259edf2688191b44cec56ff3b7221`, obtida em 2026-08-07. Seus nomes e
conteúdo diferem do Knowledge do GPT online atual; a pasta permanece intacta
como evidência histórica.

| Arquivo histórico | SHA-256 | Bytes |
| --- | --- | ---: |
| `original/01-INSTRUCOES-GPT-ACTIONS-RAG.md` | `aea4cd93446acc095a2dbf17ef2c48a09cd5862e4b07c2323284914f17d22fb8` | 3268 |
| `original/02-REQUISITOS-RETRIEVAL.md` | `e1451f787d632b0f2f66647fbafb75513f4586a331f3bd643c0f0d77c811c9c0` | 1875 |
| `original/03-GAPS-CRITICOS-ANTES-DOS-240-TESTES.md` | `bae7d563b631d906457ff1d1dd69c56aa6bc828ff749f5fb15548911ac442d1b` | 1686 |
| `original/04-MAPA-COBERTURA-LEGAL-E-ARTIGOS.md` | `a2d750d58e8dd31b4ebe426611adc44b0b29699e834eb7b115f3d72c736aa4b1` | 2108 |
| `original/05-MAPA-DFE-XML-ERP.md` | `b324682535242452f1a1357b82e00a8e93647223909a9ad008bf04c52b63ea27` | 2150 |
| `original/06-MAPA-SIMPLES-CREDITOS-SPLIT-CASHBACK.md` | `07d20efd53f806b8c96d34eeada8fa50fc951b048477d1b2a82ff7853ec4f991` | 1459 |
| `original/07-REGRAS-DE-NAO-CALCULAR.md` | `cf9d10a45334a9df98ed8f1e91b990aae17ef677405a666e9abc829a0ba8ad50` | 1248 |
| `original/08-GUIA-REFORMA-SEM-SURTO-DAY.md` | `696c99a6ea200ef0f19fbc94c59d386b40d823754d3330aab485472837611271` | 56005 |

## Correção de legislação em 2026-12-10

Por decisão da AC (auditoria de legislação de 07/12/2026), cinco arquivos de
`original/` receberam correção mínima, marcada no texto com "(atualizado em
10/12/2026)": 01, 03, 04, 05 e 08. Os SHA-256 e bytes da tabela acima são os da
captura histórica e não valem mais para esses cinco arquivos. O que mudou:
PIS e Cofins extintos em 01/01/2027 (não em 2029), alíquotas 8,8% e 17,7%
marcadas como projeção superada, cashback (LC 214, art. 118), cesta básica
(Anexo I), IPI e Zona Franca, NT 2025.002 v1.60, NFS-e, Decreto 13.194/2026 e
Resolução CGIBS 23/2026. O corpus RAG online (`day_rtc_v2_3_20260801`) não foi
reingerido: esta mudança fica para o responsável pelo RAG.
