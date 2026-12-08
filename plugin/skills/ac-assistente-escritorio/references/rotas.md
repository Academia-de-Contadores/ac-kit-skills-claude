# Rotas por assunto

Use quando o pedido não casar com nenhum POP do mapa. Uma rota principal e, no
máximo, uma secundária. Pessoa nunca é rota: a revisão humana vai no fim.

Adaptado da matriz de rotas do Agente Guia da Operação (V2, 2026), trocando os
GPTs pelas skills do ac-skills.

| Sinais no pedido | Skill principal | Secundária, quando |
|---|---|---|
| nota, XML, CFOP, NCM, CST, apuração, guia, SEFAZ, prefeitura, Simples | `ac-fiscal` | `ac-reforma-tributaria` se aparecer CBS, IBS, split payment ou cClassTrib |
| emitir, cancelar ou baixar NFS-e | `ac-notas-fiscais` | `ac-fiscal` se faltar tributação na ficha do cliente |
| qual CFOP, CST ou CSOSN; rejeição da SEFAZ por CFOP | `ac-fiscal-cfop` | |
| folha, admissão, férias, rescisão, CCT, eSocial, FGTS, DCTFWeb, SST | `ac-dp` | |
| abertura, alteração, baixa, CNAE, contrato social, Junta, REDESIM | `ac-societario` | `ac-entrada-clientes` se for cliente novo |
| balancete, conciliação, fechamento, lançamentos, ECD, ECF | `ac-contabil` | `lancamentos-contabeis` para extrato bancário |
| cliente novo, troca de contador, boas-vindas, onboarding | `ac-entrada-clientes` | `ac-societario`, `ac-fiscal` ou `ac-dp` conforme o caso |
| lead, proposta, follow-up, contrato de prestação de serviço | `ac-comercial` | |
| honorário, cobrança, contas a pagar e receber do cliente BPO | `ac-financeiro-bpo` | |
| equipe, delegação, reunião, planejamento, indicadores do escritório | `ac-gestao-ceo` | `ac-processos-escritorio` para desenhar processo novo |
| post, Instagram, stories, anúncio, Google Meu Negócio | `ac-conteudo-dai` | `ac-reforma-tributaria` se o tema for Reforma |
| CBS, IBS, split payment, créditos, cronograma 2026–2033 | `ac-reforma-tributaria` | `ac-fiscal` |
| rotina sem POP que precisa virar processo | `ac-processos-escritorio` | |
| "como faço X no sistema Y": Domínio, Onvio, Alterdata, Questor, Emissor Nacional, e-CAC, Portal do Simples, Integra Contador, Gclick, Omie, Bling, Conta Azul e outros | `ac-softwares-escritorio` | a skill do departamento se o pedido for executar a rotina do POP |

Pedido para sonegar, omitir, burlar, apagar evidência ou usar senha de alguém:
não vai para rota nenhuma. Recuse e ofereça regularização.
