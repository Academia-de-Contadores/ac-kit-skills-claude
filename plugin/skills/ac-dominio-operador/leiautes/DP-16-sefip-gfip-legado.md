---
arquivo: {formato: csv, separador: ";", extensao: csv, encoding: utf-8}
importacao: "não se importa no Domínio: o Domínio Folha gera o SEFIP.RE em Relatórios, Informativos, Mensais, GFIP, e a contadora importa no aplicativo SEFIP (Arquivo, Importar Folha)"
---

# Leiaute DP-16: SEFIP e GFIP (processo legado)

> **Situação em 30/11/2026:** a SEFIP/GFIP mensal vale só até a competência
> **02/2024**. De 03/2024 em diante, a guia mensal do FGTS sai pelo FGTS Digital
> (`dp:dp-063`, `softwares:DOM-90`). Este leiaute existe para competência
> antiga, retificação ou pedido de cliente sobre período anterior. Para
> competência atual, **pare** e use a guia do FGTS Digital.

**LACUNA DE FONTE:** o leiaute do arquivo SEFIP.RE (registros posicionais do
manual da GFIP/SEFIP) não está na base de conhecimento. O gerador não monta
este arquivo: quem gera o SEFIP.RE é o próprio Domínio. A tabela abaixo é a
ficha de digitação da tela do Domínio, para a IA conferir o que a contadora
informa.

Executora: `ac-dominio-operador`.

## Campos da tela do Domínio (Relatórios, Informativos, Mensais, GFIP)

| Ordem | Campo | Tipo | Tamanho | Obrigatório | Formato | De onde vem |
|---|---|---|---|---|---|---|
| 1 | Competência (só até 02/2024) | data |  | sim | mm/aaaa | entrada.competência pedida para a SEFIP/GFIP |
| 2 | Código de recolhimento | numero |  | sim | 115 no padrão do POP | contadora |
| 3 | Tipo de folha | texto |  | sim | Mensal | contadora |
| 4 | Modalidade | texto |  | sim | Recolhimento ao FGTS | contadora |
| 5 | Local do arquivo | texto |  | sim | pasta do cliente na competência | contadora |
| 6 | Motivo da geração | texto |  | sim | competência antiga, retificação ou pedido do cliente | entrada.motivo da geração |

## Exemplo fictício (preenchido)

```
competencia;codigo_recolhimento;tipo_folha;modalidade;motivo
02/2024;115;Mensal;Recolhimento ao FGTS;retificação pedida pelo cliente
```

## Como importar e transmitir (a contadora)

1. SEFIP: Arquivo, Importar Folha, `SEFIP.RE`; índices do FGTS e SELIC da competência.
2. Movimento, Simular; conferir o Analítico GRF com o relatório de encargos do Domínio.
3. Executar e enviar o `.SFP` pela Conectividade Social (login dela, certificado). Este é o ato externo (gate).

## Pare se

- competência 03/2024 ou posterior (redirecionar para o FGTS Digital, `softwares:DOM-90`);
- índices desatualizados no SEFIP;
- valor do Analítico GRF diferente do relatório de encargos.
