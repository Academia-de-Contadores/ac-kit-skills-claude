# Checklist DP-27: inscrição de obra no CNO

> Meio de execução do POP DP-27 (nível E1). A IA prepara e confere; quem clica, transmite, envia ou paga é a contadora. A IA nunca pede, lê, digita ou guarda senha, token ou certificado.

CNO é sistema da RFB (e-CAC): nenhuma automação (IN RFB 2.320/2026, art. 13). A IA prepara a ficha e confere; a contadora digita e finaliza.

## 1. O que pedir antes de começar

- [ ] Dados da obra (modelo `DP-27-obra.exemplo.csv`): nome, início, CNAE, unidade e medida.
- [ ] Endereço completo com CEP e número (sem número: SN) e o plus code do local.
- [ ] Responsável, vínculo (empreitada total ou não) e, se houver, corresponsáveis e contratantes com data de início.
- [ ] Categoria, destinação, tipo (alvenaria, madeira ou mista) e metragem.

## 2. O que a IA confere

- [ ] Não existe matrícula CEI nem CNO para a obra (a contadora confere na lista do sistema).
- [ ] Início da obra não é futuro; inscrição em até 30 dias do início (dp:dp-150).
- [ ] Nome da obra = nome do responsável (mais 'e outros' se houver mais de um).
- [ ] Vínculo coerente: pessoa física não responde SIM para construtora; CNPJ da construtora = CNPJ do login no e-CAC.
- [ ] Construção em nome coletivo: corresponsáveis listados e pelo menos um com a mesma data de início da obra; a obra fica suspensa até todos confirmarem.
- [ ] Endereço completo: só pode ser alterado uma vez pelo e-CAC.
- [ ] Unidade de medida diferente de m² com construtora: número do contrato.

## 3. Onde a contadora age (gate)

- [ ] A contadora entra no e-CAC com o login dela, abre o CNO e escolhe Inscrever Nova Obra.
- [ ] Ela digita aba por aba (Alvará, Responsáveis, Informações da Obra, Contratantes, Categoria, Destinação, Tipo, Metragem) a partir da ficha.
- [ ] Resumo: confere com a ficha e clica em Finalizar só com o ok dela (gate). Sistema da RFB: nenhuma automação.
- [ ] Imprime o comprovante de inscrição e de situação cadastral.

## 4. Evidência para o pacote

- [ ] Ficha da inscrição na pasta do pacote.
- [ ] Número do CNO e comprovante de inscrição e de situação cadastral em PDF.
- [ ] Aviso ao cliente: o CNO vale para os outros sistemas da RFB no dia seguinte.

## 5. Pare se

- já existe matrícula CEI ou CNO da obra
- pessoa física respondendo SIM para construtora
- construção em nome coletivo sem os corresponsáveis
- endereço sem número ou sem CEP
- alerta de obra similar
- dado que só se corrige na Receita

## 6. Fontes

- `dp:dp-150`: CNO, página da Receita: inscrição da obra no Cadastro Nacional de Obras em até 30 dias do início; matrícula CEI migra para o CNO
- `comum:RFB-28`: IN RFB 2.320/2026, art. 13: nenhuma automação nos serviços digitais da RFB; a contadora faz o ato
