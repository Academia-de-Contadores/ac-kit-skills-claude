# Checklist DP-01: admissão de funcionário

> Meio de execução do POP DP-01 (nível E1). A IA prepara e confere; quem clica, transmite, envia ou paga é a contadora. A IA nunca pede, lê, digita ou guarda senha, token ou certificado.

## 1. O que pedir antes de começar

- [ ] dados do contrato no modelo `modelos/dados-admissao.exemplo.csv` (função, salário, horário, experiência, vale-transporte, sindicato)
- [ ] documentos do funcionário conferidos pelo DP-02 e ficha DP-03 preenchida
- [ ] ASO admissional apto (PDF da clínica)
- [ ] CCT vigente do sindicato do cliente

## 2. O que a IA confere

- [ ] salário igual ou acima do piso da CCT e do salário mínimo do ano (dp:dp-035)
- [ ] data de admissão no máximo 2 dias depois do ASO (regra do POP DP-09) e ASO com resultado apto
- [ ] experiência de 45+45 ou 30+60 dias, sem passar de 90 dias no total (CLT, art. 445)
- [ ] jornada compatível com a CCT; admissão a partir de 16/12/2026 em escala 6x1: parar (EC 141/2026, dp:dp-014)
- [ ] CBO do cargo existe na tabela da CBO (dp:dp-038)
- [ ] vale-transporte: linhas, vales por dia e tarifa informados (segue para o DP-18)
- [ ] o que falta pedir ao cliente, numa lista só

## 3. Onde a contadora age (gate)

- [ ] agenda o exame e manda o comprovante à clínica (ou orienta o cliente)
- [ ] lança a admissão no Domínio pelo DP-09 e libera o S-2200
- [ ] imprime ficha de registro, contrato de experiência, termo de banco de horas e etiqueta da CTPS e envia ao cliente pelo Portal do Cliente

## 4. Evidência para o pacote

- [ ] checklist executado no pacote, com cada item feito ou faltando
- [ ] documentos enviados ao cliente e anexados no Portal do Cliente (critério de conclusão do POP)

## 5. Pare se

- falta ASO apto antes do primeiro dia
- salário abaixo do piso da CCT ou do mínimo
- jornada acima do limite legal ou da CCT, ou escala 6x1 em admissão a partir de 16/12/2026
- falta CPF
- data de admissão no passado (prazo do S-2200)

## 6. Fontes

- `dp:dp-001`: CLT: registro do empregado (art. 41), contrato de experiência de até 90 dias com uma prorrogação (arts. 445 e 451) e exame médico admissional (art. 168)
- `dp:dp-016`: leiautes do eSocial S-1.3: evento S-2200 (admissão)
- `dp:dp-018`: eSocial, Tabela 01: categoria do trabalhador (101 empregado geral)
- `dp:dp-038`: CBO: código da ocupação do cargo
- `dp:dp-036`: Mediador do MTE: CCT ou ACT do cliente (piso, benefícios, jornada e experiência)
- `dp:dp-035`: Decreto 12.797/2025: salário mínimo de R$ 1.621,00 em 2026
- `dp:dp-089`: Normas Regulamentadoras vigentes: NR-7 (exame médico admissional e ASO)
- `dp:dp-014`: EC 141/2026: fim da escala 6x1; 42 horas semanais com 2 repousos depois de 2 meses da promulgação (16/12/2026) e 40 horas depois de mais 1 ano (16/12/2027)
- `dp:dp-088`: IN MTP 2/2021: procedimentos da fiscalização do registro de empregados
