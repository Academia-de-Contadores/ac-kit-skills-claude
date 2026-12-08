# Checklist DP-02: documentos admissionais

> Meio de execução do POP DP-02 (nível E1). A IA prepara e confere; quem clica, transmite, envia ou paga é a contadora. A IA nunca pede, lê, digita ou guarda senha, token ou certificado.

Documento pessoal fica só na pasta do cliente, nunca no repositório nem em chat aberto.

## 1. O que pedir antes de começar

- [ ] os 11 documentos da seção 1 do POP (cópias legíveis)
- [ ] dados da seção 2 no modelo `modelos/dados-admissao.exemplo.csv`

## 2. O que a IA confere

- [ ] cada documento: recebido, ilegível ou faltando
- [ ] nome e CPF iguais em todos os documentos; dígito do CPF e do PIS conferido
- [ ] certidão de nascimento só dos filhos menores de 14 anos e vacinação dos menores de 7 (como o POP pede)
- [ ] horário preenchido em todos os dias e com intervalo; escala 6x1 em admissão a partir de 16/12/2026: parar (dp:dp-014)
- [ ] salário: piso da categoria ou outro valor informado

## 3. Onde a contadora age (gate)

- [ ] manda ao cliente a mensagem pedindo só o que falta (depois do ok dela)

## 4. Evidência para o pacote

- [ ] checklist executado salvo na pasta do funcionário com a data em que chegou o último item

## 5. Pare se

- documento ilegível, vencido ou com nome ou CPF diferentes
- ASO apto ausente antes do primeiro dia
- salário abaixo do piso ou do mínimo
- escala 6x1 para admissão a partir de 16/12/2026
- candidato menor de 18 anos ou estrangeiro
- documentos com CPF chegando por canal sem proteção

## 6. Fontes

- `dp:dp-001`: CLT: registro do empregado (art. 41), contrato de experiência de até 90 dias com uma prorrogação (arts. 445 e 451) e exame médico admissional (art. 168)
- `dp:dp-088`: IN MTP 2/2021: procedimentos da fiscalização do registro de empregados
- `dp:dp-038`: CBO: código da ocupação do cargo
- `dp:dp-014`: EC 141/2026: fim da escala 6x1; 42 horas semanais com 2 repousos depois de 2 meses da promulgação (16/12/2026) e 40 horas depois de mais 1 ano (16/12/2027)
- `dp:dp-148`: brutils-python: conferência do dígito do CPF e do PIS (ferramenta, não regra)
