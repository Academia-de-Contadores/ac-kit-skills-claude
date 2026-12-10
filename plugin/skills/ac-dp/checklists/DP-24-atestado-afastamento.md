# Checklist DP-24: lançamento de atestado e afastamento

> Meio de execução do POP DP-24 (nível E1). A IA prepara e confere; quem clica, transmite, envia ou paga é a contadora. A IA nunca pede, lê, digita ou guarda senha, token ou certificado.

Dado de saúde: o atestado fica só na pasta do escritório do cliente, nunca no repositório.

## 1. O que pedir antes de começar

- [ ] atestado ou documento do afastamento legível (data, dias, CID só se o funcionário autorizar)
- [ ] afastamentos do mesmo funcionário nos últimos 60 dias (Domínio)

## 2. O que a IA confere

- [ ] motivo do afastamento existe na Tabela 18 do eSocial e combina com o documento
- [ ] data de início e quantidade de dias iguais ao atestado
- [ ] soma com afastamentos anteriores pelo mesmo motivo: se passar de 15 dias, marcar para a contadora (benefício do INSS)
- [ ] licença-maternidade ou paternidade: marcar o DP-25 (reembolso) e o DP-23 (férias) se houver efeito
- [ ] licença-paternidade a partir de 01/01/2027: dias, fim da licença e fim da estabilidade por `scripts/calculo_eventos.py licenca-paternidade --inicio AAAA-MM-DD` (10 dias em 2027, 15 em 2028, mais 15 na Empresa Cidadã); salário-paternidade pago pela empresa na folha e reembolsado (DP-25); anotar a estabilidade para o DP-37

## 3. Onde a contadora age (gate)

- [ ] grava o afastamento no Domínio (Processos → Afastamentos); o sistema envia o S-2230
- [ ] decide encaminhamento ao INSS quando passar de 15 dias

## 4. Evidência para o pacote

- [ ] atestado registrado como entrada (sha256)
- [ ] registro do afastamento com motivo, data e dias

## 5. Pare se

- atestado ilegível ou sem data
- motivo que não existe na Tabela 18
- afastamentos que somam mais de 15 dias no mesmo motivo
- dado de saúde (CID) sem autorização do funcionário
- licença-paternidade com nascimento em 2026 e licença em 2027, ou reembolso do salário-paternidade ainda sem regulamento

## 6. Fontes

- `dp:dp-021`: eSocial, Tabela 18: motivos de afastamento
- `dp:dp-024`: MOS do eSocial S-1.3: evento S-2230 (afastamento temporário) e prazos de envio
- `dp:dp-009`: Lei 8.213/1991: benefícios por incapacidade e salário-maternidade
- `dp:dp-015`: Lei 15.371/2026: licença-paternidade e salário-paternidade
- `dp:dp-241`: Lei 15.371/2026 (texto do Planalto): 10 dias em 2027, 15 em 2028, salário-paternidade pago pela empresa e reembolsado (art. 73-D da Lei 8.213) e estabilidade até 1 mês depois do fim da licença (art. 4º)
