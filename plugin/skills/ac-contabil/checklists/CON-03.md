# Checklist CON-03 · SPED Contábil (ECD) pelo Domínio

> As etapas são as do POP da Day, e cada passo diz quem age: a IA prepara e
> confere; a contadora grava no Domínio. O validador da ECD (PGE), o
> Receitanet e a transmissão são **sistemas da Receita Federal: a contadora
> faz, sem robô** (IN RFB 2.320/2026, art. 13). A IA não abre o Domínio, não
> pede senha nem certificado e não clica em transmitir.
>
> Regras e fontes: quem entrega a ECD e quem é dispensado (Simples Nacional,
> inativa, presumido com livro caixa nas condições da lei; sócio de renda alta:
> escrituração completa e demonstrações sustentam o redutor do art. 16-B da Lei
> 9.250, `comum:dp-013`, regulamento pendente), prazo até o último
> dia útil de junho do ano seguinte e assinatura com certificado ICP-Brasil
> (IN RFB 2.003/2021, arts. 2º, 3º e 5º, `contabil:ctb-049`); prazo e
> recuperação da ECD anterior (Perguntas frequentes da ECD,
> `contabil:ctb-048`); leiaute 9, indicador de início de período e regras de
> validação (Manual da ECD, `contabil:ctb-012`); parâmetros e geração no
> Domínio (soluções 357 e 6973, `contabil:ctb-028` e `contabil:ctb-029`, só
> por link).

## 0. Antes de começar (a IA confere)

| Item | De onde vem | Situação |
|---|---|---|
| Cliente obrigado à ECD no ano (não é Simples nem inativa; presumido: a contadora decide pela regra do art. 3º) | cadastro do cliente e contadora | [ ] |
| Balancete do ano fechado e zeramento feito (CON-02) | balancete liberado | [ ] |
| Período da ECD e regime no ano (o ano todo ou parte) | `modelos/ecd-dados.exemplo.md` | [ ] |
| Recibo da última ECD com o número do livro | pasta do cliente | [ ] |
| Signatários completos: CPF ou CNPJ, nome e qualificação do contador e da empresa | `modelos/ecd-dados.exemplo.md` | [ ] |
| e-CNPJ disponível, caso precise recuperar a ECD anterior (quem usa é a contadora) | contadora | [ ] |
| Prazo do ano conferido no ato do ano (a regra geral é o último dia útil de junho) | `contabil:ctb-049`, art. 5º | [ ] |

Qualquer item vazio: parar e pedir. Signatário incompleto é a principal causa
de erro na transmissão (POP). Prazo do art. 5º já passou: a entrega em atraso
fica sujeita às multas do art. 11 da IN RFB 2.003/2021, e a contadora decide.

## 1. Parâmetros no Domínio

| Passo do POP | IA | Contadora | Feito |
|---|---|---|---|
| Contabilidade > Controle > Parâmetros > Geral > Informativos > Geral: SPED Contábil e SPED ECF | lembra o caminho | abre e marca | [ ] |
| Aba SPED Contábil: Livro Diário Completo | lembra | marca | [ ] |
| Dados SPED > Plano Referencial: sem alterar | lembra | confere | [ ] |
| Dados SPED > Signatários (abas SPED ECF e SPED Contábil): contador e empresa, todas as colunas | entrega o quadro dos signatários já preenchido | digita e confere | [ ] |
| Gravar | confere o quadro com a tela que a contadora mostrar | grava | [ ] |

## 2. Geração do arquivo no Domínio

| Campo | IA prepara | Contadora | Feito |
|---|---|---|---|
| Período inicial e final | do `ecd-dados` | preenche | [ ] |
| Indicador de início de período | 0 - Normal (ano todo no mesmo regime) ou o período do novo regime, como no POP | preenche; na dúvida, decide | [ ] |
| Gerar somente contas com movimento | marcado | marca | [ ] |
| Plano de contas referencial | o do regime (no exemplo do POP, 2 - PJ em Geral - Lucro Presumido) | escolhe | [ ] |
| Número do livro | o seguinte ao do último recibo | preenche | [ ] |
| Demonstrativos | Balanço Patrimonial e DRE | marca | [ ] |
| Caminho do arquivo | pasta do pacote do cliente | gera e salva | [ ] |

## 3. Validação no validador da ECD (sistema da Receita)

1. [ ] **Contadora:** importa o arquivo no validador e valida.
2. [ ] **Contadora:** salva o relatório de erros na pasta do pacote.
3. [ ] **IA:** lê o relatório salvo e aponta, para cada erro por falta de informação, o campo no Domínio que a contadora corrige.
4. [ ] **IA:** erro por falta da ECD anterior: avisa que o caminho é a seção 4.

## 4. Recuperação da ECD anterior (sistema da Receita)

1. [ ] **Contadora:** Escrituração > Recuperar ECD anterior, pelo Receitanet com o e-CNPJ (passos do POP).
2. [ ] **IA:** a outra forma de recuperar, citada no documento da Day, ainda está a validar. Sem e-CNPJ: parar e chamar a contadora.

## 5. Geração, assinatura e transmissão (sistema da Receita)

1. [ ] **Contadora:** gera a ECD e salva.
2. [ ] **Contadora:** assina pelo contador e pela empresa, como nos signatários.
3. [ ] **IA:** mostra o resumo (cliente, período, número do livro, signatários) para o ok.
4. [ ] **Contadora (ato externo, gate):** transmite só com o ok dela naquele momento.
5. [ ] **Contadora:** salva o recibo na pasta do exercício; a escrituração fica laranja no validador (critério de conclusão do POP).
6. [ ] **IA, depois do ato:** confere no recibo o período e o número do livro com o `ecd-dados`.

## Evidência no pacote

Quadro dos parâmetros e signatários, relatório de validação sem erro, recibo
de transmissão e print da escrituração laranja, em
`Clientes/<cliente>/<AAAA-MM>/CON-03/`.
