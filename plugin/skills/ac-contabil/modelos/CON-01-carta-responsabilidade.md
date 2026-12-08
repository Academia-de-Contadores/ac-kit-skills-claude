# Modelo CON-01 · Carta de responsabilidade da administração

> O texto da carta é o do POP da Day (`pops/CON-01.md`): a IA não reescreve as
> cláusulas, só preenche os campos `{{...}}` com os dados conferidos e monta a
> lista de fatos relevantes para o cliente confirmar. O envio para assinatura
> sai só com o ok da contadora.
>
> Regras e fontes: a carta deve ser obtida ao término de cada exercício social,
> e a ITG 1000 traz no Anexo 1 o modelo sugerido (ITG 1000, itens 12 a 15 e
> Anexo 1, `contabil:ctb-005`); o contrato de serviços contábeis prevê a
> obrigação de entregar a carta, e o contratante deve fornecê-la anualmente
> para o encerramento do exercício; se ele recusar, a contadora avalia a
> justificativa e os riscos e adota salvaguardas (Res. CFC 1.590/2020, art. 2º,
> item 10, e art. 3º com o parágrafo único, `contabil:ctb-024`).

## 1. Campos da carta

| Campo no POP | Campo do modelo | De onde vem |
|---|---|---|
| [RAZÃO SOCIAL DA EMPRESA] | `{{razao_social}}` | cadastro do cliente |
| [CNPJ] | `{{cnpj}}` | cadastro do cliente |
| [NOME COMPLETO] | `{{representante_nome}}` | última alteração contratual (administrador) |
| [CPF] | `{{representante_cpf}}` | documento do representante |
| [CARGO/FUNÇÃO] | `{{representante_cargo}}` | última alteração contratual |
| [EXERCÍCIO ENCERRADO EM __/__/____ OU COMPETÊNCIA __/____] | `{{periodo_base}}` | contadora (exercício ou competência) |
| [NOME DO ESCRITÓRIO CONTÁBIL] | `{{escritorio_nome}}` | dados do escritório |
| [CRC E/OU CNPJ] | `{{escritorio_crc_cnpj}}` | dados do escritório |
| A/C: Responsável técnico contábil, CRC nº [CRC] | `{{contadora_crc}}` | dados do escritório |
| Endereço: [ENDEREÇO COMPLETO] | `{{escritorio_endereco}}` | dados do escritório |
| [CIDADE/UF], [DATA DA ASSINATURA] | `{{cidade_uf}}`, `{{data_assinatura}}` | cadastro do cliente e data do envio |

Os dados do representante, do período e dos fatos relevantes chegam no modelo
`modelos/carta-responsabilidade-dados.exemplo.md`.

## 2. Conferências antes de montar o PDF

| Conferência | Se não bater |
|---|---|
| O representante consta como administrador na última alteração contratual | parar: representante sem poderes |
| Período-base: exercício encerrado (regra da ITG 1000, item 14) ou competência pedida pela contadora | perguntar à contadora |
| Empresa tem estoque: a cláusula 2(c) fica, e o cliente confirma a contagem | sem resposta, parar |
| Fatos relevantes do período listados (processos, autuações, parcelamentos, contingências, mudanças societárias) | fato informado: a contadora decide como tratar antes do envio |
| Documentos do período todos recebidos | faltando: parar e pedir pela ac-coleta-documentos |
| Contadora revisou o texto preenchido | sem revisão, não enviar |

A ITG 1000 (Anexo 1) também pede, no modelo dela, o nome do sistema de gestão
usado pela empresa e a declaração sobre fraude de terceiros com efeito
material. O texto da Day cobre esses pontos de forma geral nas cláusulas 2(b)
e 3(b); incluir o nome do sistema é decisão da contadora.

## 3. Fatos relevantes para o cliente confirmar

| Fato | Resposta do cliente | Documento |
|---|---|---|
| Processos judiciais ou administrativos | {{processos}} | {{doc_processos}} |
| Fiscalizações, notificações ou autos de infração | {{autuacoes}} | {{doc_autuacoes}} |
| Parcelamentos | {{parcelamentos}} | {{doc_parcelamentos}} |
| Contingências, garantias ou contratos relevantes | {{contingencias}} | {{doc_contingencias}} |
| Mudanças societárias no período ou depois dele | {{mudancas_societarias}} | {{doc_mudancas}} |
| Estoque: contagem física no fim do período | {{estoque}} | {{doc_estoque}} |
| Fatos depois do período-base que mudam as contas | {{eventos_posteriores}} | {{doc_eventos}} |

## 4. Mensagem de envio (só depois do ok da contadora)

```
Olá, {{representante_nome}}! Segue a Carta de Responsabilidade da
Administração da {{razao_social}}, referente a {{periodo_base}}, para a sua
assinatura {{forma_assinatura}}. Antes de assinar, confira a lista de fatos
relevantes que você nos informou: {{resumo_fatos}}. Qualquer ponto que não
esteja certo, me avise antes de assinar.
```

`forma_assinatura`: "pela plataforma de assinatura eletrônica (link abaixo)"
ou "com o seu certificado digital", conforme o cliente informou.

## 5. Se o cliente recusar

Não insistir nem mudar o texto. Registrar a recusa com a justificativa dele no
pacote e chamar a contadora: ela avalia os riscos e as salvaguardas (Res. CFC
1.590/2020, art. 3º, parágrafo único, `contabil:ctb-024`).
