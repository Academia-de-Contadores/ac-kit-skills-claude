#!/usr/bin/env python3
"""Conferência anti-malha do IRPF (POP FIS-20): informes x declaração.

Compara, por fonte pagadora (CNPJ ou CPF), rendimentos, IR retido, 13º e
previdência oficial; despesas médicas por prestador (sem comprovante, valor
diferente, prestador sem CPF ou CNPJ); dependentes repetidos ou também
declarados por outra pessoa (quando o cliente informa); bens e saldos
bancários. Cada achado tem gravidade e o que fazer:
  bloqueia  não segue para o ok da contadora sem resolver
  pergunta  precisa de resposta do cliente ou da contadora
  aviso     confira e registre; não trava

Números só por aqui, com Decimal. A conferência lê arquivos JSON que a IA
montou a partir dos informes e da declaração no programa da Receita; ela não
calcula imposto e não transmite nada. Só biblioteca padrão.

Uso:
  python3 conferir_informes.py modelo --saida-informes informes.json --saida-declaracao declaracao.json
  python3 conferir_informes.py conferir --informes informes.json --declaracao declaracao.json
        --saida conferencia.json [--respostas respostas.json] [--tolerancia 0.00]

--respostas: {"<id do achado>": {"por": "nome", "decisao": "texto"}} resolve um achado
já tratado pela contadora. A conferência guarda o sha256 dos dois arquivos: se a
declaração mudar depois, é preciso conferir de novo (o pacote_irpf.py recusa).
Sai com 0 quando conferiu, 1 se há achado que bloqueia sem resposta, 2 em erro de entrada.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path

GRAVIDADES = ("bloqueia", "pergunta", "aviso")
ZERO = Decimal("0")


class ErroConferencia(Exception):
    pass


def so_digitos(t) -> str:
    return re.sub(r"\D", "", str(t or ""))


def doc_chave(t) -> str:
    return re.sub(r"[^0-9A-Za-z]", "", str(t or "")).upper()


def cpf_valido(cpf) -> bool:
    d = so_digitos(cpf)
    if len(d) != 11 or len(set(d)) == 1:
        return False
    for tam in (9, 10):
        soma = sum(int(d[i]) * (tam + 1 - i) for i in range(tam))
        if (soma * 10) % 11 % 10 != int(d[tam]):
            return False
    return True


def dec(v) -> Decimal:
    if v is None or isinstance(v, bool) or v == "":
        return ZERO
    if isinstance(v, (int, float)):
        return Decimal(str(v))
    t = str(v).strip().replace("R$", "").replace(" ", "")
    if "," in t:
        t = t.replace(".", "").replace(",", ".")
    try:
        return Decimal(t)
    except InvalidOperation:
        raise ErroConferencia(f"valor não é número: {v!r}")


def din(v: Decimal) -> str:
    return f"{v.quantize(Decimal('0.01')):.2f}"


def sha256_arquivo(c: Path) -> str:
    return hashlib.sha256(Path(c).read_bytes()).hexdigest()


def agora(em=None) -> str:
    return em or datetime.now().astimezone().isoformat(timespec="seconds")


def doc_ok(doc) -> tuple[bool, str]:
    """(ok, motivo). CPF: dígitos conferem. CNPJ: só o tamanho (14)."""
    chave = doc_chave(doc)
    if not chave:
        return False, "sem CPF ou CNPJ"
    d = so_digitos(doc)
    if len(chave) == 11 and d == chave:
        return (True, "") if cpf_valido(chave) else (False, "CPF com dígitos que não conferem")
    if len(chave) == 14:
        return True, ""
    return False, "documento com tamanho que não é de CPF nem de CNPJ"


# ---------------------------------------------------------------- modelos

def modelo_informes() -> dict:
    return {
        "aviso": "Exemplo fictício (Tech Fictícia Ltda). CPF e CNPJ inválidos de propósito. Preencha a partir dos informes recebidos.",
        "ano_calendario": 2025,
        "contribuinte": {"cpf": "000.000.000-00"},
        "fontes_pagadoras": [
            {"documento": "11.222.333/0001-00", "nome": "Tech Fictícia Ltda", "rendimento_tributavel": "60000.00",
             "irrf": "3000.00", "decimo_terceiro": "5000.00", "irrf_13": "250.00", "previdencia_oficial": "6000.00"}
        ],
        "comprovantes_medicos": [
            {"prestador_documento": "000.000.002-72", "prestador_nome": "Clínica Fictícia", "valor": "1800.00"}
        ],
        "saldos": [
            {"documento": "00.000.000/0001-91", "nome": "Banco Fictício S.A.", "saldo_31_12": "12000.00"}
        ],
        "dependentes_em_outras_declaracoes": []
    }


def modelo_declaracao() -> dict:
    return {
        "aviso": "Exemplo fictício. Dados lidos da declaração no programa da Receita ou no Meu Imposto de Renda.",
        "ano_calendario": 2025,
        "contribuinte": {"cpf": "000.000.000-00"},
        "fontes_pagadoras": [
            {"documento": "11.222.333/0001-00", "nome": "Tech Fictícia Ltda", "rendimento_tributavel": "60000.00",
             "irrf": "3000.00", "decimo_terceiro": "5000.00", "irrf_13": "250.00", "previdencia_oficial": "6000.00"}
        ],
        "despesas_medicas": [
            {"prestador_documento": "000.000.002-72", "prestador_nome": "Clínica Fictícia", "valor": "1800.00", "comprovante": True}
        ],
        "dependentes": [{"cpf": "000.000.001-91", "nome": "Filho Fictício"}],
        "bens": [
            {"id": "B1", "descricao": "Conta corrente Banco Fictício", "documento_instituicao": "00.000.000/0001-91",
             "valor_31_12": "12000.00", "valor_31_12_anterior": "9000.00", "baixa": False}
        ],
        "resumo": {"resultado": {"tipo": "restituir", "valor": "850.00"}}
    }


# ---------------------------------------------------------------- conferência

class Achados:
    def __init__(self):
        self.lista = []

    def add(self, tipo, gravidade, onde, o_que_fazer, informe=None, declarado=None, diferenca=None, detalhe=None):
        ident = f"A{len(self.lista) + 1:02d}"
        item = {"id": ident, "tipo": tipo, "gravidade": gravidade, "onde": onde, "o_que_fazer": o_que_fazer}
        if informe is not None:
            item["informe"] = informe
        if declarado is not None:
            item["declarado"] = declarado
        if diferenca is not None:
            item["diferenca"] = diferenca
        if detalhe:
            item["detalhe"] = detalhe
        self.lista.append(item)


def somar_por_documento(linhas, campos) -> dict:
    por = {}
    for l in linhas or []:
        chave = doc_chave(l.get("documento"))
        reg = por.setdefault(chave, {"nome": l.get("nome") or "", "doc": l.get("documento"), **{c: ZERO for c in campos}})
        for c in campos:
            reg[c] += dec(l.get(c))
    return por


ROTULOS = {"rendimento_tributavel": "rendimento tributável", "irrf": "IR retido", "decimo_terceiro": "13º salário",
           "irrf_13": "IR retido no 13º", "previdencia_oficial": "previdência oficial"}
CAMPOS_FONTE = tuple(ROTULOS)


def conferir_fontes(inf, decl, tol, ach: Achados):
    a = somar_por_documento(inf.get("fontes_pagadoras"), CAMPOS_FONTE)
    b = somar_por_documento(decl.get("fontes_pagadoras"), CAMPOS_FONTE)
    for chave, reg in a.items():
        nome = f"{reg['nome']} ({reg['doc']})"
        if chave not in b:
            ach.add("fonte_nao_declarada", "bloqueia", nome,
                    "Informe recebido e fonte pagadora ausente da declaração: inclua a fonte (omissão de rendimento cai na malha).",
                    informe=din(reg["rendimento_tributavel"]), declarado="0.00")
            continue
        for c in CAMPOS_FONTE:
            i, d = reg[c], b[chave][c]
            dif = d - i
            if abs(dif) <= tol:
                continue
            if c == "irrf" or c == "irrf_13" or c == "previdencia_oficial":
                grave = "bloqueia" if dif > 0 else "pergunta"
                acao = ("Declarado MAIOR que o informe: corrija para o valor do informe (imposto retido ou dedução a mais "
                        "gera restituição indevida)." if dif > 0 else
                        "Declarado MENOR que o informe: pergunte se há outro informe ou corrija; o cliente pode perder restituição.")
            else:
                grave = "bloqueia" if dif < 0 else "pergunta"
                acao = ("Declarado MENOR que o informe: corrija (omissão de rendimento cai na malha)." if dif < 0 else
                        "Declarado MAIOR que o informe: confirme se há outro documento que explique a diferença.")
            ach.add(f"{c}_diferente", grave, f"{nome}, {ROTULOS[c]}", acao,
                    informe=din(i), declarado=din(d), diferenca=din(dif))
    for chave, reg in b.items():
        if chave not in a:
            ach.add("fonte_sem_informe", "pergunta", f"{reg['nome']} ({reg['doc']})",
                    "Fonte declarada sem informe recebido: peça o informe ao cliente ou à fonte pagadora.",
                    informe="0.00", declarado=din(reg["rendimento_tributavel"]))


def conferir_despesas(inf, decl, tol, ach: Achados):
    cpf_titular = doc_chave(decl.get("contribuinte", {}).get("cpf"))
    comprov = somar_por_documento(
        [{"documento": c.get("prestador_documento"), "nome": c.get("prestador_nome"), "valor": c.get("valor")}
         for c in inf.get("comprovantes_medicos") or []], ("valor",))
    declarado = {}
    for i, d in enumerate(decl.get("despesas_medicas") or [], start=1):
        doc = d.get("prestador_documento")
        nome = d.get("prestador_nome") or f"despesa {i}"
        ok, motivo = doc_ok(doc)
        if not doc_chave(doc):
            ach.add("prestador_sem_documento", "bloqueia", f"despesa médica: {nome}",
                    "Prestador sem CPF ou CNPJ: peça o recibo completo ao cliente; despesa sem identificação não vale.",
                    declarado=din(dec(d.get("valor"))))
            continue
        if not ok:
            ach.add("prestador_documento_invalido", "pergunta", f"despesa médica: {nome} ({doc})",
                    f"{motivo}: confira o número no recibo.", declarado=din(dec(d.get("valor"))))
        if doc_chave(doc) == cpf_titular:
            ach.add("prestador_e_o_titular", "pergunta", f"despesa médica: {nome}",
                    "O prestador tem o mesmo CPF do contribuinte: confirme o recibo.", declarado=din(dec(d.get("valor"))))
        reg = declarado.setdefault(doc_chave(doc), {"nome": nome, "doc": doc, "valor": ZERO, "sem_comprovante": False})
        reg["valor"] += dec(d.get("valor"))
        if d.get("comprovante") is not True:
            reg["sem_comprovante"] = True
    for chave, reg in declarado.items():
        rotulo = f"despesa médica: {reg['nome']} ({reg['doc']})"
        if reg["sem_comprovante"] or chave not in comprov:
            ach.add("despesa_sem_comprovante", "bloqueia", rotulo,
                    "Sem comprovante em mãos: peça o recibo ao cliente ou retire a despesa (dedução sem comprovante cai na malha).",
                    informe="0.00" if chave not in comprov else din(comprov[chave]["valor"]), declarado=din(reg["valor"]))
            continue
        dif = reg["valor"] - comprov[chave]["valor"]
        if abs(dif) > tol:
            ach.add("despesa_valor_diferente", "bloqueia" if dif > 0 else "pergunta", rotulo,
                    "Declarado maior que os recibos: corrija para o valor comprovado." if dif > 0 else
                    "Declarado menor que os recibos: confirme se falta lançar parte da despesa.",
                    informe=din(comprov[chave]["valor"]), declarado=din(reg["valor"]), diferenca=din(dif))
    for chave, reg in comprov.items():
        if chave not in declarado:
            ach.add("comprovante_nao_declarado", "aviso", f"despesa médica: {reg['nome']} ({reg['doc']})",
                    "Há recibo recebido que não entrou na declaração: confirme se é para lançar.",
                    informe=din(reg["valor"]), declarado="0.00")


def conferir_dependentes(inf, decl, ach: Achados):
    vistos = {}
    titular = doc_chave(decl.get("contribuinte", {}).get("cpf"))
    outras = {doc_chave(c) for c in inf.get("dependentes_em_outras_declaracoes") or []}
    for i, d in enumerate(decl.get("dependentes") or [], start=1):
        nome = d.get("nome") or f"dependente {i}"
        chave = doc_chave(d.get("cpf"))
        if not chave:
            ach.add("dependente_sem_cpf", "bloqueia", nome, "Dependente sem CPF: peça o CPF ao cliente.")
            continue
        if not cpf_valido(chave):
            ach.add("dependente_cpf_invalido", "pergunta", f"{nome} ({d.get('cpf')})", "CPF com dígitos que não conferem: confira no documento.")
        if chave == titular:
            ach.add("dependente_e_o_titular", "bloqueia", nome, "O dependente tem o mesmo CPF do contribuinte: corrija.")
        if chave in vistos:
            ach.add("dependente_repetido", "bloqueia", f"{nome} ({d.get('cpf')})",
                    f"Dependente lançado duas vezes (com {vistos[chave]}): deixe um só lançamento.")
        vistos.setdefault(chave, nome)
        if chave in outras or d.get("em_outra_declaracao") is True:
            ach.add("dependente_em_duas_declaracoes", "bloqueia", f"{nome} ({d.get('cpf')})",
                    "Informado que outra pessoa também declara este dependente: combine com o cliente quem fica com ele "
                    "antes de transmitir (duas declarações com o mesmo dependente caem na malha).")


def conferir_bens(inf, decl, tol, ach: Achados):
    bens = decl.get("bens") or []
    por_inst = {}
    for b in bens:
        chave = doc_chave(b.get("documento_instituicao"))
        if chave:
            por_inst[chave] = por_inst.get(chave, ZERO) + dec(b.get("valor_31_12"))
    for s in inf.get("saldos") or []:
        chave = doc_chave(s.get("documento"))
        nome = f"{s.get('nome') or ''} ({s.get('documento')})"
        saldo = dec(s.get("saldo_31_12"))
        if chave not in por_inst:
            ach.add("saldo_sem_bem", "bloqueia", nome,
                    "Saldo informado pela instituição sem bem correspondente na declaração: lance o bem ou o direito.",
                    informe=din(saldo), declarado="0.00")
            continue
        dif = por_inst[chave] - saldo
        if abs(dif) > tol:
            ach.add("saldo_diferente", "bloqueia" if dif < 0 else "pergunta", nome,
                    "Declarado MENOR que o saldo do informe: corrija." if dif < 0 else
                    "Declarado MAIOR que o saldo do informe: confirme se há outro produto na mesma instituição.",
                    informe=din(saldo), declarado=din(por_inst[chave]), diferenca=din(dif))
    atual, anterior = ZERO, ZERO
    for b in bens:
        v, v0 = dec(b.get("valor_31_12")), dec(b.get("valor_31_12_anterior"))
        atual += v
        anterior += v0
        if b.get("valor_31_12_anterior") not in (None, "") and v < v0 and b.get("baixa") is not True:
            ach.add("bem_diminuiu_sem_baixa", "pergunta", f"{b.get('id') or ''} {b.get('descricao') or ''}".strip(),
                    "Valor do bem caiu em relação ao ano anterior sem baixa marcada: houve venda ou baixa? Se sim, ganho de capital e documentos.",
                    informe=din(v0), declarado=din(v), diferenca=din(v - v0))
    # coerência (não é regra da RFB): aumento de bens maior que os rendimentos líquidos do ano
    aumento = atual - anterior
    renda = sum((dec(f.get("rendimento_tributavel")) + dec(f.get("decimo_terceiro")) - dec(f.get("irrf")) - dec(f.get("irrf_13"))
                 for f in decl.get("fontes_pagadoras") or []), ZERO)
    if aumento > 0 and aumento > renda:
        ach.add("variacao_patrimonial", "aviso", "bens e direitos",
                "O aumento dos bens passa os rendimentos tributáveis líquidos declarados. Confira se há renda isenta, "
                "venda, dívida ou herança que explique; sem explicação a variação patrimonial pode cair na malha. "
                "É checagem de coerência da IA, não regra da Receita.",
                informe=din(renda), declarado=din(aumento), diferenca=din(aumento - renda))


def conferir(inf: dict, decl: dict, tol: Decimal = ZERO, respostas: dict | None = None,
             sha_informes: str | None = None, sha_declaracao: str | None = None, em: str | None = None) -> dict:
    ach = Achados()
    cpf_i, cpf_d = doc_chave((inf.get("contribuinte") or {}).get("cpf")), doc_chave((decl.get("contribuinte") or {}).get("cpf"))
    if not cpf_i or not cpf_d:
        raise ErroConferencia("informes e declaração precisam do CPF do contribuinte")
    if cpf_i != cpf_d:
        ach.add("cpf_diferente", "bloqueia", "contribuinte", "O CPF dos informes não é o da declaração: pare, são pessoas diferentes?")
    if inf.get("ano_calendario") != decl.get("ano_calendario"):
        ach.add("ano_diferente", "bloqueia", "ano-calendário",
                "Informes e declaração são de anos diferentes: use os documentos do mesmo ano-calendário.",
                informe=str(inf.get("ano_calendario")), declarado=str(decl.get("ano_calendario")))
    conferir_fontes(inf, decl, tol, ach)
    conferir_despesas(inf, decl, tol, ach)
    conferir_dependentes(inf, decl, ach)
    conferir_bens(inf, decl, tol, ach)
    respostas = respostas or {}
    for item in ach.lista:
        r = respostas.get(item["id"])
        if r and r.get("por") and r.get("decisao"):
            item["resolvido"] = {"por": r["por"], "decisao": r["decisao"]}
    abertos = [a for a in ach.lista if "resolvido" not in a]
    resumo = {g: sum(1 for a in abertos if a["gravidade"] == g) for g in GRAVIDADES}
    resumo["resolvidos"] = len(ach.lista) - len(abertos)
    situacao = "BLOQUEADA" if resumo["bloqueia"] else ("COM PERGUNTAS" if resumo["pergunta"] else "LIMPA")
    return {"versao": 1, "gerado_em": agora(em), "ano_calendario": decl.get("ano_calendario"),
            "cpf_chave": cpf_d, "informes_sha256": sha_informes, "declaracao_sha256": sha_declaracao,
            "tolerancia": din(tol), "situacao": situacao, "resumo": resumo, "achados": ach.lista}


def ler_json(c: Path, o_que: str) -> dict:
    try:
        d = json.loads(Path(c).read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ErroConferencia(f"{o_que} não encontrado: {c}")
    except json.JSONDecodeError as e:
        raise ErroConferencia(f"{o_que} não é JSON válido: {e}")
    if not isinstance(d, dict):
        raise ErroConferencia(f"{o_que} precisa ser um objeto JSON")
    return d


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Conferência anti-malha do IRPF")
    sub = ap.add_subparsers(dest="comando", required=True)
    m = sub.add_parser("modelo")
    m.add_argument("--saida-informes", required=True, type=Path)
    m.add_argument("--saida-declaracao", required=True, type=Path)
    c = sub.add_parser("conferir")
    c.add_argument("--informes", required=True, type=Path)
    c.add_argument("--declaracao", required=True, type=Path)
    c.add_argument("--saida", required=True, type=Path)
    c.add_argument("--respostas", type=Path)
    c.add_argument("--tolerancia", default="0.00")
    a = ap.parse_args(argv)
    try:
        if a.comando == "modelo":
            a.saida_informes.write_text(json.dumps(modelo_informes(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            a.saida_declaracao.write_text(json.dumps(modelo_declaracao(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print("modelos gravados")
            return 0
        res = conferir(ler_json(a.informes, "informes"), ler_json(a.declaracao, "declaração"), dec(a.tolerancia),
                       ler_json(a.respostas, "respostas") if a.respostas else None,
                       sha256_arquivo(a.informes), sha256_arquivo(a.declaracao))
    except ErroConferencia as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    a.saida.write_text(json.dumps(res, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    r = res["resumo"]
    print(f"{res['situacao']}: {r['bloqueia']} bloqueia, {r['pergunta']} pergunta, {r['aviso']} aviso, {r['resolvidos']} resolvidos")
    return 1 if r["bloqueia"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
