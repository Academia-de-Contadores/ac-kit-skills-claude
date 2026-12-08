# Modelo SOC-22 · Onboarding de cliente MEI (checklist executado e mensagens)

> As duas seções são as do POP da Day (societário e financeiro). A IA preenche
> a coluna "Situação" com o que conferiu e de onde veio, e prepara as
> mensagens. Contrato, cadastros (Notion, Asaas), cobrança e envios: com o ok
> da contadora. **A IA nunca pede, recebe ou guarda a senha gov.br do cliente**:
> o acesso para emitir notas é decidido pela contadora (autorização de acesso
> do SOC-18 ou o próprio cliente emite).

---

## Checklist · {{razao_social}} (MEI) · {{data}}

### 1. Demandas do societário

| Tarefa (POP) | Situação | De onde veio |
|---|---|---|
| Contrato de prestação de serviços | {{situacao_contrato}} | modelo de contrato do escritório |
| Criar grupo no WhatsApp | {{situacao_grupo}} | escritório |
| Analisar se as atividades estão de acordo e corretas | {{analise_atividades}} | CCMEI x ocupações permitidas ao MEI (Res. CGSN 140/2018, Anexo XI, `comum:RFB-21`) x o que o cliente faz |
| Acesso para emissão das notas | {{forma_acesso_notas}} | contadora (SOC-18); nunca a senha do cliente |
| Notas mensais ou pedidas pelo WhatsApp | {{rotina_notas}} | entrevista |
| Cliente do BPO financeiro (Estratégias Financeiras) | {{bpo}} | entrevista |
| Tem funcionário | {{funcionarios}} | entrevista |
| Enviar a planilha de lançamentos / DRE | {{situacao_planilha}} | escritório |
| Cadastrar no Notion | {{situacao_notion}} | escritório |

### 2. Demandas do financeiro

| Tarefa (POP) | Situação |
|---|---|
| Cadastrar no Asaas | {{situacao_asaas}} |
| Emitir cobrança quando necessário | {{situacao_cobranca}} |
| Conferir o contrato de prestação de serviços | {{situacao_conferencia_contrato}} |
| Montar a caixinha de boas-vindas | {{situacao_caixinha}} |

Responsável pelo preenchimento de cada seção: {{responsaveis}}.

### Alertas para a contadora

{{alertas}}

---

## De onde vem cada campo

| Campo | De onde vem |
|---|---|
| `razao_social` | `cliente.razao_social` (CCMEI e cartão CNPJ) |
| `analise_atividades` | CNAEs do CCMEI conferidos na tabela de ocupações do Anexo XI; atividade fora da tabela: alerta e parada |
| `forma_acesso_notas` | contadora; desde a Res. CGSN 190/2026 o MEI emite NFS-e pelo padrão nacional (`comum:RFB-23`) |
| `funcionarios` | entrevista; o número máximo de empregados do MEI mudou com a LC 238/2026 (`comum:RFB-24`): conferir a vigência antes de concluir |
| faturamento do ano | entrada "faturamento do ano até agora"; perto do limite: alerta e SOC-27 (a conta fica no SOC-27) |
| `alertas` | `pare_se` da ficha que apareceram |

## Mensagem de boas-vindas

```
Olá, {{nome_contato}}! Seja bem-vindo(a) ao {{nome_escritorio}}! Criamos o
grupo {{nome_grupo}} para as suas dúvidas. Em seguida mandamos a planilha de
lançamentos para você registrar entradas e saídas do mês. As notas fiscais
vão ser {{rotina_notas_frase}}. Qualquer dúvida, é só chamar no grupo.
```

## Conferências

- atividades do CCMEI dentro da lista permitida ao MEI;
- faturamento do ano: se perto do limite, alerta para o SOC-27 (a IA não conclui sobre desenquadramento aqui);
- DAS em atraso: alerta para a contadora;
- nenhuma senha em mensagem, ficha ou pacote.
