#!/usr/bin/env python3
"""Cliente da API Integra Contador (Serpro). DESLIGADO por padrão.

Só chama a rede se o arquivo de configuração da contadora (guardado FORA do
repositório) tiver "habilitado": true E o comando levar --confirmo-t02 (a AC
já decidiu a tarefa T02). Declarar e Emitir exigem também o preparo.json com a
aprovação em hash (preparar_checklist.py aprovar). Nunca grava token nem chave
em disco e nunca imprime segredo. Só biblioteca padrão (urllib, ssl).

Fontes: softwares:IC-03 (autenticação), softwares:IC-04 (base URL, caminhos e
corpo do pedido), softwares:IC-01 (serviços), softwares:IC-02 (procurações).
O que a base não traz está marcado LACUNA e fica configurável, nunca inventado.

O e-CNPJ vem em .pfx; a contadora converte por fora para dois arquivos PEM
(certificado e chave) e põe os caminhos no arquivo de configuração.

Uso:
  servicos  [--pop FIS-36]
  simular   (--preparo preparo.json | --cnpj 14dígitos --id-sistema X --id-servico Y)
            [--tipo Consultar|Declarar|Emitir|Apoiar|Monitorar] [--versao V]
            [--dados-servico dados.json] (--config config.json | --contratante 14dígitos)
  autenticar --config config.json --confirmo-t02
  chamar    --config config.json --confirmo-t02 (--preparo preparo.json | --cnpj ... --id-sistema ... --id-servico ...)
            [--tipo ...] [--versao V] [--dados-servico dados.json] [--saida resposta.json]

Exemplo de config.json (fora do repositório; modelo em references/integra-contador.md):
  {"habilitado": false, "consumer_key": "...", "consumer_secret": "...",
   "certificado": {"cert_pem": "caminho", "chave_pem": "caminho", "senha_env": "NOME_DA_VARIAVEL"},
   "contratante": {"numero": "14 dígitos"}, "versao_sistema": "...",
   "autenticacao": {"modo_credenciais": "basic", "corpo": "...", "content_type": "..."},
   "chamada": {"cabecalho_jwt": "..."}}
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import re
import ssl
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import preparar_checklist as prep  # noqa: E402

URL_AUTENTICACAO = "https://autenticacao.sapi.serpro.gov.br/authenticate"  # softwares:IC-03
URL_BASE = "https://gateway.apiserpro.serpro.gov.br/integra-contador/v1/"  # softwares:IC-04
ROLE_TYPE = "TERCEIROS"  # softwares:IC-03
TIPO_CNPJ = 2  # softwares:IC-04: contratante.tipo aceita apenas 2 (CNPJ)
CAMINHOS = {"apoiar": "Apoiar", "consultar": "Consultar", "declarar": "Declarar",
            "emitir": "Emitir", "monitorar": "Monitorar"}  # softwares:IC-04
EXIGEM_APROVACAO = {"Declarar", "Emitir"}
ARQ_SERVICOS = Path(__file__).resolve().parent.parent / "dados" / "servicos-integra.json"

LACUNAS = [
    "LACUNA: como a Consumer Key e o Secret vão na autenticação (autenticacao.modo_credenciais) e o corpo e o content-type do POST (softwares:IC-03 aberto pela contadora)",
    "LACUNA: nome do cabeçalho que leva o jwt_token nas chamadas (chamada.cabecalho_jwt)",
    "LACUNA: valor de versaoSistema por serviço (versao_sistema)",
    "LACUNA: uso do certificado na conexão com o gateway (chamada.certificado_no_gateway, padrão false)",
    "LACUNA: código de tipo para CPF em contribuinte e autorPedidoDados (so CNPJ, tipo 2, está comprovado)",
    "LACUNA: formato do campo dados de cada serviço (exemplos por solução não foram abertos)",
]


class ErroApi(Exception):
    pass


# ---------------------------------------------------------------- rede (trocável nos testes)

def abrir_url(req, contexto=None, timeout=30):
    return urllib.request.urlopen(req, context=contexto, timeout=timeout)


def criar_contexto(config: dict, com_certificado: bool) -> ssl.SSLContext:
    ctx = ssl.create_default_context()
    if com_certificado:
        cert = config.get("certificado") or {}
        if not cert.get("cert_pem") or not cert.get("chave_pem"):
            raise ErroApi("configure certificado.cert_pem e certificado.chave_pem (PEM convertido do e-CNPJ pela contadora)")
        senha = os.environ.get(cert["senha_env"]) if cert.get("senha_env") else None
        ctx.load_cert_chain(cert["cert_pem"], cert["chave_pem"], password=senha)
    return ctx


# ---------------------------------------------------------------- segredos

def segredos_da_config(config: dict, extras=()) -> list[str]:
    lista = [config.get("consumer_key"), config.get("consumer_secret"), *extras]
    cert = config.get("certificado") or {}
    if cert.get("senha_env") and os.environ.get(cert["senha_env"]):
        lista.append(os.environ[cert["senha_env"]])
    if config.get("consumer_key") and config.get("consumer_secret"):
        lista.append(base64.b64encode(f"{config['consumer_key']}:{config['consumer_secret']}".encode()).decode())
    return [s for s in lista if s and len(str(s)) >= 4]


def ocultar(texto, segredos) -> str:
    texto = str(texto)
    for s in sorted(set(map(str, segredos)), key=len, reverse=True):
        texto = texto.replace(s, "***")
    return texto


# ---------------------------------------------------------------- configuração e portões

def dentro_de_repositorio(caminho: Path) -> bool:
    for pai in [caminho.resolve().parent, *caminho.resolve().parent.parents]:
        if (pai / ".git").exists():
            return True
    return False


def carregar_config(caminho) -> dict:
    arq = Path(caminho)
    if not arq.exists():
        raise ErroApi(f"arquivo de configuração não encontrado: {caminho}")
    if dentro_de_repositorio(arq):
        raise ErroApi("o arquivo de configuração está dentro de um repositório git. Guarde-o fora (pasta do escritório) "
                      "porque tem a chave e o secret.")
    try:
        cfg = json.loads(arq.read_text(encoding="utf-8"))
    except json.JSONDecodeError as erro:
        raise ErroApi(f"configuração com JSON inválido: {erro}")
    if not isinstance(cfg, dict):
        raise ErroApi("a configuração precisa ser um objeto JSON")
    if arq.stat().st_mode & 0o077:
        print("AVISO: a configuração tem a chave e o secret e está legível por outros usuários (chmod 600).", file=sys.stderr)
    return cfg


def exigir_habilitacao(config: dict, confirmo_t02: bool) -> None:
    if config.get("habilitado") is not True:
        raise ErroApi("modo api desligado: 'habilitado' não é true na configuração. Até a AC decidir a T02, "
                      "use o modo preparar (preparar_checklist.py).")
    if not confirmo_t02:
        raise ErroApi("falta --confirmo-t02. Só passe a flag depois que a AC decidir a T02 (contrato Serpro e uso da API).")


def so_cnpj(valor, rotulo: str) -> str:
    d = prep.so_digitos(valor)
    if len(d) == 14:
        return d
    if len(d) == 11:
        raise ErroApi(f"{rotulo} é CPF: LACUNA, o código de tipo para CPF não está comprovado na base (IC-04)")
    raise ErroApi(f"{rotulo} sem 14 dígitos de CNPJ")


# ---------------------------------------------------------------- pedido

def montar_pedido(config: dict, cnpj_contribuinte, id_sistema, id_servico, versao, dados_servico) -> dict:
    contratante = so_cnpj((config.get("contratante") or {}).get("numero"), "contratante (CNPJ do escritório)")
    autor_cfg = config.get("autor_pedido_dados") or {}
    autor = so_cnpj(autor_cfg.get("numero") or contratante, "autorPedidoDados")
    contribuinte = so_cnpj(cnpj_contribuinte, "contribuinte")
    if not id_sistema or not id_servico:
        raise ErroApi("falta idSistema ou idServico (veja o subcomando 'servicos'; sem fonte é LACUNA)")
    dados = "" if dados_servico in (None, {}) else json.dumps(dados_servico, ensure_ascii=False, separators=(",", ":"))
    return {
        "contratante": {"numero": contratante, "tipo": TIPO_CNPJ},
        "autorPedidoDados": {"numero": autor, "tipo": TIPO_CNPJ},
        "contribuinte": {"numero": contribuinte, "tipo": TIPO_CNPJ},
        "pedidoDados": {"idSistema": id_sistema, "idServico": id_servico,
                        "versaoSistema": versao or "<LACUNA: versao_sistema>", "dados": dados},
    }


def caminho_do_tipo(tipo) -> str:
    chave = str(tipo or "").strip().lower()
    if chave not in CAMINHOS:
        raise ErroApi("tipo do serviço desconhecido ou LACUNA: informe --tipo "
                      "(Apoiar, Consultar, Declarar, Emitir ou Monitorar) conforme o catálogo IC-01")
    return CAMINHOS[chave]


def resolver_pedido(args, config: dict) -> dict:
    """Devolve {tipo, pedido, preparo, aprovacao} a partir do preparo ou das flags."""
    preparo = None
    dados_servico = None
    versao = args.versao or config.get("versao_sistema")
    if args.preparo:
        preparo = prep.carregar_preparo(args.preparo)
        cnpj = preparo["cliente"]["cnpj"]
        integra = preparo.get("integra") or {}
        id_sistema = args.id_sistema or integra.get("id_sistema")
        id_servico = args.id_servico or integra.get("id_servico")
        tipo = args.tipo or integra.get("tipo")
        versao = args.versao or integra.get("versao") or config.get("versao_sistema")
        dados_servico = integra.get("dados")
    else:
        cnpj, id_sistema, id_servico, tipo = args.cnpj, args.id_sistema, args.id_servico, args.tipo
    if args.dados_servico:
        if (tipo and str(tipo).lower() in {t.lower() for t in EXIGEM_APROVACAO}) and preparo is not None:
            raise ErroApi("Declarar e Emitir usam só os dados do preparo aprovado; remova --dados-servico")
        dados_servico = prep.ler_json(args.dados_servico)
    caminho = caminho_do_tipo(tipo)
    pedido = montar_pedido(config, cnpj, id_sistema, id_servico, versao, dados_servico)
    return {"tipo": caminho, "pedido": pedido, "preparo": preparo}


def exigir_aprovacao(tipo: str, preparo) -> None:
    if tipo not in EXIGEM_APROVACAO:
        return
    if preparo is None:
        raise ErroApi(f"{tipo} exige --preparo com a aprovação da contadora (preparar_checklist.py aprovar)")
    ok, motivo = prep.verificar_aprovacao(preparo)
    if not ok:
        raise ErroApi(f"{tipo} recusado: {motivo}")


# ---------------------------------------------------------------- autenticação e chamada

def _json_resposta(resp) -> dict:
    corpo = resp.read().decode("utf-8", "replace")
    try:
        return json.loads(corpo)
    except json.JSONDecodeError:
        raise ErroApi("resposta que não é JSON")


def autenticar(config: dict) -> dict:
    """POST no endpoint de autenticação. Devolve {access_token, jwt_token} só em memória."""
    au = config.get("autenticacao") or {}
    if au.get("modo_credenciais") != "basic" or not au.get("corpo") or not au.get("content_type"):
        raise ErroApi("LACUNA: configure autenticacao.modo_credenciais ('basic'), autenticacao.corpo e "
                      "autenticacao.content_type conforme softwares:IC-03 (página aberta pela contadora)")
    if not config.get("consumer_key") or not config.get("consumer_secret"):
        raise ErroApi("configure consumer_key e consumer_secret (Área do Cliente Serpro)")
    basico = base64.b64encode(f"{config['consumer_key']}:{config['consumer_secret']}".encode()).decode()
    req = urllib.request.Request(
        au.get("url") or URL_AUTENTICACAO, data=au["corpo"].encode("utf-8"), method="POST",
        headers={"Authorization": f"Basic {basico}", "role-type": ROLE_TYPE, "Content-Type": au["content_type"]})
    ctx = criar_contexto(config, com_certificado=True)
    try:
        with abrir_url(req, contexto=ctx, timeout=config.get("timeout_segundos", 30)) as resp:
            dados = _json_resposta(resp)
    except urllib.error.HTTPError as erro:
        raise ErroApi(f"autenticação recusada: HTTP {erro.code}")
    except urllib.error.URLError as erro:
        raise ErroApi(f"autenticação sem resposta: {erro.reason}")
    if not dados.get("access_token") or not dados.get("jwt_token"):
        raise ErroApi("a autenticação não devolveu access_token e jwt_token")
    return {"access_token": dados["access_token"], "jwt_token": dados["jwt_token"]}


def cabecalhos_chamada(config: dict, tokens: dict) -> dict:
    ch = config.get("chamada") or {}
    if not ch.get("cabecalho_jwt"):
        raise ErroApi("LACUNA: configure chamada.cabecalho_jwt (nome do cabeçalho do jwt_token, softwares:IC-03)")
    return {"Authorization": f"Bearer {tokens['access_token']}", ch["cabecalho_jwt"]: tokens["jwt_token"],
            "Content-Type": "application/json", "Accept": "application/json"}


def enviar(config: dict, tipo: str, pedido: dict, tokens: dict):
    ch = config.get("chamada") or {}
    url = (ch.get("url_base") or URL_BASE).rstrip("/") + "/" + tipo
    req = urllib.request.Request(url, data=json.dumps(pedido, ensure_ascii=False).encode("utf-8"), method="POST",
                                 headers=cabecalhos_chamada(config, tokens))
    ctx = criar_contexto(config, com_certificado=bool(ch.get("certificado_no_gateway")))
    return abrir_url(req, contexto=ctx, timeout=config.get("timeout_segundos", 30))


def chamar(config: dict, tipo: str, pedido: dict) -> dict:
    tokens = autenticar(config)
    for tentativa in (1, 2):
        try:
            with enviar(config, tipo, pedido, tokens) as resp:
                return {"http": getattr(resp, "status", 200), "corpo": _json_resposta(resp)}
        except urllib.error.HTTPError as erro:
            if erro.code == 401 and tentativa == 1:  # softwares:IC-03: ao expirar, pede-se novo
                tokens = autenticar(config)
                continue
            try:
                corpo = erro.read().decode("utf-8", "replace")[:2000]
            except Exception:
                corpo = ""
            raise ErroApi(f"HTTP {erro.code} do gateway: {ocultar(corpo, segredos_da_config(config, tokens.values()))}")
        except urllib.error.URLError as erro:
            raise ErroApi(f"gateway sem resposta: {erro.reason}")
    raise ErroApi("a chamada falhou")


# ---------------------------------------------------------------- comandos

def cmd_servicos(args) -> int:
    dados = json.loads(ARQ_SERVICOS.read_text(encoding="utf-8"))
    pops = dados["pops"]
    if args.pop:
        if args.pop not in pops:
            raise ErroApi(f"POP {args.pop} não está na tabela")
        pops = {args.pop: pops[args.pop]}
    for cod, pop in pops.items():
        print(f"{cod} {pop['titulo']}")
        for s in pop["servicos"]:
            print(f"  {s['id_sistema']} / {s['id_servico'] or 'LACUNA'} / tipo {s['tipo'] or 'LACUNA'} / "
                  f"procuração {s['procuracao'] or 'LACUNA ou n/a'}")
    return 0


def config_leve(args) -> dict:
    if args.config:
        return carregar_config(args.config)
    if args.contratante:
        return {"contratante": {"numero": args.contratante}}
    raise ErroApi("informe --config ou --contratante (CNPJ do escritório)")


def cmd_simular(args) -> int:
    config = config_leve(args)
    r = resolver_pedido(args, config)
    ap = "não se aplica"
    if r["tipo"] in EXIGEM_APROVACAO:
        if r["preparo"] is None:
            ap = "AUSENTE: sem preparo"
        else:
            ok, motivo = prep.verificar_aprovacao(r["preparo"])
            ap = "OK" if ok else f"RECUSADA: {motivo}"
    ch = config.get("chamada") or {}
    saida = {
        "rede": "nenhuma chamada feita (simulação)",
        "autenticacao": {"metodo": "POST", "url": (config.get("autenticacao") or {}).get("url") or URL_AUTENTICACAO,
                         "cabecalhos": {"role-type": ROLE_TYPE, "Authorization": "Basic <consumer_key:consumer_secret>"}},
        "chamada": {"metodo": "POST", "url": (ch.get("url_base") or URL_BASE).rstrip("/") + "/" + r["tipo"],
                    "cabecalhos": {"Authorization": "Bearer <access_token>",
                                   ch.get("cabecalho_jwt") or "<LACUNA: chamada.cabecalho_jwt>": "<jwt_token>"},
                    "corpo": r["pedido"]},
        "exige_aprovacao": r["tipo"] in EXIGEM_APROVACAO,
        "aprovacao": ap,
        "lacunas": LACUNAS,
    }
    print(json.dumps(saida, ensure_ascii=False, indent=2))
    return 0


def cmd_autenticar(args) -> int:
    config = carregar_config(args.config)
    exigir_habilitacao(config, args.confirmo_t02)
    tokens = autenticar(config)
    print("autenticação ok (tokens mantidos só em memória e descartados)")
    del tokens
    return 0


def cmd_chamar(args) -> int:
    config = carregar_config(args.config)
    exigir_habilitacao(config, args.confirmo_t02)
    r = resolver_pedido(args, config)
    exigir_aprovacao(r["tipo"], r["preparo"])
    resp = chamar(config, r["tipo"], r["pedido"])
    segredos = segredos_da_config(config)
    texto = ocultar(json.dumps(resp, ensure_ascii=False, indent=2), segredos)
    if args.saida:
        Path(args.saida).write_text(texto + "\n", encoding="utf-8")
        print(f"HTTP {resp['http']}; resposta gravada em {args.saida}")
    else:
        print(texto)
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Cliente do Integra Contador (desligado por padrão)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("servicos")
    s.add_argument("--pop")

    def comum(p):
        p.add_argument("--preparo")
        p.add_argument("--cnpj")
        p.add_argument("--id-sistema")
        p.add_argument("--id-servico")
        p.add_argument("--tipo")
        p.add_argument("--versao")
        p.add_argument("--dados-servico")

    si = sub.add_parser("simular")
    comum(si)
    si.add_argument("--config")
    si.add_argument("--contratante")

    au = sub.add_parser("autenticar")
    au.add_argument("--config", required=True)
    au.add_argument("--confirmo-t02", action="store_true")

    ch = sub.add_parser("chamar")
    comum(ch)
    ch.add_argument("--config", required=True)
    ch.add_argument("--confirmo-t02", action="store_true")
    ch.add_argument("--saida")

    args = ap.parse_args(argv)
    try:
        return {"servicos": cmd_servicos, "simular": cmd_simular,
                "autenticar": cmd_autenticar, "chamar": cmd_chamar}[args.cmd](args)
    except (ErroApi, prep.ErroPreparo) as erro:
        print(f"ERRO: {erro}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
