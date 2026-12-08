---
pop: FIS-41
pop_conferido_por: pendente
skill: ac-dominio-operador
cliente: "Tech Fictícia Ltda"
competencia: "2026-11"
gerado_em: "2026-11-30T16:00:00-03:00"
estado: "COM RESSALVA"
entradas:
  - arquivo: "entradas/usuario-portal.csv"
    sha256: "18ace30fd9eadd72cfe84e0cbc49c0b95d9e907601842306ec2c5971690cec23"
    documento: "nome completo, CPF, telefone e e-mail que o responsável acessa com frequência e departamentos a liberar (conferir com a Day quais, o POP marca A VALIDAR)"
  - arquivo: "entradas/cliente.json"
    sha256: "573a60ac1f59da3647c125cd442a210021e9e959017ea2466fa5e633e0135cf6"
    documento: "CNPJ e razão social da empresa a liberar (cadastro do cliente)"
produzidos: [roteiro.md, roteiro.json, mensagem-cliente.md]
fontes:
  - id: "softwares:ONV-20"
    verificado_em: "2026-11-30"
  - id: "softwares:ONV-17"
    verificado_em: "2026-11-30"
  - id: "softwares:ONV-38"
    verificado_em: "2026-11-30"
  - id: "softwares:ONV-35"
    verificado_em: "2026-11-30"
reverificar_em: null
ressalvas:
  - "departamentos a liberar marcados A VALIDAR no POP; a contadora confirma antes do cadastro"
bloqueios: []
---
# FIS-41 Usuário do cliente no Portal do Cliente Onvio · Tech Fictícia Ltda · 11/2026
Estado: COM RESSALVA (POP ainda não conferido pela Day; departamentos A VALIDAR)

> Exemplo fictício. Nenhum dado real (CNPJ e CPF com dígito verificador inválido de
> propósito). Gerado com os scripts da skill.

## Entradas

| Documento da ficha | Arquivo | sha256 (início) |
|---|---|---|
| nome completo, CPF, telefone e e-mail que o responsável acessa com... | `entradas/usuario-portal.csv` | `18ace30fd9ea` |
| CNPJ e razão social da empresa a liberar (cadastro do cliente) | `entradas/cliente.json` | `573a60ac1f59` |

## O que foi produzido

- `roteiro.md` e `roteiro.json` (`roteiro_portal.py montar` com a receita `portais/fis-41-onvio-usuario-cliente.md`, modo guiado): estado `aguardando_ok`, 0 pendência(s).
- `mensagem-cliente.md`: aviso para a cliente criar a senha.

## Conferências

| Item | Documento | Conferência | Situação |
|---|---|---|---|
| Empresa | Tech Fictícia Ltda, 11.222.333/0001-00 | cadastro do cliente | OK |
| Responsável | Sócia Fictícia A, 111.222.333-00 | sócia administradora no cadastro | OK |
| E-mail | socia.a@exemplo.invalid | informado pela cliente | OK |
| Departamentos | Administrativo, Contábil, Pessoal, GERAL | pedido da contadora | A VALIDAR no POP |

## Fontes

- `softwares:ONV-20`: Central de Soluções 6602: como cadastrar usuário de cliente no Portal do Cliente (título visto no índice; página não aberta no levantamento: a tela da receita vem do POP da Day)
- `softwares:ONV-17`: Central de Soluções 6326: como habilitar a empresa no Portal do Cliente
- `softwares:ONV-38`: Central de Soluções 10961: usuário com e-mail já utilizado
- `softwares:ONV-35`: Central de Soluções 10376: autenticação de dois fatores no Onvio (o código é da contadora ou do cliente)

## Pendências e lacunas

- Departamentos a liberar: o POP marca A VALIDAR; a contadora confirma.
- Login e código de verificação do Onvio são da contadora; a IA só guia.

## Para a contadora decidir

1. Confirmar os departamentos.
2. Concluir o cadastro e o convite no Onvio.
3. Dar o ok para o aviso à cliente.

## Estado final

COM RESSALVA: POP ainda não conferido pela Day; departamentos A VALIDAR.
