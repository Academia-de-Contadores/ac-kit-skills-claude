# Modelo SOC-24 · Painel de entrada do cliente por transferência de contabilidade

> As seis áreas e as tarefas são as do fluxograma da Day. A IA preenche a
> situação, quem faz, do que depende e o prazo, resume o relatório de
> pendências que a contadora tirou e prepara as mensagens. **Cadastro em
> sistema ou portal, envio ao cliente e cobrança: só com o ok da contadora.**
> A IA não entra no e-CAC nem em outro serviço da Receita Federal (`comum:RFB-28`,
> art. 13) e não recebe senha por mensagem.

---

## Painel · {{razao_social}} · {{data}}

Regime: {{regime}} · Data em que o escritório assume: {{data_inicio}} (termo
SOC-32) · Contabilidade anterior: {{contabilidade_anterior}}

Situação: `feito`, `em andamento`, `depende de <quem>`, `não se aplica (motivo)`.

### 1. Societário

| Tarefa | Situação | Quem faz | Prazo |
|---|---|---|---|
| Grupo no WhatsApp e boas-vindas | {{s_grupo}} | escritório | {{p_grupo}} |
| Contrato de prestação de serviços contábeis | {{s_contrato}} | escritório | {{p_contrato}} |
| Pedido de documentos à contabilidade anterior (lista do SOC-30) | {{s_docs_anterior}} | IA prepara, contadora envia | {{p_docs_anterior}} |
| Autorização de acesso ao escritório (SOC-18) | {{s_autorizacao}} | cliente concede, contadora valida | {{p_autorizacao}} |
| Relatório de pendências do e-CAC passado ao cliente | {{s_pendencias}} | contadora tira; IA resume | {{p_pendencias}} |
| Bombeiros, licenças e alvará | {{s_licencas}} | contadora | {{p_licencas}} |
| Certificados digitais (e-CPF, e-CNPJ): validade e onde ficam | {{s_certificados}} | escritório, sem senha por mensagem | {{p_certificados}} |
| Notion, controle de certificados e controle de licenciamento | {{s_controles}} | escritório | {{p_controles}} |
| Parcelamentos | {{parcelamentos}} | contadora | {{p_parcelamentos}} |
| Opções de 2027 já feitas pelo cliente: Simples (prazo até 15/10/2026) e IBS e CBS no regime regular (prazo até 30/10/2026) | {{s_opcoes_2027}} | contadora confere no Portal do Simples (`comum:FED-57`) | {{p_opcoes_2027}} |
| Lucros até 2025: ata de aprovação, cronograma e saldo a pagar (Lei 15.270/2025) | {{s_lucros_2025}} | cliente e contabilidade anterior; contadora confere | {{p_lucros_2025}} |

### 2. Financeiro

| Tarefa | Situação | Quem faz | Prazo |
|---|---|---|---|
| Cadastro para cobrança no Asaas | {{s_asaas}} | financeiro | {{p_asaas}} |
| Previsão orçamentária | {{s_previsao}} | financeiro | {{p_previsao}} |
| Conferir o contrato de prestação de serviços | {{s_conf_contrato}} | financeiro | {{p_conf_contrato}} |
| Boletos, quando necessário | {{s_boletos}} | financeiro | {{p_boletos}} |

### 3. Fiscal

| Tarefa | Situação | Quem faz | Prazo |
|---|---|---|---|
| Cadastro da empresa no Domínio | {{s_dominio}} | fiscal | {{p_dominio}} |
| Portal do Cliente | {{s_portal_cliente}} | fiscal | {{p_portal_cliente}} |
| Certificado no SIEG HUB, SIEG IRIS e busca NF-e | {{s_sieg}} | fiscal | {{p_sieg}} |
| Acesso na prefeitura e emissor de notas | {{s_prefeitura}} | contadora | {{p_prefeitura}} |
| Planilha de acessos (sem senha) | {{s_planilha_acessos}} | fiscal | {{p_planilha_acessos}} |
| Parcelamentos e pendências | {{s_fiscal_pendencias}} | fiscal | {{p_fiscal_pendencias}} |
| Guia de MEI de terceiros? | {{guia_mei_terceiros}} | decisão da contadora | - |
| Notas emitidas pelo escritório? | {{notas_pelo_escritorio}} | decisão da contadora | - |

