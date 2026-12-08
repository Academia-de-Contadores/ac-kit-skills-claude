---
arquivo:
  formato: csv
  separador: ";"
  extensao: csv
  encoding: utf-8
  cabecalho: sim
importacao:
  menu: "sem importação documentada: cadastro pela tela Controle > Empresas > Novo"
---

# Leiaute: cadastro de nova empresa no Domínio (POP FIS-39)

LACUNA DE FONTE OFICIAL: a base não tem leiaute de importação de cadastro de
empresa do Domínio (as soluções `softwares:DOM-67` e `softwares:DOM-71`, de
cadastro de empresa e parametrização, não foram abertas). Por isso o gerador
recusa este arquivo e o cadastro é feito na tela, pela contadora ou pela
equipe, com a ficha que `scripts/ficha_cadastro_dominio.py` da ac-fiscal monta
aba por aba.

A tabela abaixo é a ordem da ficha (abas da tela **Controle > Empresas >
Novo**, do POP), para a contadora digitar.

| Ordem | Campo | Tipo | Tamanho | Obrigatório | Formato | De onde vem |
|---|---|---|---|---|---|---|
| 1 | Empresa: CNPJ (importar dados da Receita: Sim) | numero | 14 | sim | | cliente.cnpj |
| 2 | Empresa: Apelido | texto | 30 | sim | | entrada.pedido |
| 3 | Empresa: Razão social | texto | 150 | sim | | entrada.cartao_cnpj |
| 4 | Empresa: Inscrição estadual | texto | 20 | não | | cliente.inscricao_estadual |
| 5 | Empresa: Inscrição municipal | texto | 20 | não | | cliente.inscricao_municipal |
| 6 | Empresa: Início atividades | data | 10 | sim | dd/mm/aaaa | entrada.cartao_cnpj |
| 7 | Empresa: Cliente desde | data | 10 | sim | dd/mm/aaaa | entrada.pedido |
| 8 | Empresa: Situação | texto | 10 | sim | | script |
| 9 | Atividades: CNAE principal | texto | 9 | sim | | entrada.cartao_cnpj |
| 10 | Atividades: CNAEs secundários | texto | 200 | não | | entrada.cartao_cnpj |
| 11 | Atividades: Objeto social | texto | 500 | sim | | entrada.contrato |
| 12 | Responsável Legal: nome e CPF do sócio administrador | texto | 100 | sim | | entrada.contrato |
| 13 | Quadro Societário: sócio, CPF, quotas, valor | texto | 200 | sim | | entrada.contrato |
| 14 | Certificado Digital | texto | 30 | não | | contadora |
| 15 | Empresa Transmissora | texto | 100 | não | | entrada.pedido |
| 16 | Módulos | texto | 100 | sim | | entrada.pedido |
| 17 | Onvio: Portal do Cliente | texto | 20 | sim | | script |

Certificado: a contadora carrega o arquivo e digita a senha na tela; a IA não
toca no certificado nem na senha.
