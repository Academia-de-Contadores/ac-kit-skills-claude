# Modelo SOC-23 · Painel de entrada do cliente por abertura

> As seis áreas e as tarefas são as do fluxograma da Day. A IA preenche a
> situação de cada tarefa, quem faz, do que depende e o prazo, e prepara as
> mensagens e as fichas de cadastro. **Cadastro em sistema ou portal, envio ao
> cliente e cobrança: só com o ok da contadora.** A IA não entra em portal da
> Receita Federal (MAT, e-CAC, Portal de Serviços) nem usa senha de ninguém.

---

## Painel · {{razao_social}} · {{data}}

Regime definido pela contadora: {{regime}} · CNPJ: {{cnpj}} · Início das
atividades: {{inicio_atividades}}

Situação: `feito`, `em andamento`, `depende de <quem>`, `não se aplica (motivo)`.

### 1. Societário

| Tarefa | Situação | Quem faz | Prazo |
|---|---|---|---|
| Grupo no WhatsApp e boas-vindas | {{s_grupo}} | escritório | {{p_grupo}} |
| Termo de aprovação (SOC-11) | {{s_termo}} | IA prepara, contadora envia | {{p_termo}} |
| Viabilidade, FCN, contrato, taxas e protocolo (SOC-12) | {{s_junta}} | IA pelo navegador da contadora, com o ok dela | {{p_junta}} |
| Certificado e-CPF dos sócios | {{s_ecpf}} | cliente | {{p_ecpf}} |
| Regime e CNPJ no MAT depois do deferimento | {{s_mat}} | contadora (sem robô) | {{p_mat}} |
| No Simples: IBS e CBS dentro do DAS ou no regime regular ({{ibs_cbs}}) | {{s_ibs_cbs}} | contadora decide, no Portal do Simples | {{p_ibs_cbs}} |
| Autorização de acesso ao escritório (SOC-18) | {{s_autorizacao}} | cliente concede, contadora valida | {{p_autorizacao}} |
| Bombeiros, licenças e alvará | {{s_licencas}} | contadora | {{p_licencas}} |
| Contrato de prestação de serviços contábeis | {{s_contrato}} | escritório | {{p_contrato}} |
| Planilha de acessos e Notion | {{s_acessos}} | escritório | {{p_acessos}} |
| Documentos no servidor do escritório | {{s_servidor}} | escritório | {{p_servidor}} |
| Certificado e-CNPJ | {{s_ecnpj}} | cliente | {{p_ecnpj}} |
| Cadastro na prefeitura para emitir NFS-e | {{s_nfse}} | contadora | {{p_nfse}} |

### 2. Financeiro

| Tarefa | Situação | Quem faz | Prazo |
|---|---|---|---|
| Cadastro para cobrança no Asaas | {{s_asaas}} | financeiro, com a ficha abaixo | {{p_asaas}} |
| Previsão orçamentária do escritório | {{s_previsao}} | financeiro | {{p_previsao}} |
| Conferir o contrato de prestação de serviços | {{s_conf_contrato}} | financeiro | {{p_conf_contrato}} |
| Boletos, quando necessário | {{s_boletos}} | financeiro | {{p_boletos}} |

### 3. Fiscal

| Tarefa | Situação | Quem faz | Prazo |
|---|---|---|---|
| Cadastro da empresa no Domínio | {{s_dominio}} | fiscal, com a ficha abaixo | {{p_dominio}} |
| Portal do Cliente | {{s_portal_cliente}} | fiscal | {{p_portal_cliente}} |
| Certificado no SIEG HUB, SIEG IRIS e Busca NF-e | {{s_sieg}} | fiscal | {{p_sieg}} |
| Cadastro na Receita Estadual para NF (quando a atividade pede) | {{s_estadual}} | contadora | {{p_estadual}} |
| Notas emitidas pelo escritório? | {{notas_pelo_escritorio}} | decisão da contadora | - |
| Guia de MEI de terceiros? | {{guia_mei_terceiros}} | decisão da contadora | - |

### 4. Contábil

| Tarefa | Situação | Quem faz | Prazo |
|---|---|---|---|
| Certificado e-CNPJ no SIEG e na Busca NF-e | {{s_cert_contabil}} | contábil | {{p_cert_contabil}} |
| Lançamento do capital social no Domínio | {{s_capital}} | contábil, com o comprovante de integralização | {{p_capital}} |
| Planilha de despesas explicada ao cliente | {{s_planilha}} | contábil | {{p_planilha}} |

