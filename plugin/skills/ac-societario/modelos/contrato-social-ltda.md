<!-- modelo: contrato social de constituição de sociedade limitada (Paraná). Uso: scripts/montar_abertura.py -->
<!-- base: modelo "contrato social de constituição" do Manual de Registro de Sociedade Limitada, Cap. III (societario:FED-15, IN DREI 81/2020, Anexo IV, compilado até a IN DREI 01/2024). Ato oficial, texto do modelo usado como está; adaptações marcadas na nota de cada cláusula. -->
<!-- marcador "obrigatoria: N" = inciso do Cap. II, Seção I, item 4 do FED-15 que a cláusula atende; o script confere os 10 incisos -->
# CONTRATO SOCIAL DE {{denominacao_maiusculas}}
<!-- fonte: título "contrato social ou expressões análogas": FED-15, Cap. II, Seção I, item 2, I -->

{{qualificacao_socios}}

{{resolvem}}, em comum acordo, constituir uma sociedade limitada, mediante as condições e cláusulas seguintes:
<!-- fonte: preâmbulo: FED-15, Cap. II, Seção I, item 3, I (nome, nacionalidade, estado civil e regime de bens, data de nascimento se solteiro, profissão, CPF e endereço) e fórmula "Resolve(m), em comum acordo (se for o caso), constituir uma sociedade limitada" do modelo do Cap. III; CC art. 997, I -->

## CLÁUSULA {{clausula}} · DO NOME EMPRESARIAL
<!-- obrigatoria: I -->

{{texto_nome}}
<!-- fonte: modelo do FED-15, Cap. III, "Do nome empresarial (art. 997, II, do CC)"; com nome fantasia, redação incluída pela IN DREI 01/2024 no mesmo modelo; regras do nome: FED-15, Cap. II, item 4.1, IN DREI/MEMP 1/2025 (societario:FED-60) e CC art. 1.158 -->

## CLÁUSULA {{clausula}} · DA SEDE
<!-- obrigatoria: III -->

A sociedade terá sua sede no seguinte endereço: {{endereco_sede}}.
<!-- fonte: modelo do FED-15, Cap. III, "Da sede (art. 997, II, do CC)"; endereço completo (logradouro, número, complemento, bairro, município, UF e CEP): FED-15, Cap. II, item 4, III -->

## CLÁUSULA {{clausula}} · DO OBJETO SOCIAL
<!-- obrigatoria: IV -->

