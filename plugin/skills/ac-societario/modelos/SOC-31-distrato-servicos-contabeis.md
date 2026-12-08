# Modelo SOC-31 · Distrato de serviços contábeis

> A parte 1 é o texto do POP da Day, com cada lacuna virando `{{campo}}`. A
> parte 2 traz cláusulas que a Res. CFC 1.590/2020 pede no distrato
> (`contabil:ctb-024`) e que o modelo da Day não tem: **a contadora decide se
> entram** (a Day valida o texto do POP). A IA preenche, lista o que ficou a
> validar e prepara a carta de entrega de documentos. Envio e assinatura só
> com o ok da contadora.
>
> O catálogo da base registra que o CFC noticiou uma alteração sobre o
> distrato, ainda não conferida (`comum:EDU-29`): conferir o texto vigente no
> site do CFC antes de usar a parte 2.

---

## Parte 1 · Texto do POP

**DISTRATO DE CONTRATO DE PRESTAÇÃO DE SERVIÇOS PROFISSIONAIS**

**CONTRATADA:** {{razao_social_escritorio}}, inscrita no CNPJ nº {{cnpj_escritorio}}, situada a {{endereco_escritorio}}, CEP {{cep_escritorio}}, na cidade de {{cidade_escritorio}}. Neste ato por sua representante legal Sra. {{nome_contadora}}, Contadora, portadora da Cédula de Identidade RG nº {{rg_contadora}} e CRC {{crc_contadora}}.

**CONTRATANTE:** {{razao_social_cliente}}, inscrita no CNPJ nº {{cnpj_cliente}}, situada a {{endereco_cliente}}, na cidade de {{cidade_cliente}}. Neste ato por seu(sua) representante legal {{nome_representante}}, portador(a) da Cédula de Identidade RG nº {{rg_representante}} e CPF nº {{cpf_representante}}.

Pelo presente Instrumento Particular, as partes acima devidamente qualificadas, doravante denominadas simplesmente **CONTRATANTE** e **CONTRATADA**, na melhor forma de direito, **distratam** a Prestação de Serviços Profissionais.

**CLÁUSULA PRIMEIRA** · A **CONTRATADA**, por força do instrumento ora distratado à Empresa, executou serviços até o mês de {{ultima_competencia}}.

**CLÁUSULA SEGUNDA** · A **CONTRATANTE**, por razões internas e próprias, decidiu desistir da continuidade do Contrato até agora vigente.

{{clausulas_parte_2}}

**CLÁUSULA {{numero_clausula_foro}}** · As partes elegem o Foro da Comarca de {{comarca}} para dirimir eventuais litígios decorrentes do ora acordado.

Assim, as partes assinam o presente instrumento em 02 (duas) vias de igual teor.

{{cidade}}, {{data}}.

______________________________          ______________________________
**CONTRATADA**                            **CONTRATANTE**

---

## Parte 2 · Cláusulas da Res. CFC 1.590/2020 (a contadora decide)

Numerar depois da cláusula segunda e passar o foro para a última.

- **Documentos (art. 7º):** "A CONTRATANTE se responsabiliza por receber os
  seus documentos que estão em posse da CONTRATADA, pessoalmente ou por
  representante indicado por escrito."
- **Forma e prazo da devolução (art. 9º):** "A CONTRATADA devolverá livros
  contábeis e auxiliares, documentos e arquivos das obrigações entregues ao
  Fisco, inclusive os eletrônicos, até {{data_devolucao}}, por {{forma_devolucao}},
  mediante protocolo."
- **Demonstrações do período (art. 9º, parágrafo único):** "Cabe à CONTRATADA
  elaborar as demonstrações contábeis do período de sua responsabilidade
  técnica, até {{ultima_competencia}}", salvo outra decisão escrita aqui.
- **Obrigações acessórias (art. 10):** "Cabem à CONTRATADA as obrigações
  acessórias das competências até {{ultima_competencia}}, ainda que vençam
  depois desta data", salvo outra decisão escrita aqui.
- **Comunicação ao novo responsável (art. 8º):** a CONTRATADA comunica ao novo
  responsável técnico os fatos de que ele deva tomar conhecimento.

Se o cliente não assinar o distrato, a Res. CFC 1.590/2020, art. 6º,
parágrafo único, manda notificar o cliente do fim da relação contratual, com
a confirmação da cessação das responsabilidades (modelo de notificação abaixo).

## Carta de entrega de documentos (protocolo)

```
Recebi de {{razao_social_escritorio}} os documentos e arquivos da
{{razao_social_cliente}} listados abaixo, em {{data_entrega}}.
{{lista_documentos}}
Nome: ______________  Assinatura: ______________
```

## Notificação de fim do contrato (quando o cliente não assina)

```
{{razao_social_cliente}}, comunicamos o fim da relação contratual de
prestação de serviços contábeis com {{razao_social_escritorio}}, com os
serviços prestados até {{ultima_competencia}}, e a cessação das
responsabilidades das partes a partir de {{data_fim}}. Os seus documentos
estão à disposição para retirada conforme combinado.
```

## Depois da assinatura (a contadora faz)

- renúncia do vínculo no serviço "Meus Clientes" da Receita Federal, se for o
  caso (`societario:RFB-12`; a renúncia é irretratável; sistema da Receita, sem robô);
- cancelar a cobrança no Asaas e dar baixa no Notion (financeiro).

## Conferências

- quem assina pelo cliente é o representante legal (contrato social);
- última competência igual à do contrato e à combinada;
- honorários em aberto ou multa: decisão da contadora e do financeiro, fora do distrato;
- campos sem dado listados como "a validar".