### 5. Departamento Pessoal

| Tarefa | Situação | Quem faz | Prazo |
|---|---|---|---|
| Parametrizar no Domínio | {{s_dp_dominio}} | DP | {{p_dp_dominio}} |
| Dados iniciais ao eSocial e DCTFWeb da competência de abertura | {{s_esocial}} | DP (a contadora transmite) | {{p_esocial}} |
| Pró-labore | {{pro_labore}} | decisão da contadora | - |
| Lista do Notion (zerados, pró-labore fixo, fator R ou folha) | {{lista_dp}} | DP | {{p_lista_dp}} |
| Particularidades dos funcionários | {{s_funcionarios}} | DP | {{p_funcionarios}} |
| Contratos de serviços de terceiros pelo escritório? | {{contratos_terceiros}} | decisão da contadora | - |

### 6. Gestão

| Tarefa | Situação | Quem faz | Prazo |
|---|---|---|---|
| Análise da tributação e orientação da equipe | {{s_tributacao}} | contadora | {{p_tributacao}} |
| Planilha de clientes | {{s_planilha_clientes}} | gestão | {{p_planilha_clientes}} |
| Orientação de pró-labore passada | {{s_orient_pro_labore}} | gestão confere | - |
| Orientação de Simples Nacional e notas passada | {{s_orient_simples}} | gestão confere | - |
| Licenciamento no Portal do Cliente | {{s_licenciamento_portal}} | gestão confere | - |

### Pendências e paradas

{{pendencias}}

---

## Ficha de cadastro (Domínio e Asaas), para digitar

| Campo | Valor | De onde vem |
|---|---|---|
| Razão social | {{razao_social}} | contrato social registrado |
| CNPJ | {{cnpj}} | cartão CNPJ |
| Regime | {{regime}} | contadora (escolhido no MAT antes do CNPJ, `societario:RFB-11`) |
| IBS e CBS (optante do Simples) | {{ibs_cbs}} | contadora: dentro do Simples ou regime regular (`comum:FED-57`) |
| Início das atividades | {{inicio_atividades}} | cartão CNPJ |
| Endereço | {{endereco}} | contrato social registrado |
| Sócios e quotas | {{socios}} | contrato social registrado |
| Honorário e vencimento | {{honorario}} | contrato de prestação de serviços |

## Linha da planilha de acessos

| Sistema | Quem acessa | Onde fica o certificado |
|---|---|---|
| {{sistema}} | {{quem_acessa}} | {{onde_certificado}} |

Nunca escrever senha, código, PIN ou o arquivo do certificado na planilha nem
no pacote.

## Mensagem de boas-vindas

```
Olá, {{nome_contato}}! Seja bem-vindo(a) ao {{nome_escritorio}}! Criamos o
grupo {{nome_grupo}} para acompanhar a abertura da {{razao_social}}. Vamos
avisar aqui cada etapa: viabilidade, registro na Junta e CNPJ. Qualquer
dúvida, é só chamar.
```

## Mensagem de orientação (pró-labore, Simples e notas)

```
{{nome_contato}}, sua empresa ficou no {{regime}}. {{frase_pro_labore}}
As notas fiscais vão ser {{frase_notas}}. Mande para nós, todo mês, o extrato
da conta PJ e as notas e recibos das despesas.
```

`frase_pro_labore` e o regime vêm da contadora; a IA não escreve valor de
imposto nem de encargo sem a conta de um script.

## Conferências

- regime definido pela contadora antes da emissão do CNPJ (`societario:RFB-11`;
  opção pelo Simples junto à inscrição, `comum:RFB-22`);
- no Simples, decisão da contadora sobre o IBS e a CBS dentro do DAS ou no
  regime regular (Res. CGSN 186/2026, alterada pela 194/2026, `comum:FED-57`):
  CNPJ de 31/10 a 31/12/2026 decide na abertura; a partir de 2027, conferir o
  prazo do semestre no ato do CGSN;
- CNPJ emitido e contrato registrado antes dos cadastros do fiscal e do DP;
- cada tarefa com quem faz e prazo; o que não se aplica, com o motivo;
- nenhuma senha em mensagem, ficha, planilha ou pacote.
