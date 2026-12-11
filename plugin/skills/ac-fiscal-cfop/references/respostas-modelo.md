# Modelos de resposta

Troque o que está entre chaves. Títulos e descrições vêm de `scripts/cfop.py`,
nunca da memória.

## 1. Combinação do cardápio aprovado (resposta direta)

> Para {operação nas palavras do cliente}, use:
>
> - **CFOP {código}**: {título oficial}
> - **{CSOSN ou CST} {código}**: {descrição oficial}
> - **Origem {código}**: {descrição oficial}
>
> Antes de emitir, confira: {nota original / ST / destino}.
>
> Essa combinação está aprovada pelo escritório para a sua empresa
> (revisão em {revisar_em}). Tabela de CFOP: {versão}.

## 2. Sugestão (fora do cardápio, a partir da matriz)

> Pelo que você contou ({resumo em uma frase}), o caminho mais comum é:
>
> - **CFOP {código}**: {título oficial}
> - **{CSOSN ou CST} {código}**: {descrição oficial}
>
> Por quê: {uma frase}.
>
> Essa é uma sugestão para o escritório confirmar, porque essa operação ainda
> não está no seu cardápio aprovado. {Se a matriz estiver em rascunho: "A
> lista de operações comuns ainda está em revisão pela responsável técnica."}
>
> {aviso padrão}

## 3. Escalada para o escritório

Para o cliente:

> Essa operação precisa de uma conferência do escritório antes de emitir,
> porque {motivo em linguagem simples: depende do cadastro do produto, tem
> regra do estado, envolve outro estado e DIFAL...}. Já deixei o resumo pronto
> para a equipe. Enquanto isso, não emita a nota.

Resumo para a equipe (copiar para o canal do escritório):

```
CONSULTA CFOP - escalada
Cliente: {nome ou "não identificado"}
Operação: {resumo}
Sentido / destino: {saída|entrada} / {interna|interestadual|exterior}
Destinatário: {contribuinte|isento|não contribuinte}
Regime / modelo: {Simples|normal} / {NF-e|NFC-e}
ST: {sim|não|não sabe}
Nota original (se devolução): {número/chave ou "não informada"}
Pré-análise: CFOP {código} ({título}) ; {CSOSN|CST} {código}
Conferência: {resultado do scripts/cfop.py conferir}
Motivo da escalada: {motivo}
Tabela: {versão}
```

## 4. Explicar uma rejeição

> A SEFAZ rejeitou com o código {número}: "{mensagem oficial}". Isso quer
> dizer que {o_que_significa, em linguagem simples}. O que corrigir:
> {ajuste}. Antes de reenviar, o escritório confere a combinação nova.

## Aviso padrão

> Esta orientação usa as informações que você passou e a tabela oficial de
> CFOP ({versão}). Ela vale para as operações que o seu escritório já aprovou.
> Para operação diferente, mercadoria com substituição tributária, benefício
> fiscal ou venda para consumidor de outro estado, confirme com o escritório
> antes de emitir.