### 4. Departamento Pessoal

| Tarefa | Situação | Quem faz | Prazo |
|---|---|---|---|
| Parametrizar no Domínio | {{s_dp_dominio}} | DP | {{p_dp_dominio}} |
| Pró-labore e funcionários | {{pro_labore_funcionarios}} | contadora | - |
| Lista do Notion (zerados, pró-labore fixo, fator R ou folha) | {{lista_dp}} | DP | {{p_lista_dp}} |
| eSocial e DCTFWeb, se necessário | {{s_esocial}} | DP (a contadora transmite) | {{p_esocial}} |
| Particularidades dos funcionários | {{s_funcionarios}} | DP | {{p_funcionarios}} |
| Documentação física no arquivo e no servidor | {{s_arquivo}} | DP | {{p_arquivo}} |
| Contratos de serviços de terceiros pelo escritório? | {{contratos_terceiros}} | decisão da contadora | - |

### 5. Contábil

| Tarefa | Situação | Quem faz | Prazo |
|---|---|---|---|
| Saldos de abertura e capital social no Domínio | {{s_saldos}} | contábil, com o balanço da contabilidade anterior | {{p_saldos}} |
| Planilha de despesas explicada ao cliente | {{s_planilha}} | contábil | {{p_planilha}} |

### 6. Gestão

| Tarefa | Situação | Quem faz | Prazo |
|---|---|---|---|
| Análise da tributação e orientação da equipe | {{s_tributacao}} | contadora | {{p_tributacao}} |
| Parcelamentos e pendências passados ao cliente | {{s_orient_pendencias}} | gestão confere | - |
| Orientação de pró-labore | {{s_orient_pro_labore}} | gestão confere | - |
| Orientação de Simples Nacional e notas | {{s_orient_simples}} | gestão confere | - |
| Licenciamento no Portal do Cliente | {{s_licenciamento_portal}} | gestão confere | - |
| Documentação entregue à contadora responsável | {{s_entrega_doc}} | gestão | {{p_entrega_doc}} |

### Pendências e paradas

{{pendencias}}

---

## Quem responde pelo quê na virada

Pela Res. CFC 1.590/2020 (`contabil:ctb-024`):

- as obrigações acessórias das competências do contrato anterior ficam com a
  contabilidade anterior, mesmo que vençam depois, salvo o distrato dizer
  outra coisa (art. 10); por isso a data de início do termo SOC-32 decide o
  que é nosso;
- a contabilidade anterior comunica ao novo responsável os fatos que ele deve
  conhecer (art. 8º) e devolve livros, documentos e arquivos na forma e no
  prazo do distrato (art. 9º);
- o contrato com o escritório é escrito (arts. 1º e 2º).

## Resumo do relatório de pendências (para o cliente)

```
{{nome_contato}}, tiramos o relatório da situação da {{razao_social}} na
Receita Federal em {{data_relatorio}}. Encontramos: {{lista_pendencias}}.
{{proxima_acao}} Qualquer dúvida, estamos no grupo.
```

O resumo copia o que está no relatório (tipo de pendência, período, órgão).
Valor só se estiver no relatório; a IA não calcula multa nem juros em texto.

## Mensagem de boas-vindas

```
Olá, {{nome_contato}}! Seja bem-vindo(a) ao {{nome_escritorio}}! Criamos o
grupo {{nome_grupo}} para a transferência da contabilidade da {{razao_social}}.
A partir de {{data_inicio}} cuidamos das suas obrigações. Já pedimos à
contabilidade anterior os documentos da empresa. Por aqui, nunca mande senha:
o acesso à Receita Federal é pela autorização que você concede na sua conta gov.br.
```

## Conferências

- data de início do termo SOC-32 preenchida antes de dividir o que é nosso e o que é da contabilidade anterior;
- relatório de pendências tirado pela contadora e salvo na pasta;
- parcelamentos listados com órgão e situação;
- nenhuma senha em mensagem, ficha, planilha ou pacote.
