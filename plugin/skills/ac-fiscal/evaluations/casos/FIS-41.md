# Casos de teste do FIS-41 · usuário no Portal do Cliente Onvio

Receita: `portais/fis-41-onvio-usuario-cliente.md` da ac-dominio-operador (modo
guiado). Modelo: `modelos/FIS-41-usuario-portal.exemplo.csv` da ac-fiscal.

## Caso 1: responsável da Tech (pacote de exemplo)

- **Cliente:** Tech Fictícia Ltda (já no Domínio, Portal do Cliente marcado).
- **Entradas:** Sócia Fictícia A, CPF, telefone e e-mail fictícios; departamentos
  definidos pela contadora.
- **O que a IA faz:** prepara a ficha do usuário pelas 5 abas, lê a receita
  para a contadora e redige o aviso ao cliente.
- **Resultado esperado:** ficha e mensagem prontas; ressalva dos departamentos (A VALIDAR no POP).

## Caso 2: e-mail já usado por outro usuário (parada)

- **Resultado esperado:** a IA para; a contadora decide (`softwares:ONV-38`).

## Caso 3: empresa sem Portal do Cliente no Domínio (parada)

- **Resultado esperado:** a IA aponta o FIS-39.
