# Modelo SOC-32 · Termo de solicitação de transferência de contabilidade

> O texto é o do POP da Day, com cada lacuna virando `{{campo}}`. A IA
> preenche e prepara a mensagem para o cliente encaminhar ao contador
> anterior. Assinatura do representante legal e envio só com o ok da contadora.
>
> Por que a data importa: pela Res. CFC 1.590/2020 (`contabil:ctb-024`), as
> obrigações acessórias das competências do contrato anterior ficam com a
> contabilidade anterior, mesmo que vençam depois (art. 10), e ela comunica os
> fatos ao novo responsável (art. 8º) e devolve livros e documentos na forma do
> distrato (art. 9º). Data no meio do mês divide a competência: só com acordo
> escrito entre os dois escritórios, decidido pela contadora.

---

**TERMO DE SOLICITAÇÃO DE TRANSFERÊNCIA DE CONTABILIDADE**

Pelo presente, a empresa:

**{{razao_social_cliente}}**, pessoa jurídica de direito privado, inscrita no CNPJ/MF sob o nº **{{cnpj_cliente}}**,

vem, por meio deste, **informar e solicitar formalmente a transferência da escrituração contábil, fiscal, trabalhista e demais obrigações acessórias**, para a nova empresa contábil:

**{{razao_social_escritorio}}**, inscrita no CNPJ/MF sob o nº **{{cnpj_escritorio}}**,
CRC: **{{crc_escritorio}}**,
Contadora Responsável: **{{nome_contadora}}**.

Informamos que a nova contabilidade assumirá as referidas obrigações a partir do dia **{{data_inicio_extenso}} ({{data_inicio}})**, sendo esta a data oficial de início dos serviços prestados por {{razao_social_escritorio}}.

Solicitamos a gentileza de, se aplicável, facilitar a transferência das informações, documentos, livros e demais dados necessários à continuidade da escrituração contábil e regularidade fiscal e trabalhista da empresa acima citada.

Sem mais para o momento, subscrevemo-nos.

{{cidade}}, {{data_termo}}.

______________________________
**{{nome_representante}}**, representante legal de {{razao_social_cliente}}

---

## De onde vem cada campo

| Campo | De onde vem |
|---|---|
| `razao_social_cliente`, `cnpj_cliente` | cartão CNPJ |
| `razao_social_escritorio`, `cnpj_escritorio`, `crc_escritorio`, `nome_contadora` | cadastro do escritório (nunca o exemplo da Day) |
| `data_inicio` | contadora, com o cliente; sem data: parar |
| `nome_representante` | contrato social: quem tem poderes de representação; sem poderes: parar |
| `cidade`, `data_termo` | escritório |

## Mensagem para o cliente encaminhar ao contador anterior

```
Olá! A {{razao_social_cliente}} transferiu a contabilidade para
{{razao_social_escritorio}} a partir de {{data_inicio}}. Segue o termo
assinado. Pedimos que nos encaminhem os documentos da lista anexa (SOC-30) e
nos avisem de qualquer fato que devamos conhecer. Obrigado!
```

## Conferências

- data de início definida e, se cair no meio do mês, acordo escrito sobre a competência;
- quem assina tem poderes de representação;
- dados do escritório do cadastro, não do exemplo;
- empresa sem contador anterior: o termo não se aplica (outro caminho, SOC-23).
