# Modelo SOC-11 · Termo de aprovação de abertura de empresa

> Modelo do POP SOC-11 da Day, com os campos marcados. Os valores vêm da ficha
> da abertura (`modelos/ficha-abertura.exemplo.json`, a mesma que o
> `scripts/montar_abertura.py` usa no SOC-12), para o termo e o dossiê nunca
> divergirem. Campo sem valor na ficha: o termo não vai; a linha volta como
> pergunta.

---

**TERMO DE APROVAÇÃO DE ABERTURA DE EMPRESA**

**Dados da empresa:**

| Campo | Preenchimento |
|---|---|
| Natureza jurídica | {{empresa.natureza_juridica}} |
| Porte | {{empresa.porte}} |
| Nomes para viabilidade | {{empresa.nomes_pretendidos}} |
| Nome fantasia | {{empresa.nome_fantasia}} |
| Telefone | {{empresa.contato.telefone}} |
| E-mail | {{empresa.contato.email}} |
| Endereço | {{endereco.logradouro}} |
| Nº | {{endereco.numero}} |
| Complemento | {{endereco.complemento}} |
| Bairro | {{endereco.bairro}} |
| Cidade | {{endereco.municipio}} |
| UF | {{endereco.uf}} |
| CEP | {{endereco.cep}} |
| Indicação fiscal ou inscrição imobiliária | {{endereco.indicacao_fiscal}} |
| Capital social (R$) | {{empresa.capital_social}} |
| Sócio administrador | {{socios[administrador=true].nome}} |
| Quantidade de sócios | {{quantidade_socios}} |
| Sócio majoritário | {{socio_majoritario}} |
| Área do estabelecimento | {{endereco.area_m2}} m² |
| Forma de atuação | {{empresa.forma_atuacao}} |
| Regime tributário | {{empresa.regime_tributario.regime}} |
| No Simples: IBS e CBS dentro do Simples ou no regime regular | {{empresa.regime_tributario.ibs_cbs}} |

| CNAE | Descrição | Principal |
|---|---|---|
| {{empresa.cnaes[].codigo}} | {{empresa.cnaes[].descricao}} | {{empresa.cnaes[].principal}} |

**Dados dos sócios** (um quadro por sócio):

| Campo | Preenchimento |
|---|---|
| Nome | {{socio.nome}} |
| Data de nascimento | {{socio.data_nascimento}} |
| RG ou CNH | {{socio.documento_identidade.tipo}} {{socio.documento_identidade.numero}} ({{socio.documento_identidade.orgao}}) |
| CPF | {{socio.cpf}} |
| Nacionalidade | {{socio.nacionalidade}} |
| Profissão | {{socio.profissao}} |
| Naturalidade | {{socio.naturalidade}} |
| Endereço completo | {{socio.residencia}} |
| Estado civil | {{socio.estado_civil}} |
| Regime de comunhão (se casado) | {{socio.regime_bens}} |
| CPF do cônjuge (se casado) | {{socio.conjuge_cpf}} |

Aceite do cliente: {{forma_aceite}} em {{data_aceite}} por {{nome_quem_aceitou}}.

---

## De onde vem cada campo

| Campo | De onde vem |
|---|---|
| `empresa.*`, `endereco.*`, `socios[]` | ficha da abertura (JSON), preenchida com o checklist do SOC-10 e a entrevista |
| natureza jurídica, porte, CNAEs e principal | **decisão da contadora** (`empresa.cnaes_definidos_pela_contadora: true`); sem isso, parar |
| regime e IBS e CBS | **decisão da contadora** (`empresa.regime_tributario`, com `ibs_cbs` "simples" ou "regular"; Res. CGSN 186/2026 alterada pela 194/2026, `comum:FED-57`); sem decisão, deixar `{{campo}}` e avisar |
| `quantidade_socios` | contagem de `socios[]` |
| `socio_majoritario` | sócio com mais quotas em `socios[].quotas`; empate: escrever "não há (quotas iguais)" |
| descrição do CNAE | tabela CNAE-Subclasses 2.3 (`comum:RFB-17`), igual à da ficha |
| aceite | resposta do cliente, registrada depois |

## Conferências antes de mandar para a contadora

- CNAEs, natureza jurídica e porte marcados como decisão da contadora;
- soma das quotas igual ao capital (`capital_social / valor_quota`);
- todo sócio com CPF, documento de identidade, endereço e estado civil; casado com regime de bens;
- endereço com indicação fiscal ou inscrição imobiliária;
- duas ou três opções de nome para a viabilidade.

## Mensagem para o aceite

```
Olá, {{nome_contato}}! Segue o termo com os dados da abertura da
{{nome_principal}}. Confira com atenção os nomes, o endereço, as atividades e
os dados de cada sócio. Se estiver tudo certo, responda "aprovado". Com o seu
aceite, seguimos com a consulta de viabilidade na Junta Comercial.
```
