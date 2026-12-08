---
portal: "Empresa Fácil Paraná (JUCEPAR), assinaturas"
url: "https://www.empresafacil.pr.gov.br/"
modo: navegador
login: govbr
saidas: ["quadro de assinaturas com o status de cada assinante", "print ou PDF do processo assinado"]
---

# Receita: assinaturas de processo no Empresa Fácil Paraná (SOC-13)

> **Fontes (conferidas em 30/11/2026):** Manual de protocolo de processos no Empresa Fácil, sistema até fev/2026 (`societario:PR-07`): gov.br prata ou ouro com verificação em duas etapas, e-CPF A1 ou A3 e certificado em nuvem (e-CPF e nuvem pedem o go-signer instalado); documento natodigital com assinatura digital ou eletrônica desde 01/10/2023 (`societario:PR-03`, arts. 2º e 3º); portal Empresa Fácil (`societario:PR-16`). As telas abaixo vêm do POP SOC-13 da Day e do passo 4 do SOC-12. Tela não descrita aqui: **conferir na primeira execução** com a contadora e atualizar esta receita.

## Quem faz o quê

- **Quem assina é o sócio** (ou o contador, quando está no quadro de assinantes), com o gov.br dele ou com o certificado dele, no computador dele. A IA nunca assina por ninguém e nunca pede, lê, digita ou guarda senha, código, PIN de token ou certificado.
- **A IA, no navegador da contadora e com o login dela**, abre o processo no Empresa Fácil, confere o **Quadro de Assinantes** com a lista aprovada, copia o link de assinatura e prepara a mensagem de cada sócio. Depois confere o status de cada assinatura.
- **Enviar a mensagem ao sócio e protocolar** são atos que saem do escritório: só com o ok da contadora.

Endereço: https://www.empresafacil.pr.gov.br/

## Login (a contadora faz)

A contadora entra com o gov.br dela ou com o certificado digital. A IA só
começa com o processo aberto (número do protocolo ou do PRP em mãos).

## Conferir os assinantes, campo a campo

| Passo | Tela / campo | O que fazer | De onde vem |
|---|---|---|---|
| 1 | Processo no Empresa Fácil (pelo protocolo ou PRP) | abrir o processo | entrada.número do protocolo ou do PRP do processo no Empresa Fácil |
| 2 | **Documentos levados ao registro** | conferir que o documento a assinar é a versão aprovada pela contadora (nome do arquivo e data) | entrada.lista de assinantes aprovada pela contadora |
| 3 | **Quadro de Assinantes** | comparar nome e CPF de cada assinante com a lista aprovada; contador e advogado só se a lista pedir | entrada.lista de assinantes aprovada pela contadora |
| 4 | **Outros documentos** | conferir se o CRC do contador (e a OAB, quando houver advogado) está anexado | entrada.lista de assinantes aprovada pela contadora |
| 5 | Diferença em qualquer item | não seguir; registrar a parada e chamar a contadora (incluir ou editar assinante é decisão dela) | gate |
| 6 | Link de assinatura | copiar o link do processo para a mensagem de cada sócio | - |
| 7 | Mensagem ao sócio | montar com o modelo abaixo, conforme a forma de assinar da lista | entrada.forma de assinatura de cada sócio |
| 8 | Enviar | só com o ok da contadora; o envio é feito pelo canal do escritório | gate |
| 9 | Status das assinaturas | voltar ao processo e anotar, por assinante, assinado ou pendente | - |
| 10 | Todas assinadas | avisar a contadora; o protocolo segue no POP do processo (SOC-12, SOC-15 ou SOC-17), depois da taxa compensada | gate |

## Modelo da mensagem ao sócio

Preencher `{{campo}}` com a lista de assinantes aprovada.

```
Olá, {{nome_socio}}! O processo da {{razao_social}} na Junta Comercial está
pronto para a sua assinatura: {{link_processo}}

1. Abra o link e clique em "Assinar" na linha do {{documento}}.
2. Escolha "{{forma_assinatura}}".
3. {{instrucao_forma}}
4. Confirme. Pronto, documento assinado.

Se aparecer erro ou o link não abrir, me avise antes de tentar de novo.
```

| Forma de assinar (`forma_assinatura`) | `instrucao_forma` |
|---|---|
| Assinar com certificado A1 ou A3 | "Selecione o seu certificado na janela do Windows e clique em OK. O token ou cartão precisa estar conectado e o go-signer instalado." |
| Assinar no GOV.BR | "Entre com a sua conta gov.br (nível prata ou ouro, com verificação em duas etapas) e autorize a assinatura." |
| Assinar na Nuvem | "Escolha o seu certificado em nuvem e autorize no aplicativo dele. O go-signer precisa estar instalado." |

## Evidência

Na pasta do pacote (`Clientes/<cliente>/<AAAA-MM>/SOC-13/`): quadro de
assinaturas com o status de cada assinante e a data da conferência, mais o
print ou PDF do processo com todas as assinaturas.

## Quando parar e chamar a contadora

- captcha, login, dois fatores ou pedido de certificado da contadora;
- assinante na tela diferente da lista aprovada;
- documento a assinar diferente da versão aprovada;
- sócio sem nenhuma forma de assinar, certificado vencido ou gov.br bronze;
- link expirado ou processo em exigência;
- erro "já possui assinatura eletrônica" no PDF do contrato próprio (`societario:PR-07`: reabrir e salvar de novo em PDF; quem faz é a contadora);
- qualquer tela diferente desta receita.

## Critério de conclusão (do POP)

Documento assinado por todos os assinantes do quadro.