A sociedade terá por objeto o exercício das seguintes atividades econômicas: {{objeto_social}}.
{{#se objeto_na_sede}}

Parágrafo único. Em estabelecimento eleito como Sede (Matriz) será(ão) exercida(s) a(s) atividade(s) de {{objeto_social}}.
{{/se}}
<!-- fonte: modelo do FED-15, Cap. III, "Do objeto social (art. 997, II, do CC)", redação da IN DREI 55/2021; objeto copiado conforme o CNAE escolhido, nunca "não especificado anteriormente": POP SOC-12, pontos de atenção; subclasses: CNAE 2.3 (comum:RFB-17); o parágrafo único entra só quando a atividade é exercida no endereço da sede -->

## CLÁUSULA {{clausula}} · DO INÍCIO DAS ATIVIDADES E DO PRAZO
<!-- obrigatoria: V -->

{{texto_prazo}}
<!-- fonte: modelo do FED-15, Cap. III, "Do início das atividades e do prazo (art. 53, III, f, do Decreto 1.800/1996)", redação da IN DREI 01/2024; data de início facultativa e nunca anterior à assinatura: FED-15, Cap. II, item 5.1; com data indicada, o script troca "tendo iniciado" por "iniciará" (adaptação para empresa nova) -->

## CLÁUSULA {{clausula}} · DO CAPITAL SOCIAL
<!-- obrigatoria: II -->

O capital é de **R$ {{capital_valor}} ({{capital_extenso}})**, dividido em {{total_quotas}} quotas, no valor nominal de R$ {{valor_quota}} ({{valor_quota_extenso}}) cada uma, formado por R$ {{capital_valor}} ({{capital_extenso}}) em moeda corrente do País.

Parágrafo primeiro. {{texto_integralizacao}}
{{#se varios_socios}}

{{quadro_quotas}}
{{/se}}

Parágrafo segundo. A responsabilidade de cada sócio é restrita ao valor do capital social, mas todos respondem solidariamente pela integralização do capital, conforme preceitua o art. 1.052 do Código Civil.
<!-- fonte: modelo do FED-15, Cap. III, "Do capital social (art. 997, III e IV e arts. 1.052 e 1.055 do CC)", só moeda corrente (integralização com bens bloqueia no script e volta para a contadora); quadro de quotas e prazo de integralização: FED-15, Cap. II, item 4, II; parágrafo da responsabilidade: redação incluída pela IN DREI 01/2024 no mesmo modelo -->
{{#se varios_socios}}

## CLÁUSULA {{clausula}} · DA INDIVISIBILIDADE E DA CESSÃO DE QUOTAS

As quotas são indivisíveis e não poderão ser cedidas ou transferidas a terceiros sem o consentimento dos outros sócios, ficando assegurado, em igualdade de condições de preço, o direito de preferência para sua aquisição se postas à venda.
<!-- fonte: modelo do FED-15, Cap. III, cláusula opcional "Indivisibilidade de quotas", incluída pela IN DREI 01/2024; CC arts. 1.056 e 1.057 -->
{{/se}}

## CLÁUSULA {{clausula}} · DA ADMINISTRAÇÃO
<!-- obrigatoria: VII -->
<!-- obrigatoria: VIII -->

{{texto_administracao}}
<!-- fonte: modelo do FED-15, Cap. III, "Da administração (arts. 997, VI; 1.013; 1.015; 1.064 do CC)", segunda opção, redação da IN DREI 01/2024; "individualmente" do modelo vira "isoladamente" ou "em conjunto" conforme a ficha (pergunta das cláusulas no Empresa Fácil, POP SOC-12, passo 3.8); administrador não sócio qualificado na própria cláusula: FED-15, Cap. II, item 4, VIII, e item 4.5.2 -->

## CLÁUSULA {{clausula}} · DO BALANÇO PATRIMONIAL E DOS LUCROS
<!-- obrigatoria: VI -->
<!-- obrigatoria: IX -->

Ao término de cada exercício, em {{fim_exercicio}}, {{o_administrador_prestara}} contas justificadas de sua administração, procedendo à elaboração do inventário, do balanço patrimonial e do balanço de resultado econômico, cabendo {{destino_lucros}}.
<!-- fonte: modelo do FED-15, Cap. III, "Do balanço patrimonial (art. 1.065 do CC)", primeira opção; data de encerramento do exercício: FED-15, Cap. II, item 4, VI; participação nos lucros e perdas, sem excluir sócio: FED-15, Cap. II, item 4.6, e CC art. 1.008 -->

## CLÁUSULA {{clausula}} · DA DECLARAÇÃO DE DESIMPEDIMENTO DE ADMINISTRADOR

{{o_administrador}} da empresa {{declara}}, sob as penas da lei, que não {{esta_impedido}} de exercer a administração da empresa, por lei especial, ou em virtude de condenação criminal, ou por se encontrar sob os efeitos dela, a pena que vede, ainda que temporariamente, o acesso a cargos públicos; ou por crime falimentar, de prevaricação, peita ou suborno, concussão, peculato, ou contra a economia popular, contra o sistema financeiro nacional, contra normas de defesa da concorrência, contra as relações de consumo, fé pública, ou a propriedade.
<!-- fonte: modelo do FED-15, Cap. III, "Da declaração de desimpedimento de administrador (art. 1.011, § 1º, do CC e art. 37, II, da Lei 8.934/1994)"; sem a cláusula, a declaração vai em ato separado: FED-15, Cap. II, item 4.5 -->
{{#se pro_labore}}

## CLÁUSULA {{clausula}} · DO PRÓ-LABORE

Os sócios poderão, de comum acordo, fixar uma retirada mensal, a título de pro labore para {{o_socio_administrador}}, observadas as disposições regulamentares pertinentes.
<!-- fonte: modelo do FED-15, Cap. III, cláusula opcional "Do pro labore"; valor e encargos: handoff para o DP -->
{{/se}}
{{#se enquadramento}}

## CLÁUSULA {{clausula}} · DO ENQUADRAMENTO

Os sócios declaram que a sociedade se enquadra como {{porte_extenso}}, nos termos da Lei Complementar nº 123, de 14 de dezembro de 2006, e que não se enquadra em qualquer das hipóteses de exclusão relacionadas no § 4º do art. 3º da mencionada lei.
<!-- fonte: modelo do FED-15, Cap. III, cláusula opcional "Do enquadramento (ME ou EPP)"; cláusula assinada por todos os sócios: FED-15, Cap. II, item 5.2, I; LC 123/2006, art. 3º (comum:FED-13) -->
{{/se}}
{{#se exclusao_justa_causa}}

## CLÁUSULA {{clausula}} · DA EXCLUSÃO EXTRAJUDICIAL DE SÓCIO MINORITÁRIO POR JUSTA CAUSA

O sócio poderá ser excluído extrajudicialmente, quando a maioria dos sócios, representativa de mais da metade do capital social, entender que ele está pondo em risco a continuidade da empresa, em virtude de atos de inegável gravidade, mediante alteração do contrato social.

Parágrafo único. A exclusão somente poderá ser determinada em reunião ou assembleia especialmente convocada para esse fim, ciente o acusado em tempo hábil para permitir seu comparecimento e o exercício do direito de defesa.
<!-- fonte: modelo do FED-15, Cap. III, cláusula opcional "Da exclusão extrajudicial de sócio minoritário por justa causa (art. 1.085 do CC)"; com só dois sócios o mesmo modelo traz a opção sem reunião (art. 1.085, parágrafo único): escolha da contadora -->
{{/se}}

## CLÁUSULA {{clausula}} · DA REGÊNCIA SUPLETIVA

{{texto_regencia}}
<!-- fonte: modelo do FED-15, Cap. III, cláusula opcional "Da regência supletiva (art. 1.053, parágrafo único, CC)": primeira opção quando a contadora escolhe a S/A, segunda (redação da IN DREI 01/2024) quando não -->

## CLÁUSULA {{clausula}} · DO FALECIMENTO

{{texto_falecimento}}
<!-- fonte: modelo do FED-15, Cap. III, cláusula opcional "Do falecimento", incluída pela IN DREI 01/2024 (primeira opção com vários sócios; terceira com sócio único); CC art. 1.031 -->

## CLÁUSULA {{clausula}} · DO FORO
<!-- obrigatoria: X -->

Fica eleito o foro da Comarca de {{foro}}, para o exercício e o cumprimento dos direitos e obrigações resultantes deste instrumento de constituição.
<!-- fonte: modelo do FED-15, Cap. III, "Do foro/cláusula arbitral", redação da IN DREI 01/2024; foro ou cláusula arbitral obrigatório: FED-15, Cap. II, item 4, X, e item 4.7; foro da sede: pergunta das cláusulas no Empresa Fácil (POP SOC-12, passo 3.8) -->

## Fecho e assinaturas

E, assim, por {{estarem_justos}}, {{obrigam_se}} livremente a cumprir o presente instrumento de contrato social, assinado {{pelos_socios}}.

{{local_data}}

{{assinaturas}}
{{#se visto_advogado}}

Visto: [PREENCHER: nome do advogado e OAB/UF]
{{/se}}
<!-- fonte: fecho do modelo do FED-15, Cap. III, redação da IN DREI 01/2024; local, data, nome por extenso e assinatura, sem testemunhas: FED-15, Cap. II, item 6; assinatura eletrônica: item 6.1, e RP JUCEPAR 01/2023, arts. 2º e 3º (societario:PR-03); formas aceitas no Empresa Fácil: POP SOC-12, passo 4.6, e societario:PR-07; visto de advogado dispensado para ME e EPP: FED-15, Cap. II, item 7, nota -->
