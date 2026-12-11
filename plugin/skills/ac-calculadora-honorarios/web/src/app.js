(function(){
'use strict';
/* ===== Dados embutidos (copiados dos JSON da skill ac-calculadora-honorarios) ===== */
var PLAN = /*PLAN_JSON*/{}/*END*/;
var TAB = /*TAB_JSON*/{}/*END*/;
var MANUAL = /*MANUAL_JSON*/{}/*END*/;

/* ===== Motor de cálculo: espelha scripts/precificar.py ===== */
function ErroEntrada(msg){ this.message = msg; this.name = 'ErroEntrada'; }
ErroEntrada.prototype = Object.create(Error.prototype);

function dec(v, campo){
  if (v === null || v === undefined || v === '') throw new ErroEntrada('falta o campo ' + campo);
  var n = (typeof v === 'number') ? v : Number(String(v).replace(',', '.'));
  if (typeof v === 'boolean') n = v ? 1 : 0;
  if (!isFinite(n) || (typeof v === 'string' && v.trim() === '')) throw new ErroEntrada(campo + ': valor inválido (' + JSON.stringify(v) + ')');
  if (n < 0) throw new ErroEntrada(campo + ': não pode ser negativo');
  return n;
}
function taxa(v, campo){ var d = dec(v, campo); return d > 1 ? d / 100 : d; }
function paraCima(v, passo){ return Math.ceil(v / passo - 1e-9) * passo; }
function reais(v){
  var s = v < 0 ? -1 : 1, x = Math.floor(Math.abs(v) * 100 + 0.5 + 1e-6), r = s * x / 100;
  if (r === 0) r = 0;
  return r.toFixed(2);
}
function frac4(v){ return (Math.round(v * 10000 + 1e-6) / 10000).toFixed(4); }
function getDef(o, k, d){ return (o && o[k] !== undefined) ? o[k] : d; }

function carregarParametros(entrada){
  var p = JSON.parse(JSON.stringify(PLAN));
  var troca = entrada.parametros || {};
  ['piso','fator_atividade','fator_complexidade','adicionais_horas'].forEach(function(ch){
    var t = troca[ch] || {};
    Object.keys(t).forEach(function(k){ p[ch][k] = String(t[k]); });
  });
  var mins = troca.minutos || {};
  Object.keys(mins).forEach(function(tarefa){
    if (!(tarefa in p.minutos)) throw new ErroEntrada('parametros.minutos: tarefa desconhecida ' + JSON.stringify(tarefa));
    Object.keys(mins[tarefa]).forEach(function(r){ p.minutos[tarefa][r] = mins[tarefa][r]; });
  });
  p._trocados = Object.keys(troca).sort();
  return p;
}

function custoEscritorio(entrada, p){
  var premissas = [];
  if ('custo_hora' in entrada){
    var ch = dec(entrada.custo_hora, 'custo_hora');
    if (!('deducoes' in entrada)) throw new ErroEntrada('com custo_hora pronto, informe também deducoes (imposto + comissões + inadimplência + reserva)');
    var dd = taxa(entrada.deducoes, 'deducoes');
    var hp = ('horas_produtivas' in entrada) ? dec(entrada.horas_produtivas, 'horas_produtivas') : null;
    return {custo_hora: ch, deducoes: dd, horas_produtivas: hp, custo_total_mensal: null, ponto_equilibrio: null, premissas: premissas};
  }
  var c = entrada.custos;
  if (!c) throw new ErroEntrada('informe custos (equipe, despesas_fixas, percentuais) ou custo_hora e deducoes');
  var equipe = c.equipe || [];
  if (!equipe.length) throw new ErroEntrada('custos.equipe vazia: inclua uma linha por pessoa, inclusive a sócia');
  var custoEquipe = 0, horas = 0;
  equipe.forEach(function(pessoa, i){
    var nome = 'custos.equipe[' + i + ']';
    var salario = dec(getDef(pessoa, 'salario', 0), nome + '.salario');
    var encargos = taxa(getDef(pessoa, 'encargos', 0), nome + '.encargos');
    var beneficios = dec(getDef(pessoa, 'beneficios', 0), nome + '.beneficios');
    custoEquipe += salario * (1 + encargos) + beneficios;
    var prod = getDef(pessoa, 'producao', true);
    if (prod) horas += dec(pessoa.horas_mes, nome + '.horas_mes');
  });
  var fixas = getDef(c, 'despesas_fixas', 0);
  if (fixas !== null && typeof fixas === 'object'){
    var soma = 0; Object.keys(fixas).forEach(function(k){ soma += dec(fixas[k], 'custos.despesas_fixas'); }); fixas = soma;
  } else fixas = dec(fixas, 'custos.despesas_fixas');
  var perc = c.percentuais || {};
  if (!('imposto' in perc)) throw new ErroEntrada('custos.percentuais.imposto: informe a alíquota efetiva (último DAS / faturamento do mês)');
  if (!('inadimplencia' in perc)) premissas.push('inadimplência 3% (padrão do método)');
  var pr = {imposto: taxa(perc.imposto, 'imposto'), comissoes: taxa(getDef(perc, 'comissoes', 0), 'comissoes'),
            inadimplencia: taxa(getDef(perc, 'inadimplencia', p.padroes_custos.inadimplencia), 'inadimplencia'),
            reserva: taxa(getDef(perc, 'reserva', 0), 'reserva')};
  var deducoes = pr.imposto + pr.comissoes + pr.inadimplencia + pr.reserva;
  if (!('tempo_produtivo' in c)) premissas.push('tempo produtivo 75% (padrão do método)');
  var produtivo = taxa(getDef(c, 'tempo_produtivo', p.padroes_custos.tempo_produtivo), 'tempo_produtivo');
  var horasProd = horas * produtivo;
  if (horasProd === 0) throw new ErroEntrada('ninguém da equipe está como producao=true com horas_mes: sem horas não há custo hora');
  var total = custoEquipe + fixas;
  var pe = deducoes < 1 ? total / (1 - deducoes) : null;
  return {custo_equipe: custoEquipe, despesas_fixas: fixas, custo_total_mensal: total, horas_disponiveis: horas,
          tempo_produtivo: produtivo, horas_produtivas: horasProd, custo_hora: total / horasProd, deducoes: deducoes,
          ponto_equilibrio: pe, premissas: premissas, percentuais: pr};
}

function norm(texto, campo, opcoes){
  var t = String(texto === null || texto === undefined ? '' : texto).trim().toLowerCase();
  t = t.replace(/ç/g, 'c').replace(/ú/g, 'u').replace(/é/g, 'e').replace(/á/g, 'a').replace(/simples nacional/g, 'simples').replace(/lucro /g, '');
  if (opcoes.indexOf(t) < 0) throw new ErroEntrada(campo + ': use um de ' + opcoes.join(', ') + ' (veio ' + JSON.stringify(texto) + ')');
  return t;
}

function horasCliente(cli, p){
  var regime = norm(cli.regime, 'regime', p.regimes);
  var atividade = norm(getDef(cli, 'atividade', 'servicos'), 'atividade', Object.keys(p.fator_atividade));
  var complexidade = norm(getDef(cli, 'complexidade', 'normal'), 'complexidade', Object.keys(p.fator_complexidade));
  var deps = {fiscal: getDef(cli, 'fiscal', true), contabil: getDef(cli, 'contabil', true), dp: getDef(cli, 'dp', true)};
  var qtd = {apuracao: 1, obrigacoes_acessorias: 1,
    notas_emitidas: dec(getDef(cli, 'notas_emitidas', 0), 'notas_emitidas'),
    notas_recebidas: dec(getDef(cli, 'notas_recebidas', 0), 'notas_recebidas'),
    lancamentos: 1, fechamento: 1, conciliacao: dec(getDef(cli, 'contas', 0), 'contas'),
    prolabore: getDef(cli, 'prolabore', true) ? 1 : 0,
    folha: dec(getDef(cli, 'funcionarios', 0), 'funcionarios'), atendimento: 1};
  var fa = Number(p.fator_atividade[atividade]), fc = Number(p.fator_complexidade[complexidade]);
  var linhas = [], totalMin = 0;
  Object.keys(p.minutos).forEach(function(tarefa){
    var par = p.minutos[tarefa], dep = par.departamento;
    if (dep !== 'gestao' && !deps[dep]) return;
    var q = qtd[tarefa];
    if (q === 0) return;
    var minutos = Number(par[regime]) * q * fc * (dep === 'fiscal' ? fa : 1);
    totalMin += minutos;
    linhas.push({tarefa: tarefa, departamento: dep, quantidade: String(q), minutos: reais(minutos), _min: minutos});
  });
  return {regime: regime, atividade: atividade, complexidade: complexidade, horas: totalMin / 60, linhas: linhas, fa: fa, fc: fc};
}

function preco(custoHoras, deducoes, margem, p){
  var teto = Number(p.metodo.teto_deducoes_mais_margem);
  if (Math.round((deducoes + margem) * 1e9) >= Math.round(teto * 1e9))
    throw new ErroEntrada('deduções (' + reais(deducoes * 100) + '%) + margem (' + reais(margem * 100) + '%) chegam a ' +
      reais((deducoes + margem) * 100) + '%, acima de 90%: a margem pedida é impossível, use uma menor');
  return custoHoras / (1 - deducoes - margem);
}

function precificarCliente(cli, esc, margem, p){
  var h = horasCliente(cli, p);
  var passo = Number(p.metodo.arredondar_para_cima_de);
  var custoHoras = h.horas * esc.custo_hora;
  var calculado = preco(custoHoras, esc.deducoes, margem, p);
  var piso = dec(p.piso[h.regime], 'piso.' + h.regime);
  var usouPiso = calculado < piso;
  var sugerido = paraCima(Math.max(calculado, piso), passo);
  var horasAd = 0, itens = [];
  (cli.adicionais || []).forEach(function(nome){
    if (!(nome in p.adicionais_horas)) throw new ErroEntrada('adicional desconhecido ' + JSON.stringify(nome) + '; informe as horas em parametros.adicionais_horas');
    var hh = Number(p.adicionais_horas[nome]);
    horasAd += hh; itens.push({servico: nome, horas: String(hh)});
  });
  var valorAd = horasAd ? paraCima(preco(horasAd * esc.custo_hora, esc.deducoes, margem, p), passo) : 0;
  var total = sugerido + valorAd;
  var horasTot = h.horas + horasAd;
  var lucro = total - total * esc.deducoes - horasTot * esc.custo_hora;
  var deps = {};
  h.linhas.forEach(function(l){ deps[l.departamento] = (deps[l.departamento] || 0) + l._min / 60; });
  var depsR = {}; Object.keys(deps).forEach(function(k){ depsR[k] = reais(deps[k]); });
  return {
    cliente: getDef(cli, 'cliente', 'cliente'), regime: h.regime, atividade: h.atividade, complexidade: h.complexidade,
    horas_mes: reais(h.horas), horas_por_departamento: depsR, linhas: h.linhas,
    custo_das_horas: reais(custoHoras), preco_calculado: reais(calculado), piso_regime: reais(piso),
    aplicou_piso: usouPiso, honorario_sugerido: reais(sugerido), adicionais: itens, valor_adicionais: reais(valorAd),
    total_proposta: reais(total),
    demonstrativo: {receita: reais(total), deducoes: reais(total * esc.deducoes), custo_horas: reais(horasTot * esc.custo_hora),
      lucro: reais(lucro), margem_real_pct: total ? reais(lucro / total * 100) : '0.00',
      valor_hora_vendida: horasTot ? reais(total / horasTot) : '0.00'},
    _n: {horas: h.horas, custoHoras: custoHoras, calculado: calculado, piso: piso, sugerido: sugerido, horasAd: horasAd,
         valorAd: valorAd, total: total, lucro: lucro, horasTot: horasTot, fa: h.fa, fc: h.fc,
         deducoesRs: total * esc.deducoes, custoHorasTot: horasTot * esc.custo_hora, margemReal: total ? lucro / total * 100 : 0,
         horaVendida: horasTot ? total / horasTot : 0, passo: passo}
  };
}

function situacao(atual, sugerido){
  if (atual >= sugerido) return 'Adequado';
  if (atual >= sugerido * Number(PLAN.metodo.limite_atencao)) return 'Atenção';
  return 'Abaixo';
}

function proposta(entrada){
  var p = carregarParametros(entrada);
  var esc = custoEscritorio(entrada, p);
  if (!('margem' in entrada)) throw new ErroEntrada('informe margem (margem de lucro desejada; faixa saudável ensinada 15% a 30%)');
  var margem = taxa(entrada.margem, 'margem');
  var clientes = entrada.clientes || (entrada.cliente ? [entrada.cliente] : []);
  if (!clientes.length) throw new ErroEntrada('informe cliente (ou clientes) com regime, atividade, complexidade e volumes');
  var res = clientes.map(function(cli){ return precificarCliente(cli, esc, margem, p); });
  var lo = Number(p.metodo.margem_saudavel[0]), hi = Number(p.metodo.margem_saudavel[1]);
  var alertas = [];
  if (margem > hi) alertas.push('margem acima de 30%: confira se o cálculo não está errado antes de usar');
  if (margem < lo) alertas.push('margem abaixo de 15%: abaixo da faixa saudável ensinada');
  var escS = {custo_hora: reais(esc.custo_hora), deducoes: frac4(esc.deducoes), margem: reais(margem * 100), alertas: alertas,
    custo_total_mensal: esc.custo_total_mensal === null ? null : reais(esc.custo_total_mensal),
    ponto_equilibrio: esc.ponto_equilibrio === null ? null : reais(esc.ponto_equilibrio),
    horas_produtivas: esc.horas_produtivas === null || esc.horas_produtivas === undefined ? null : reais(esc.horas_produtivas),
    premissas: esc.premissas, _n: esc, _margem: margem};
  if (esc.custo_equipe !== undefined){
    escS.custo_equipe = reais(esc.custo_equipe); escS.despesas_fixas = reais(esc.despesas_fixas);
    escS.horas_disponiveis = reais(esc.horas_disponiveis); escS.tempo_produtivo = frac4(esc.tempo_produtivo);
  }
  return {comando: 'proposta', escritorio: escS, propostas: res, fonte: 'Planilha de Precificação V2.0 (Day)'};
}

/* ---- tabela, urgência, extras, 6x1 ---- */
function cmdTabela(faturamento, funcionarios, regime){
  var t = TAB.tabela_simples;
  if (faturamento < 0 || funcionarios < 0) throw new ErroEntrada('faturamento e funcionários não podem ser negativos');
  var out = {fonte: t.fonte, inclui: t.inclui, faturamento_mes: String(faturamento), funcionarios: funcionarios};
  if (String(regime || 'simples').trim().toLowerCase() !== 'simples'){
    out.situacao = 'fora_da_tabela';
    out.aviso = 'A tabela da aula só cobre o Simples Nacional. Calcule pelo custo (aba Pelo custo).';
    return out;
  }
  var extras = Math.max(0, funcionarios - t.funcionarios_incluidos);
  var adicional = extras * t.adicional_por_funcionario;
  var faixa = null;
  for (var i = 0; i < t.faixas.length; i++){ var f = t.faixas[i]; if (f.de <= faturamento && faturamento <= f.ate){ faixa = f; break; } }
  out.funcionarios_extras = extras; out.adicional_funcionarios = reais(adicional);
  if (!faixa){
    var teto = t.faixas[t.faixas.length - 1].ate;
    var abaixo = t.faixas.filter(function(f){ return f.ate < faturamento; }).map(function(f){ return f.rotulo; }).slice(-1);
    var acima = t.faixas.filter(function(f){ return f.de > faturamento; }).map(function(f){ return f.rotulo; }).slice(0, 1);
    out.situacao = faturamento > teto ? 'fora_da_tabela' : 'entre_faixas';
    out.faixas_vizinhas = abaixo.concat(acima);
    out.aviso = (faturamento > teto ? 'Faturamento acima da última faixa da aula.' : 'Faturamento entre duas faixas da aula; o material não diz qual usar.')
      + ' Calcule pelo custo (aba Pelo custo) e use a tabela só para comparar.';
    return out;
  }
  out.situacao = 'na_tabela'; out.faixa = faixa.rotulo; out.base_min = reais(faixa.min); out.base_max = reais(faixa.max);
  out.honorario_min = reais(faixa.min + adicional); out.honorario_max = reais(faixa.max + adicional);
  return out;
}

function cmdUrgencia(base, nivel){
  var t = TAB.urgencia_irpf;
  if (!(base > 0)) throw new ErroEntrada('a base precisa ser maior que zero');
  var niveis = t.niveis;
  if (nivel){
    niveis = niveis.filter(function(n){ return n.chave === nivel; });
    if (!niveis.length) throw new ErroEntrada('nível desconhecido: ' + nivel + '. Use: ' + t.niveis.map(function(n){ return n.chave; }).join(', '));
  }
  var linhas = niveis.map(function(n){
    return {nivel: n.chave, quando: n.quando, acrescimo_pct: Math.round(n.acrescimo * 100), honorario: reais(base * (1 + n.acrescimo))};
  });
  var out = {fonte: t.fonte, regra: t.regra, base: reais(base), tabela: linhas};
  if (base < t.base_minima_recomendada) out.aviso = 'Base abaixo do mínimo recomendado pelo material (R$ ' + reais(t.base_minima_recomendada) + ').';
  return out;
}

function cmdExtras(servico, quantidade, urgente){
  var t = TAB.servicos_extras;
  var item = null;
  t.itens.forEach(function(i){ if (i.chave === servico) item = i; });
  if (!item) throw new ErroEntrada('serviço desconhecido: ' + servico);
  if (quantidade < 1) throw new ErroEntrada('a quantidade precisa ser 1 ou mais');
  var unit = item.valor, acr = urgente ? t.urgencia_acrescimo : 0;
  var total = unit * quantidade * (1 + acr);
  var out = {fonte: t.fonte, chave: item.chave, grupo: item.grupo, servico: item.servico, forma: item.forma, valor_unitario: reais(unit),
    quantidade: quantidade, urgencia_acrescimo_pct: acr * 100, total: reais(total), a_partir_de: item.a_partir_de};
  if (item.a_partir_de) out.aviso = "Valor 'a partir de': orce conforme complexidade, prazo e volume.";
  return out;
}

function cmdProjeto6x1(funcionarios, convencoes, implantacao){
  var t = TAB.projeto_6x1;
  if (funcionarios < 1 || convencoes < 1) throw new ErroEntrada('funcionários e convenções precisam ser 1 ou mais');
  var regua = t.piso + Math.max(0, funcionarios - t.funcionarios_no_piso) * t.por_funcionario_adicional;
  var valor = regua;
  if (convencoes > 1) valor = valor * (1 + t.mais_de_uma_convencao_acrescimo);
  if (implantacao) valor += t.implantacao_adicional;
  return {fonte: t.fonte, tipo: t.tipo, funcionarios: funcionarios, regua: reais(regua), convencoes: convencoes, implantacao: !!implantacao,
    valor_sugerido: reais(valor), acompanhamento_mensal_a_partir_de: reais(t.acompanhamento_mensal_a_partir_de),
    aviso: 'Sugestão do material para começar; ajuste ao escopo, ao seu custo e aos tributos do escritório.',
    _n: {regua: regua, valor: valor, extraConv: convencoes > 1 ? regua * t.mais_de_uma_convencao_acrescimo : 0, impl: implantacao ? t.implantacao_adicional : 0}};
}

/* ===== Interface ===== */
var R = document.getElementById('ac-calc-honorarios');
if (!R) return;
function $(s){ return R.querySelector(s); }
function $$(s){ return Array.prototype.slice.call(R.querySelectorAll(s)); }
function F(n){ return R.querySelector('[data-f="' + n + '"]'); }
function O(n){ return R.querySelector('[data-out="' + n + '"]'); }
function esc(s){ return String(s).replace(/[&<>"']/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]; }); }

function fmtNum(s, casas){
  var n = typeof s === 'number' ? s : parseFloat(s);
  var neg = n < 0;
  var t = reais(Math.abs(n)).split('.');
  var i = t[0].replace(/\B(?=(\d{3})+(?!\d))/g, '.');
  return (neg ? '-' : '') + i + (casas === 0 ? '' : ',' + t[1]);
}
function money(s){ var n = typeof s === 'number' ? s : parseFloat(s); return (n < 0 ? '-R$ ' : 'R$ ') + fmtNum(Math.abs(n)); }
function moneyInt(s){ var n = parseFloat(s); return Math.abs(n - Math.round(n)) < 0.005 ? (n < 0 ? '-R$ ' : 'R$ ') + fmtNum(Math.abs(Math.round(n)), 0) : money(s); }
function hh(s){ return fmtNum(s) + ' h'; }
function pct(n){ return String(Math.round(n * 100) / 100).replace('.', ','); }
function bigHtml(s){ var t = fmtNum(s).split(','); return '<span class="acch-cur">R$</span>' + t[0] + '<small>,' + t[1] + '</small>'; }
function numStr(n){ return String(Math.round(n * 1e8) / 1e8).replace('.', ','); }

function parseNum(s, url){
  if (s === null || s === undefined) return null;
  s = String(s).trim().replace(/\s/g, '').replace(/^R\$/i, '');
  if (s === '') return null;
  if (s.indexOf(',') >= 0) s = s.replace(/\./g, '').replace(',', '.');
  else if (!url && /^\d{1,3}(\.\d{3})+$/.test(s)) s = s.replace(/\./g, '');
  var n = Number(s);
  return isFinite(n) ? n : NaN;
}
function val(el){ return parseNum(el.value); }
function setF(n, v){ var el = F(n); if (el) el.value = (v === null || v === undefined) ? '' : v; }

var LABEL_TAREFA = {apuracao: 'Apuração e guias', obrigacoes_acessorias: 'Obrigações acessórias', notas_emitidas: 'Notas emitidas',
  notas_recebidas: 'Notas recebidas', lancamentos: 'Lançamentos', conciliacao: 'Conciliação bancária', fechamento: 'Fechamento e obrigações anuais',
  prolabore: 'Pró-labore', folha: 'Folha (por funcionário)', atendimento: 'Atendimento'};
var LABEL_ADIC = {bpo_financeiro: 'BPO financeiro', relatorio_gerencial: 'Relatório gerencial', reuniao_resultados: 'Reunião de resultados',
  planejamento_tributario: 'Planejamento tributário', controle_ponto: 'Controle de ponto'};
var LABEL_DEP = {fiscal: 'Fiscal', contabil: 'Contábil', dp: 'DP', gestao: 'Gestão'};
var LABEL_REGIME = {simples: 'Simples Nacional', presumido: 'Lucro Presumido', real: 'Lucro Real'};
var LABEL_ATIV = {servicos: 'Serviços', comercio: 'Comércio', industria: 'Indústria', misto: 'Misto'};
var LABEL_COMPL = {baixa: 'Baixa', normal: 'Normal', alta: 'Alta'};
var ABAS = ['custo', 'tabela', 'extras', 'urgencia', '6x1'];
var ALIAS = {custo: 'custo', proposta: 'custo', 'pelo-custo': 'custo', pelocusto: 'custo', tabela: 'tabela', extras: 'extras', urgencia: 'urgencia',
  'urgência': 'urgencia', '6x1': '6x1', 'projeto-6x1': '6x1', projeto6x1: '6x1'};
var abaAtual = 'custo';

/* ---- equipe e despesas ---- */
function novaPessoa(d){
  d = d || {};
  var div = document.createElement('div');
  div.className = 'acch-person'; div.setAttribute('data-row', 'pessoa');
  div.innerHTML =
    '<label class="acch-f acch-span2 acch-pn"><span>Cargo ou nome</span><input class="acch-in" data-k="nome" type="text" placeholder="Ex.: analista fiscal" autocomplete="off"></label>' +
    '<label class="acch-f acch-ps"><span>Salário ou pró-labore (R$)</span><input class="acch-in" data-k="salario" inputmode="decimal" placeholder="0" autocomplete="off"></label>' +
    '<label class="acch-f acch-pe"><span>Encargos (%)</span><input class="acch-in" data-k="encargos" inputmode="decimal" placeholder="0" autocomplete="off"></label>' +
    '<label class="acch-f acch-pb"><span>Benefícios (R$)</span><input class="acch-in" data-k="beneficios" inputmode="decimal" placeholder="0" autocomplete="off"></label>' +
    '<label class="acch-f acch-ph"><span>Horas por mês</span><input class="acch-in" data-k="horas" inputmode="decimal" placeholder="Ex.: 176" autocomplete="off"></label>' +
    '<div class="acch-person-foot"><label class="acch-chk"><input type="checkbox" data-k="producao" checked> Produz (atende cliente)</label>' +
    '<button type="button" class="acch-link" data-act="rm-pessoa">Remover</button></div>';
  var s = function(k, v){ var e = div.querySelector('[data-k="' + k + '"]'); if (e && v !== undefined && v !== null) e.value = v; };
  s('nome', d.nome); s('salario', d.salario); s('encargos', d.encargos); s('beneficios', d.beneficios); s('horas', d.horas);
  if (d.producao === false) div.querySelector('[data-k="producao"]').checked = false;
  return div;
}
function novaDespesa(d){
  d = d || {};
  var div = document.createElement('div');
  div.className = 'acch-desp'; div.setAttribute('data-row', 'desp');
  div.innerHTML =
    '<label class="acch-f"><span>Despesa</span><input class="acch-in" data-k="nome" type="text" placeholder="Ex.: aluguel" autocomplete="off"></label>' +
    '<label class="acch-f"><span>Valor por mês (R$)</span><input class="acch-in" data-k="valor" inputmode="decimal" placeholder="0" autocomplete="off"></label>' +
    '<button type="button" class="acch-link acch-rm" data-act="rm-desp">Remover</button>';
  var s = function(k, v){ var e = div.querySelector('[data-k="' + k + '"]'); if (e && v !== undefined && v !== null) e.value = v; };
  s('nome', d.nome); s('valor', d.valor);
  return div;
}

/* ---- leitura do formulário (aba custo) ---- */
function rowVal(row, k){ var e = row.querySelector('[data-k="' + k + '"]'); return e ? e.value : ''; }
function lerCusto(){
  var faltas = [], erros = [];
  function num(raw, rotulo, opts){
    opts = opts || {};
    var n = parseNum(raw);
    if (n === null) return null;
    if (isNaN(n)){ erros.push(rotulo + ': valor inválido'); return null; }
    if (n < 0){ erros.push(rotulo + ': não pode ser negativo'); return null; }
    if (opts.pct && n > 100){ erros.push(rotulo + ': use um valor de 0 a 100'); return null; }
    return n;
  }
  var equipe = [], temProd = false, snapEq = [];
  $$('[data-row="pessoa"]').forEach(function(row, i){
    var nome = rowVal(row, 'nome').trim(), idx = nome || ('pessoa ' + (i + 1));
    var raw = {sal: rowVal(row, 'salario'), enc: rowVal(row, 'encargos'), ben: rowVal(row, 'beneficios'), h: rowVal(row, 'horas')};
    var prod = row.querySelector('[data-k="producao"]').checked;
    if (!nome && !raw.sal.trim() && !raw.enc.trim() && !raw.ben.trim() && !raw.h.trim()) return;
    var sal = num(raw.sal, 'Salário de ' + idx), enc = num(raw.enc, 'Encargos de ' + idx, {pct: true}), ben = num(raw.ben, 'Benefícios de ' + idx), h = num(raw.h, 'Horas de ' + idx);
    var pe = {nome: nome || idx, salario: sal || 0, encargos: enc === null ? 0 : enc / 100, beneficios: ben || 0, producao: prod};
    if (h !== null) pe.horas_mes = h;
    snapEq.push(pe);
    if (prod){
      if (h === null) faltas.push('horas por mês de ' + idx);
      else if (h > 0) temProd = true;
    }
    equipe.push(pe);
  });
  if (!equipe.length) faltas.push('pelo menos uma pessoa na equipe');
  else if (!temProd && !faltas.some(function(f){ return f.indexOf('horas por mês') === 0; })) faltas.push('pelo menos uma pessoa que atende clientes, com horas por mês');
  var desp = {}, nd = 0;
  $$('[data-row="desp"]').forEach(function(row){
    var nome = rowVal(row, 'nome').trim(), raw = rowVal(row, 'valor');
    if (!nome && !raw.trim()) return;
    var v = num(raw, 'Despesa ' + (nome || (nd + 1)));
    nd++;
    var k = nome || ('despesa ' + nd); while (k in desp) k += ' (2)';
    desp[k] = v === null ? 0 : v;
  });
  var imposto = num(F('imposto').value, 'Imposto', {pct: true});
  if (imposto === null && !erros.length) faltas.push('imposto (alíquota efetiva)');
  var inad = num(F('inadimplencia').value, 'Inadimplência', {pct: true});
  var com = num(F('comissoes').value, 'Comissões', {pct: true});
  var res = num(F('reserva').value, 'Reserva', {pct: true});
  var tempo = num(F('tempo').value, 'Tempo produtivo', {pct: true});
  var margem = num(F('margem').value, 'Margem', {pct: true});
  if (margem === null && !erros.length) faltas.push('margem de lucro (passo 3)');
  var regime = F('regime').value;
  var cli = {regime: regime, atividade: F('atividade').value, complexidade: F('complexidade').value,
    fiscal: F('dep-fiscal').checked, contabil: F('dep-contabil').checked, dp: F('dep-dp').checked,
    notas_emitidas: num(F('notas_emitidas').value, 'Notas emitidas') || 0, notas_recebidas: num(F('notas_recebidas').value, 'Notas recebidas') || 0,
    contas: num(F('contas').value, 'Contas') || 0, funcionarios: num(F('funcionarios').value, 'Funcionários') || 0,
    prolabore: F('prolabore').checked, adicionais: $$('[data-ad]').filter(function(e){ return e.checked; }).map(function(e){ return e.getAttribute('data-ad'); })};
  var pisoDef = Number(PLAN.piso[regime]);
  var pisoN = num(F('piso').value, 'Piso');
  var atual = num(F('atual').value, 'Quanto paga hoje');
  if (atual !== null) cli.honorario_atual = atual;
  var entrada = {custos: {equipe: equipe.map(function(e){ var o = {nome: e.nome, salario: e.salario, encargos: e.encargos, beneficios: e.beneficios, producao: e.producao}; if (e.horas_mes !== undefined) o.horas_mes = e.horas_mes; return o; }),
    despesas_fixas: desp,
    percentuais: {imposto: imposto === null ? undefined : imposto / 100, comissoes: (com || 0) / 100, inadimplencia: (inad === null ? 3 : inad) / 100, reserva: (res || 0) / 100},
    tempo_produtivo: (tempo === null ? 75 : tempo) / 100},
    margem: margem === null ? undefined : margem / 100, cliente: cli};
  if (pisoN !== null && pisoN !== pisoDef) entrada.parametros = {piso: {}}, entrada.parametros.piso[regime] = pisoN;
  // limpar undefined (JSON do link e do motor)
  if (entrada.custos.percentuais.imposto === undefined) delete entrada.custos.percentuais.imposto;
  if (entrada.margem === undefined) delete entrada.margem;
  return {faltas: faltas, erros: erros, entrada: entrada, atual: atual, margemPct: margem};
}

/* ---- renderização aba custo ---- */
function resultadoVazio(L){
  var itens = L.erros.concat(L.faltas.map(function(f){ return 'Falta: ' + f; }));
  return '<div class="acch-card acch-empty acch-redtop"><p class="acch-k">Seu resultado aparece aqui</p>' +
    '<h2 class="acch-t" style="margin-top:6px">Preencha os passos <i>1, 2 e 3</i></h2>' +
    '<ul class="acch-miss">' + itens.map(function(i){ return '<li>' + esc(i) + '</li>'; }).join('') + '</ul>' +
    '<p class="acch-small" style="margin-top:14px">Quer ver como funciona? Use o botão Carregar exemplo do manual.</p></div>';
}
function conta(n, tit, corpo){ return '<div class="acch-conta"><span class="acch-cn">' + n + '</span><div><b>' + tit + '</b><p>' + corpo + '</p></div></div>'; }

function renderCusto(){
  var L = lerCusto();
  var box = O('resultado-custo'), mini = O('mini-v');
  var totD = 0, algum = false;
  $$('[data-row="desp"]').forEach(function(r){ var v = parseNum(rowVal(r, 'valor')); if (v && isFinite(v)) totD += v; });
  O('tot-desp').textContent = money(totD);
  var al = O('margem-alerta');
  if (L.margemPct !== null && L.margemPct > 30) al.innerHTML = '<div class="acch-alert">Margem acima de 30%: confira se o cálculo não está errado antes de usar.</div>';
  else if (L.margemPct !== null && L.margemPct < 15) al.innerHTML = '<div class="acch-alert">Margem abaixo de 15%: abaixo da faixa saudável ensinada.</div>';
  else al.innerHTML = '';
  window.ACCH.ultimo = null;
  if (L.erros.length || L.faltas.length){
    box.innerHTML = resultadoVazio(L); mini.textContent = 'R$ 0'; O('mini').style.display = 'none';
    return;
  }
  var out;
  try { out = proposta(L.entrada); }
  catch (e){
    if (!(e instanceof ErroEntrada)) throw e;
    var msg = e.message.replace(/(\d)\.(\d)/g, '$1,$2');
    var imposs = /impossível/.test(msg);
    box.innerHTML = '<div class="acch-card acch-redtop acch-empty"><p class="acch-k">' + (imposs ? 'Margem impossível' : 'Não consegui calcular') + '</p>' +
      '<h2 class="acch-t" style="margin-top:6px">' + (imposs ? 'Use uma margem <i>menor</i>' : 'Confira os <i>campos</i>') + '</h2>' +
      '<p class="acch-hint" style="margin-top:10px" data-out="erro-motor">' + esc(msg) + '</p></div>';
    O('mini').style.display = 'none';
    return;
  }
  var pr = out.propostas[0], n = pr._n, en = out.escritorio, e0 = en._n;
  window.ACCH.ultimo = out;
  O('mini').style.display = '';
  mini.textContent = moneyInt(pr.honorario_sugerido);
  var h = '';
  h += '<div class="acch-hero" data-out="hero"><p class="acch-k">Honorário sugerido</p><div class="acch-big" data-v="' + pr.honorario_sugerido + '" data-id="sugerido">' + bigHtml(pr.honorario_sugerido) + '</div>' +
       '<p style="font-size:14px;color:#ffe3e7">por mês, ' + LABEL_REGIME[pr.regime] + ', ' + LABEL_ATIV[pr.atividade].toLowerCase() + ', complexidade ' + LABEL_COMPL[pr.complexidade].toLowerCase() + '</p>' +
       (pr.aplicou_piso ? '<p style="margin-top:8px"><span class="acch-pill" style="color:#fff;border-color:#fff">Aplicou o piso do regime</span></p>' : '') + '</div>';
  h += '<div class="acch-stats">' +
    '<div class="acch-stat acch-g"><p class="acch-k">Adicionais</p><div class="acch-v" data-v="' + pr.valor_adicionais + '" data-id="adicionais">' + money(pr.valor_adicionais) + '</div><p class="acch-note">' + (pr.adicionais.length ? pr.adicionais.map(function(a){ return LABEL_ADIC[a.servico] || a.servico; }).join(', ') : 'nenhum marcado') + '</p></div>' +
    '<div class="acch-stat acch-g"><p class="acch-k">Total da proposta</p><div class="acch-v acch-gold" data-v="' + pr.total_proposta + '" data-id="total">' + money(pr.total_proposta) + '</div><p class="acch-note">sugerido + adicionais</p></div>' +
    '<div class="acch-stat acch-gr"><p class="acch-k">Lucro mensal</p><div class="acch-v" data-v="' + pr.demonstrativo.lucro + '" data-id="lucro">' + money(pr.demonstrativo.lucro) + '</div><p class="acch-note">margem real ' + pct(parseFloat(pr.demonstrativo.margem_real_pct)) + '%</p></div>' +
    '<div class="acch-stat acch-gr"><p class="acch-k">Hora vendida</p><div class="acch-v" data-v="' + pr.demonstrativo.valor_hora_vendida + '" data-id="hora-vendida">' + money(pr.demonstrativo.valor_hora_vendida) + '</div><p class="acch-note">receita por hora trabalhada</p></div>' +
    '<div class="acch-stat"><p class="acch-k">Custo hora</p><div class="acch-v" data-v="' + en.custo_hora + '" data-id="custo-hora">' + money(en.custo_hora) + '</div><p class="acch-note">do seu escritório</p></div>' +
    '<div class="acch-stat"><p class="acch-k">Horas do cliente</p><div class="acch-v" data-v="' + pr.horas_mes + '" data-id="horas-cliente">' + fmtNum(pr.horas_mes) + '<small> h/mês</small></div><p class="acch-note">na rotina</p></div>' +
    '<div class="acch-stat"><p class="acch-k">Preço calculado</p><div class="acch-v" data-v="' + pr.preco_calculado + '" data-id="preco-calculado">' + money(pr.preco_calculado) + '</div><p class="acch-note">antes do piso e do arredondamento</p></div>' +
    '<div class="acch-stat' + (pr.aplicou_piso ? ' acch-rd' : '') + '"><p class="acch-k">Piso do regime</p><div class="acch-v" data-v="' + pr.piso_regime + '" data-id="piso">' + money(pr.piso_regime) + '</div><p class="acch-note">' + (pr.aplicou_piso ? 'o piso valeu, o cálculo deu menos' : 'o cálculo ficou acima do piso') + '</p></div>' +
    '</div>';
  if (en.alertas.length) h += en.alertas.map(function(a){ return '<div class="acch-alert">' + esc(a.charAt(0).toUpperCase() + a.slice(1)) + '.</div>'; }).join('');
  // veredito
  if (L.atual !== null){
    var sug = n.sugerido, sit = situacao(L.atual, sug), dif = L.atual - sug;
    var cls = {'Adequado': 'adequado', 'Atenção': 'atencao', 'Abaixo': 'abaixo'}[sit];
    var txt = {'Adequado': 'Este cliente já paga o sugerido ou mais.', 'Atenção': 'Está até 15% abaixo do sugerido. Vale reajustar.', 'Abaixo': 'Está mais de 15% abaixo do sugerido. Seu escritório está bancando a diferença.'}[sit];
    h += '<div class="acch-verd acch-v-' + cls + '" data-out="veredito" data-situacao="' + sit + '"><p class="acch-k">Quanto ele paga hoje</p>' +
      '<p style="margin:8px 0 6px"><span class="acch-badge" data-id="situacao">' + sit + '</span></p>' +
      '<p style="font-size:15px;color:#f6f1ef">' + money(L.atual) + ' por mês contra ' + money(sug) + ' sugeridos. ' + txt + '</p>' +
      '<div class="acch-diffs"><div><p class="acch-k">Diferença por mês</p><div class="acch-diff ' + (dif >= 0 ? 'acch-pos' : 'acch-neg') + '" data-v="' + reais(dif) + '" data-id="dif-mes">' + (dif >= 0 ? '+' : '') + money(dif) + '</div></div>' +
      '<div><p class="acch-k">Diferença por ano</p><div class="acch-diff ' + (dif >= 0 ? 'acch-pos' : 'acch-neg') + '" data-v="' + reais(dif * 12) + '" data-id="dif-ano">' + (dif >= 0 ? '+' : '') + money(dif * 12) + '</div></div></div>' +
      '<p class="acch-small" style="margin-top:10px">Comparado ao honorário sugerido, sem os adicionais. Régua: Adequado paga o sugerido ou mais; Atenção, até 15% abaixo; Abaixo, mais de 15% abaixo.</p></div>';
  }
  // conta aberta
  var ded = e0.percentuais;
  var linhas = pr.linhas.map(function(l){ return '<div class="acch-tr"><span>' + (LABEL_TAREFA[l.tarefa] || l.tarefa) + '</span><span>' + fmtNum(parseFloat(l.quantidade), parseFloat(l.quantidade) % 1 ? 2 : 0) + '</span><span>' + pct(parseFloat(l.minutos)) + ' min</span></div>'; }).join('');
  var m = L.entrada.margem, dtot = e0.deducoes;
  var c = '';
  c += conta(1, 'Custo do escritório por mês', 'Equipe <em>' + money(en.custo_equipe) + '</em> (salário x encargos + benefícios) + despesas fixas <em>' + money(en.despesas_fixas) + '</em> = <em>' + money(en.custo_total_mensal) + '</em>');
  c += conta(2, 'Horas produtivas', 'Horas de quem atende cliente: ' + fmtNum(en.horas_disponiveis) + ' h x tempo produtivo ' + pct(e0.tempo_produtivo * 100) + '% = <em>' + fmtNum(en.horas_produtivas) + ' h</em>');
  c += conta(3, 'Custo hora', money(en.custo_total_mensal) + ' ÷ ' + fmtNum(en.horas_produtivas) + ' h = <em>' + money(en.custo_hora) + '</em>');
  c += conta(4, 'Deduções sobre o que você fatura', 'Imposto ' + pct(ded.imposto * 100) + '% + comissões ' + pct(ded.comissoes * 100) + '% + inadimplência ' + pct(ded.inadimplencia * 100) + '% + reserva ' + pct(ded.reserva * 100) + '% = <em>' + pct(dtot * 100) + '%</em>');
  c += conta(5, 'Tempo do cliente', 'Minutos por tarefa no regime ' + LABEL_REGIME[pr.regime] + ', x complexidade ' + LABEL_COMPL[pr.complexidade].toLowerCase() + ' (' + String(n.fc).replace('.', ',') + ')' + (pr.atividade !== 'servicos' || n.fa !== 1 ? ', fiscal x atividade ' + LABEL_ATIV[pr.atividade].toLowerCase() + ' (' + String(n.fa).replace('.', ',') + ')' : '') +
    '.<span class="acch-tbl"><span class="acch-tr"><span>Tarefa</span><span>Qtd</span><span>Tempo</span></span>' + linhas + '</span><span style="display:block;margin-top:8px">Total: <em>' + fmtNum(pr.horas_mes) + ' h</em> (' + Object.keys(pr.horas_por_departamento).map(function(k){ return LABEL_DEP[k] + ' ' + fmtNum(pr.horas_por_departamento[k]) + ' h'; }).join(', ') + ')</span>');
  c += conta(6, 'Custo das horas do cliente', fmtNum(pr.horas_mes) + ' h x ' + money(en.custo_hora) + ' = <em>' + money(pr.custo_das_horas) + '</em>');
  c += conta(7, 'Preço calculado', money(pr.custo_das_horas) + ' ÷ (1 - ' + pct(dtot * 100) + '% de deduções - ' + pct(m * 100) + '% de margem) = <em>' + money(pr.preco_calculado) + '</em>');
  c += conta(8, 'Honorário sugerido', 'O maior entre o preço calculado e o piso de ' + money(pr.piso_regime) + ', arredondado para cima de 10 em 10 = <em>' + money(pr.honorario_sugerido) + '</em>' + (pr.aplicou_piso ? ' (o piso valeu)' : ''));
  if (n.horasAd > 0) c += conta(9, 'Adicionais', fmtNum(n.horasAd) + ' h x ' + money(en.custo_hora) + ' ÷ (1 - ' + pct(dtot * 100) + '% - ' + pct(m * 100) + '%), para cima de 10 em 10, sem piso = <em>' + money(pr.valor_adicionais) + '</em>. Total da proposta: <em>' + money(pr.total_proposta) + '</em>');
  var dm = pr.demonstrativo;
  c += conta(n.horasAd > 0 ? 10 : 9, 'Lucro do mês', 'Receita ' + money(dm.receita) + ' - deduções ' + money(dm.deducoes) + ' - custo das horas ' + money(dm.custo_horas) + ' = <em>' + money(dm.lucro) + '</em> (' + pct(parseFloat(dm.margem_real_pct)) + '% da receita)');
  if (en.ponto_equilibrio) c += conta(n.horasAd > 0 ? 11 : 10, 'Ponto de equilíbrio da carteira', money(en.custo_total_mensal) + ' ÷ (1 - ' + pct(dtot * 100) + '%) = <em>' + money(en.ponto_equilibrio) + '</em>. Se a sua carteira fatura menos que isso, o escritório paga para trabalhar.');
  h += '<details class="acch-det" open data-out="conta-aberta"><summary>Como chegamos nesse número</summary><div class="acch-det-b">' + c + '</div></details>';
  box.innerHTML = h;
}

/* ---- aba tabela ---- */
function renderTabela(){
  var box = O('resultado-tabela'), fx = O('t-faixas');
  var fat = parseNum(F('t-fat').value), fu = parseNum(F('t-func').value) || 0, reg = F('t-reg').value;
  var T = TAB.tabela_simples;
  var cur = null;
  var h = '';
  if (fat === null || isNaN(fat)){
    h = '<div class="acch-card acch-empty acch-redtop"><p class="acch-k">Seu resultado aparece aqui</p><h2 class="acch-t" style="margin-top:6px">Informe o <i>faturamento</i> do cliente</h2><p class="acch-small" style="margin-top:8px">A base da faixa já inclui pró-labore e até 1 funcionário. Cada funcionário a partir do 2º soma R$ ' + T.adicional_por_funcionario + '.</p></div>';
  } else {
    var r;
    try { r = cmdTabela(fat, Math.floor(fu), reg); } catch (e){ if (!(e instanceof ErroEntrada)) throw e; r = null; h = '<div class="acch-alert acch-bad">' + esc(e.message.charAt(0).toUpperCase() + e.message.slice(1)) + '.</div>'; }
    if (r){
      window.ACCH.ultimoTabela = r;
      if (r.situacao === 'na_tabela'){
        cur = r.faixa;
        var igual = r.honorario_min === r.honorario_max;
        h += '<div class="acch-hero"><p class="acch-k">Honorário pela tabela da aula</p>' +
          (igual ? '<div class="acch-big" data-id="t-honorario" data-v="' + r.honorario_min + '">' + bigHtml(r.honorario_min) + '</div>'
                 : '<div class="acch-big" data-id="t-honorario" data-v="' + r.honorario_min + '|' + r.honorario_max + '" style="font-size:clamp(34px,10vw,64px)">' + moneyInt(r.honorario_min) + '<small> a </small>' + moneyInt(r.honorario_max) + '</div>') +
          '<p style="font-size:14px;color:#ffe3e7">por mês, faixa ' + esc(r.faixa) + ' de faturamento</p></div>';
        h += '<div class="acch-card acch-gold"><p class="acch-k">A conta</p>' +
          '<div class="acch-line"><b>Base da faixa</b><span data-id="t-base">' + (r.base_min === r.base_max ? moneyInt(r.base_min) : moneyInt(r.base_min) + ' a ' + moneyInt(r.base_max)) + '</span></div>' +
          '<div class="acch-line"><b>Funcionários extras (' + r.funcionarios_extras + ' x ' + moneyInt(T.adicional_por_funcionario) + ')</b><span data-id="t-extras" data-v="' + r.adicional_funcionarios + '">' + moneyInt(r.adicional_funcionarios) + '</span></div>' +
          '<div class="acch-line"><b>Honorário</b><span>' + (igual ? moneyInt(r.honorario_min) : moneyInt(r.honorario_min) + ' a ' + moneyInt(r.honorario_max)) + '</span></div>' +
          '<p class="acch-small" style="margin-top:10px">A base inclui ' + esc(r.inclui) + '. ' + (igual ? '' : 'O material não diz quando usar a base menor ou a maior da faixa. ') + 'Compare sempre com o sugerido pelo seu custo: se a tabela der mais, ótimo; se der menos, o seu preço é o do custo.</p></div>';
      } else {
        h += '<div class="acch-card acch-redtop acch-empty" data-id="t-situacao" data-situacao="' + r.situacao + '"><p class="acch-k">' + (r.situacao === 'entre_faixas' ? 'Entre duas faixas' : 'Fora da tabela') + '</p><h2 class="acch-t" style="margin-top:6px">' + (r.situacao === 'entre_faixas' ? 'A tabela não diz <i>qual usar</i>' : 'Calcule pelo <i>seu custo</i>') + '</h2>' +
          '<p class="acch-hint" style="margin-top:10px" data-id="t-aviso">' + esc(r.aviso) + '</p>' +
          (r.faixas_vizinhas && r.faixas_vizinhas.length ? '<p class="acch-small">Faixas vizinhas: ' + r.faixas_vizinhas.map(esc).join(' e ') + '.</p>' : '') +
          '<p style="margin-top:14px"><button type="button" class="acch-btn" data-goto="custo">Calcular pelo meu custo</button></p></div>';
      }
    }
  }
  h += '<div class="acch-alert">Limites do material: ' + esc(T.lacunas) + '</div>';
  box.innerHTML = h;
  fx.innerHTML = '<p class="acch-k">Faixas da tabela (Simples Nacional)</p><div class="acch-faixas" style="margin-top:10px">' + T.faixas.map(function(f){
    return '<div class="acch-faixa' + (cur === f.rotulo ? ' acch-cur2' : '') + '"><p class="acch-k">' + esc(f.rotulo) + '</p><div class="acch-fv">' + (f.min === f.max ? moneyInt(f.min) : moneyInt(f.min) + ' a ' + moneyInt(f.max)) + '</div></div>';
  }).join('') + '</div><p class="acch-small" style="margin-top:12px">Base que já inclui pró-labore e até 1 funcionário. Cada funcionário a partir do 2º: + ' + moneyInt(T.adicional_por_funcionario) + '.</p>';
}

/* ---- aba extras ---- */
function montarExtras(){
  var cont = $('[data-list="extras"]'), grupos = [], mapa = {};
  TAB.servicos_extras.itens.forEach(function(i){ if (!mapa[i.grupo]){ mapa[i.grupo] = []; grupos.push(i.grupo); } mapa[i.grupo].push(i); });
  var h = '';
  grupos.forEach(function(g){
    h += '<h3 class="acch-xg" style="margin-top:18px">' + esc(g) + '</h3>';
    mapa[g].forEach(function(i){
      var preco = i.valor === 0 ? 'Cortesia' : (i.a_partir_de ? 'a partir de ' : '') + moneyInt(i.valor);
      h += '<div class="acch-xi" data-xi="' + i.chave + '"><label class="acch-xi-main"><input type="checkbox" data-xk="sel"><span class="acch-xi-name">' + esc(i.servico) + '</span><span class="acch-xi-price">' + preco + '<small>' + esc(i.forma) + '</small></span></label>' +
        '<div class="acch-xi-ctl"><label class="acch-f"><span>Quantidade</span><input class="acch-in" data-xk="qtd" inputmode="numeric" value="1" autocomplete="off"></label>' +
        '<label class="acch-chk"><input type="checkbox" data-xk="urg"> Urgência +50%</label></div></div>';
    });
  });
  cont.innerHTML = h;
}
function lerExtras(){
  var sel = [];
  $$('[data-xi]').forEach(function(row){
    if (!row.querySelector('[data-xk="sel"]').checked) return;
    var q = parseNum(row.querySelector('[data-xk="qtd"]').value);
    q = (q === null || isNaN(q) || q < 1) ? 1 : Math.floor(q);
    sel.push({chave: row.getAttribute('data-xi'), qtd: q, urg: row.querySelector('[data-xk="urg"]').checked});
  });
  return sel;
}
function renderExtras(){
  $$('[data-xi]').forEach(function(row){ row.classList.toggle('acch-sel', row.querySelector('[data-xk="sel"]').checked); });
  var box = O('resultado-extras'), sel = lerExtras(), t = TAB.servicos_extras;
  if (!sel.length){
    box.innerHTML = '<div class="acch-card acch-empty acch-redtop"><p class="acch-k">Seu orçamento aparece aqui</p><h2 class="acch-t" style="margin-top:6px">Marque os <i>serviços</i></h2><p class="acch-small" style="margin-top:8px">Todo adicional é aprovado pelo cliente antes da execução. Serviço previsto no contrato mensal não é cobrado de novo.</p></div>';
    window.ACCH.ultimoExtras = null; return;
  }
  var total = 0, apartir = false, urg = false, lin = '', itens = [];
  sel.forEach(function(s){
    var r = cmdExtras(s.chave, s.qtd, s.urg); itens.push(r);
    total += parseFloat(r.total); if (r.a_partir_de) apartir = true; if (s.urg) urg = true;
    lin += '<div class="acch-line"><b>' + esc(r.servico) + '<br><span style="font-weight:500;color:#8b8382;font-size:12px">' + s.qtd + ' x ' + money(r.valor_unitario) + ' (' + esc(r.forma) + ')' + (s.urg ? ' + 50% de urgência' : '') + '</span></b><span data-id="x-' + r.chave + '" data-v="' + r.total + '">' + money(r.total) + '</span></div>';
  });
  window.ACCH.ultimoExtras = {itens: itens, total: reais(total)};
  var h = '<div class="acch-hero"><p class="acch-k">Total dos serviços extras</p><div class="acch-big" data-id="x-total" data-v="' + reais(total) + '">' + bigHtml(reais(total)) + '</div><p style="font-size:14px;color:#ffe3e7">' + sel.length + (sel.length === 1 ? ' serviço' : ' serviços') + ' no orçamento</p></div>' +
    '<div class="acch-card acch-gold"><p class="acch-k">Detalhe</p>' + lin + '</div>';
  if (apartir) h += '<div class="acch-alert" data-id="x-aviso">' + "Valor 'a partir de': orce conforme complexidade, prazo e volume." + '</div>';
  if (urg) h += '<div class="acch-alert">Urgência: + 50% para ' + esc(t.urgencia_quando) + '.</div>';
  h += '<p class="acch-small">Política: todo adicional é aprovado pelo cliente antes da execução, e registrado antes de executar. Órgão público, diligência, intimação, fiscalização ou alta complexidade: orce antes.</p>';
  box.innerHTML = h;
}

/* ---- aba urgência ---- */
var COR_NIVEL = {normal: '#4fb37c', '4dias': '#c9a36a', '3dias': '#e08a3c', '2dias': '#e4213f', ultimo: '#c4102c'};
var ROTULO_NIVEL = {normal: 'Normal', '4dias': '4 dias', '3dias': '3 dias', '2dias': '2 dias', ultimo: 'Último dia'};
var nivelDestaque = null;
function renderUrgencia(){
  var box = O('resultado-urgencia'), base = parseNum(F('u-base').value);
  if (base === null || isNaN(base) || base <= 0){
    box.innerHTML = '<div class="acch-alert acch-bad">Informe uma base maior que zero.</div>'; window.ACCH.ultimoUrgencia = null; return;
  }
  var r = cmdUrgencia(base);
  window.ACCH.ultimoUrgencia = r;
  var h = '';
  if (r.aviso) h += '<div class="acch-alert" data-id="u-aviso">' + esc(r.aviso) + '</div>';
  h += '<div class="acch-regua">' + r.tabela.map(function(n){
    return '<div class="acch-nivel' + (nivelDestaque === n.nivel ? ' acch-hl' : '') + '" style="--nc:' + COR_NIVEL[n.nivel] + '" data-nivel="' + n.nivel + '"><div><p class="acch-k">' + ROTULO_NIVEL[n.nivel] + '</p><div class="acch-ac">' + (n.acrescimo_pct ? '+' + n.acrescimo_pct + '%' : '0%') + '</div></div>' +
      '<div class="acch-nv" data-id="u-' + n.nivel + '" data-v="' + n.honorario + '">' + money(n.honorario) + '</div><p class="acch-nq">' + esc(n.quando) + '</p></div>';
  }).join('') + '</div>';
  h += '<div class="acch-card"><p class="acch-small">' + esc(r.regra) + ' Honorário = base x (1 + acréscimo). A régua precisa estar na política de atendimento enviada ao cliente antes da temporada. Não some com a urgência de 50% da tabela de serviços extras. No último dia do prazo não há garantia de entrega.</p></div>';
  box.innerHTML = h;
}

/* ---- aba 6x1 ---- */
function render6x1(){
  var box = O('resultado-6x1'), fu = parseNum(F('p-func').value), cv = parseNum(F('p-conv').value), im = F('p-impl').checked;
  if (fu === null || isNaN(fu)){
    box.innerHTML = '<div class="acch-card acch-empty acch-redtop"><p class="acch-k">Seu resultado aparece aqui</p><h2 class="acch-t" style="margin-top:6px">Informe os <i>funcionários</i></h2><p class="acch-small" style="margin-top:8px">Régua: R$ ' + TAB.projeto_6x1.piso + ' até ' + TAB.projeto_6x1.funcionarios_no_piso + ' funcionários, mais R$ ' + TAB.projeto_6x1.por_funcionario_adicional + ' a partir do 6º.</p></div>'; return;
  }
  if (cv === null || isNaN(cv)) cv = 1;
  var r;
  try { r = cmdProjeto6x1(Math.floor(fu), Math.floor(cv), im); }
  catch (e){ if (!(e instanceof ErroEntrada)) throw e; box.innerHTML = '<div class="acch-alert acch-bad" data-id="p-erro">' + esc(e.message.charAt(0).toUpperCase() + e.message.slice(1)) + '.</div>'; window.ACCH.ultimo6x1 = null; return; }
  window.ACCH.ultimo6x1 = r;
  var T = TAB.projeto_6x1, n = r._n;
  var h = '<div class="acch-hero"><p class="acch-k">Valor sugerido do projeto</p><div class="acch-big" data-id="p-valor" data-v="' + r.valor_sugerido + '">' + bigHtml(r.valor_sugerido) + '</div><p style="font-size:14px;color:#ffe3e7">pago uma vez, fora do honorário mensal</p></div>' +
    '<div class="acch-card acch-gold"><p class="acch-k">A conta</p>' +
    '<div class="acch-line"><b>Régua (' + moneyInt(T.piso) + ' até ' + T.funcionarios_no_piso + ' funcionários' + (r.funcionarios > T.funcionarios_no_piso ? ' + ' + (r.funcionarios - T.funcionarios_no_piso) + ' x ' + moneyInt(T.por_funcionario_adicional) : '') + ')</b><span data-id="p-regua" data-v="' + r.regua + '">' + moneyInt(r.regua) + '</span></div>' +
    (r.convencoes > 1 ? '<div class="acch-line"><b>Mais de uma convenção coletiva (+20%)</b><span>' + moneyInt(n.extraConv) + '</span></div>' : '') +
    (r.implantacao ? '<div class="acch-line"><b>Implantação (folha, ponto e eSocial)</b><span>' + moneyInt(n.impl) + '</span></div>' : '') +
    '<div class="acch-line"><b>Valor sugerido</b><span>' + moneyInt(r.valor_sugerido) + '</span></div></div>' +
    '<div class="acch-stats"><div class="acch-stat acch-g"><p class="acch-k">Acompanhamento mensal</p><div class="acch-v" data-id="p-acomp" data-v="' + r.acompanhamento_mensal_a_partir_de + '"><small>a partir de </small>' + moneyInt(r.acompanhamento_mensal_a_partir_de) + '</div></div>' +
    '<div class="acch-stat acch-g"><p class="acch-k">Tipo</p><div class="acch-v" style="font-size:18px;font-family:inherit">Projeto único</div></div></div>' +
    '<div class="acch-alert">' + esc(r.aviso) + '</div>';
  box.innerHTML = h;
}

/* ---- aplicar entrada / exemplo ---- */
function limparCusto(){
  var eq = $('[data-list="equipe"]'), dp = $('[data-list="despesas"]');
  eq.innerHTML = ''; dp.innerHTML = '';
  eq.appendChild(novaPessoa({nome: 'Sócia'})); dp.appendChild(novaDespesa());
  setF('imposto', ''); setF('inadimplencia', '3'); setF('comissoes', '0'); setF('reserva', '0'); setF('tempo', '75'); setF('margem', ''); setF('atual', '');
  setF('regime', 'simples'); setF('atividade', 'servicos'); setF('complexidade', 'normal');
  F('dep-fiscal').checked = F('dep-contabil').checked = F('dep-dp').checked = true; F('prolabore').checked = true;
  ['notas_emitidas', 'notas_recebidas', 'contas', 'funcionarios'].forEach(function(k){ setF(k, ''); });
  $$('[data-ad]').forEach(function(e){ e.checked = false; });
  setF('piso', numStr(Number(PLAN.piso.simples)));
}
function aplicarEntrada(e){
  var c = e.custos || {}, perc = c.percentuais || {};
  var eq = $('[data-list="equipe"]'), dp = $('[data-list="despesas"]');
  eq.innerHTML = ''; dp.innerHTML = '';
  (c.equipe || []).forEach(function(p){
    var enc = taxa(getDef(p, 'encargos', 0), 'encargos') * 100;
    eq.appendChild(novaPessoa({nome: p.nome || '', salario: numStr(Number(getDef(p, 'salario', 0))), encargos: numStr(enc), beneficios: numStr(Number(getDef(p, 'beneficios', 0))),
      horas: p.horas_mes === undefined ? '' : numStr(Number(p.horas_mes)), producao: getDef(p, 'producao', true) ? true : false}));
  });
  if (!eq.children.length) eq.appendChild(novaPessoa());
  var fx = c.despesas_fixas;
  if (fx && typeof fx === 'object') Object.keys(fx).forEach(function(k){ dp.appendChild(novaDespesa({nome: k, valor: numStr(Number(fx[k]))})); });
  else if (fx !== undefined && fx !== null && fx !== '') dp.appendChild(novaDespesa({nome: 'Despesas fixas', valor: numStr(Number(fx))}));
  if (!dp.children.length) dp.appendChild(novaDespesa());
  setF('imposto', perc.imposto === undefined ? '' : numStr(taxa(perc.imposto, 'imposto') * 100));
  setF('inadimplencia', numStr(taxa(getDef(perc, 'inadimplencia', 0.03), 'inadimplencia') * 100));
  setF('comissoes', numStr(taxa(getDef(perc, 'comissoes', 0), 'comissoes') * 100));
  setF('reserva', numStr(taxa(getDef(perc, 'reserva', 0), 'reserva') * 100));
  setF('tempo', numStr(taxa(getDef(c, 'tempo_produtivo', 0.75), 'tempo_produtivo') * 100));
  setF('margem', e.margem === undefined ? '' : numStr(taxa(e.margem, 'margem') * 100));
  var cli = e.cliente || (e.clientes && e.clientes[0]) || {};
  var reg = norm(getDef(cli, 'regime', 'simples'), 'regime', PLAN.regimes);
  setF('regime', reg); setF('atividade', norm(getDef(cli, 'atividade', 'servicos'), 'atividade', Object.keys(PLAN.fator_atividade)));
  setF('complexidade', norm(getDef(cli, 'complexidade', 'normal'), 'complexidade', Object.keys(PLAN.fator_complexidade)));
  F('dep-fiscal').checked = !!getDef(cli, 'fiscal', true); F('dep-contabil').checked = !!getDef(cli, 'contabil', true); F('dep-dp').checked = !!getDef(cli, 'dp', true);
  F('prolabore').checked = !!getDef(cli, 'prolabore', true);
  setF('notas_emitidas', cli.notas_emitidas === undefined ? '' : numStr(Number(cli.notas_emitidas)));
  setF('notas_recebidas', cli.notas_recebidas === undefined ? '' : numStr(Number(cli.notas_recebidas)));
  setF('contas', cli.contas === undefined ? '' : numStr(Number(cli.contas)));
  setF('funcionarios', cli.funcionarios === undefined ? '' : numStr(Number(cli.funcionarios)));
  var ads = cli.adicionais || [];
  $$('[data-ad]').forEach(function(x){ x.checked = ads.indexOf(x.getAttribute('data-ad')) >= 0; });
  var pisoCustom = e.parametros && e.parametros.piso && e.parametros.piso[reg];
  setF('piso', numStr(Number(pisoCustom !== undefined ? pisoCustom : PLAN.piso[reg])));
  setF('atual', cli.honorario_atual === undefined ? '' : numStr(Number(cli.honorario_atual)));
}

/* ---- links ---- */
function b64urlEnc(str){
  var bytes = new TextEncoder().encode(str), bin = '';
  for (var i = 0; i < bytes.length; i++) bin += String.fromCharCode(bytes[i]);
  return btoa(bin).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}
function decodeD(s){
  s = String(s).trim();
  if (s[0] === '{') return JSON.parse(s);
  if (/^%7B/i.test(s)) return JSON.parse(decodeURIComponent(s));
  s = s.replace(/ /g, '+').replace(/-/g, '+').replace(/_/g, '/');
  while (s.length % 4) s += '=';
  var bin = atob(s), bytes = new Uint8Array(bin.length);
  for (var i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
  return JSON.parse(new TextDecoder().decode(bytes));
}
function paramsAtuais(){
  var p = [['aba', abaAtual]];
  if (abaAtual === 'custo'){
    var L = lerCusto(), e = JSON.parse(JSON.stringify(L.entrada));
    delete e.cliente.cliente;
    p.push(['d', b64urlEnc(JSON.stringify(e))]);
  } else if (abaAtual === 'tabela'){
    var f = parseNum(F('t-fat').value);
    if (f !== null && !isNaN(f)) p.push(['faturamento', String(f)]);
    var fu = parseNum(F('t-func').value); if (fu !== null && !isNaN(fu)) p.push(['funcionarios', String(Math.floor(fu))]);
    if (F('t-reg').value !== 'simples') p.push(['regime', F('t-reg').value]);
  } else if (abaAtual === 'extras'){
    var s = lerExtras();
    if (s.length){
      p.push(['servico', s.map(function(x){ return x.chave; }).join(',')]);
      p.push(['quantidade', s.map(function(x){ return x.qtd; }).join(',')]);
      if (s.some(function(x){ return x.urg; })) p.push(['urgente', s.map(function(x){ return x.urg ? 1 : 0; }).join(',')]);
    }
  } else if (abaAtual === 'urgencia'){
    var b = parseNum(F('u-base').value); if (b !== null && !isNaN(b)) p.push(['base', String(b)]);
  } else {
    var pf = parseNum(F('p-func').value); if (pf !== null && !isNaN(pf)) p.push(['funcionarios', String(Math.floor(pf))]);
    var pc = parseNum(F('p-conv').value); if (pc !== null && !isNaN(pc)) p.push(['convencoes', String(Math.floor(pc))]);
    if (F('p-impl').checked) p.push(['implantacao', '1']);
  }
  return p;
}
function gerarLink(){
  var base = location.href.split('#')[0].split('?')[0];
  return base + '?' + paramsAtuais().map(function(kv){ return kv[0] + '=' + encodeURIComponent(kv[1]).replace(/%2C/g, ','); }).join('&');
}
function toast(msg){
  var t = O('toast'); t.textContent = msg; t.classList.add('acch-show');
  clearTimeout(toast._t); toast._t = setTimeout(function(){ t.classList.remove('acch-show'); }, 2600);
}
function copiarLink(){
  var link = gerarLink(), box = O('linkbox');
  box.hidden = false; box.textContent = link;
  window.ACCH.ultimoLink = link;
  function ok(){ toast('Link copiado'); }
  function fallback(){
    try {
      var ta = document.createElement('textarea'); ta.value = link; ta.setAttribute('readonly', ''); ta.style.cssText = 'position:fixed;left:-9999px;top:0';
      document.body.appendChild(ta); ta.select(); var done = document.execCommand('copy'); document.body.removeChild(ta);
      toast(done ? 'Link copiado' : 'Copie o link que apareceu abaixo');
    } catch (e){ toast('Copie o link que apareceu abaixo'); }
  }
  if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(link).then(ok, fallback); else fallback();
}

/* ---- abas ---- */
function renderAba(a){
  if (a === 'custo') renderCusto(); else if (a === 'tabela') renderTabela(); else if (a === 'extras') renderExtras();
  else if (a === 'urgencia') renderUrgencia(); else render6x1();
}
function irParaAba(a, semFoco){
  if (ABAS.indexOf(a) < 0) a = 'custo';
  abaAtual = a;
  $$('[data-tab]').forEach(function(b){ b.setAttribute('aria-selected', b.getAttribute('data-tab') === a ? 'true' : 'false'); });
  $$('[data-panel]').forEach(function(p){ p.classList.toggle('acch-on', p.getAttribute('data-panel') === a); });
  renderAba(a);
  var fontes = {custo: 'Fonte do cálculo: ' + PLAN.fonte + ' (' + PLAN.vigencia + ', verificado em ' + dataBR(PLAN.verificado_em) + '). Os tempos, pisos e fatores são valores de exemplo da planilha.',
    tabela: 'Fonte: ' + TAB.tabela_simples.fonte + '. Verificado em ' + dataBR(TAB.verificado_em) + '.',
    extras: 'Fonte: ' + TAB.servicos_extras.fonte + '. Verificado em ' + dataBR(TAB.verificado_em) + '.',
    urgencia: 'Fonte: ' + TAB.urgencia_irpf.fonte + '. Verificado em ' + dataBR(TAB.verificado_em) + '.',
    '6x1': 'Fonte: ' + TAB.projeto_6x1.fonte + '. Verificado em ' + dataBR(TAB.verificado_em) + '.'};
  O('fontes').textContent = fontes[a];
}
function dataBR(s){ var p = String(s).split('-'); return p.length === 3 ? p[2] + '/' + p[1] + '/' + p[0] : s; }

/* ---- parâmetros da URL (query e hash) ---- */
function lerParametros(){
  var P = new URLSearchParams(location.search), H = new URLSearchParams((location.hash || '').replace(/^#\??/, ''));
  H.forEach(function(v, k){ P.set(k, v); });
  var m = {}; P.forEach(function(v, k){ m[k.toLowerCase()] = v; });
  if (!m.aba){ Object.keys(m).forEach(function(k){ if (m[k] === '' && ALIAS[k]) m.aba = k; }); }
  return m;
}
function aplicarParametros(){
  var m = lerParametros(), aba = ALIAS[String(m.aba || '').toLowerCase()] || null;
  if (!aba){ if (m.d) aba = 'custo'; else if (m.faturamento !== undefined) aba = 'tabela'; else if (m.servico !== undefined) aba = 'extras'; else if (m.base !== undefined) aba = 'urgencia'; else if (m.convencoes !== undefined || m.implantacao !== undefined) aba = '6x1'; else aba = 'custo'; }
  var num = function(k){ return m[k] === undefined ? null : parseNum(m[k], true); };
  if (aba === 'custo' && m.d){
    try { aplicarEntrada(decodeD(m.d)); }
    catch (err){ toast('Não consegui ler os dados deste link'); window.ACCH.erroLink = String(err && err.message || err); }
  } else if (aba === 'tabela'){
    if (m.faturamento !== undefined) setF('t-fat', numStr(num('faturamento')));
    if (m.funcionarios !== undefined) setF('t-func', String(num('funcionarios')));
    if (m.regime) setF('t-reg', String(m.regime).toLowerCase());
  } else if (aba === 'extras'){
    var chaves = String(m.servico || '').split(',').filter(Boolean), qs = String(m.quantidade || '').split(','), us = String(m.urgente || '').split(',');
    chaves.forEach(function(ch, i){
      var row = R.querySelector('[data-xi="' + ch + '"]'); if (!row) return;
      row.querySelector('[data-xk="sel"]').checked = true;
      var q = parseNum(qs.length === 1 && chaves.length > 1 ? qs[0] : qs[i], true); row.querySelector('[data-xk="qtd"]').value = (q && q >= 1) ? Math.floor(q) : 1;
      var u = us.length === 1 ? us[0] : us[i];
      row.querySelector('[data-xk="urg"]').checked = /^(1|true|sim|s|yes)$/i.test(String(u || '').trim());
    });
  } else if (aba === 'urgencia'){
    if (m.base !== undefined) setF('u-base', numStr(num('base')));
    nivelDestaque = m.nivel ? String(m.nivel) : null;
  } else if (aba === '6x1'){
    if (m.funcionarios !== undefined) setF('p-func', String(num('funcionarios')));
    if (m.convencoes !== undefined) setF('p-conv', String(num('convencoes')));
    F('p-impl').checked = /^(1|true|sim|s|yes)$/i.test(String(m.implantacao || '').trim());
  }
  irParaAba(aba);
}

/* ---- eventos ---- */
function montarAdicionais(){
  var c = $('[data-list="adicionais"]'), h = '';
  Object.keys(PLAN.adicionais_horas).forEach(function(k){
    h += '<label class="acch-chk"><input type="checkbox" data-ad="' + k + '"> ' + (LABEL_ADIC[k] || k) + ' <span class="acch-small">(' + String(PLAN.adicionais_horas[k]).replace('.', ',') + ' h)</span></label>';
  });
  c.innerHTML = h;
}
R.addEventListener('input', function(e){
  var panel = e.target.closest('[data-panel]'); if (!panel) return;
  var a = panel.getAttribute('data-panel');
  if (a === 'custo' && e.target.getAttribute('data-f') === 'regime') return;
  renderAba(a);
});
R.addEventListener('change', function(e){
  var panel = e.target.closest('[data-panel]'); if (!panel) return;
  var a = panel.getAttribute('data-panel');
  if (a === 'custo' && e.target.getAttribute('data-f') === 'regime') setF('piso', numStr(Number(PLAN.piso[e.target.value])));
  renderAba(a);
});
R.addEventListener('click', function(e){
  var t = e.target.closest('[data-tab],[data-act],[data-goto],[data-ex]'); if (!t) return;
  if (t.hasAttribute('data-tab')){ irParaAba(t.getAttribute('data-tab')); return; }
  if (t.hasAttribute('data-goto')){ irParaAba(t.getAttribute('data-goto')); R.scrollIntoView({behavior: 'smooth', block: 'start'}); return; }
  if (t.hasAttribute('data-ex')){ var p = t.getAttribute('data-ex').split('|'); setF('t-fat', p[0]); setF('t-func', p[1]); renderTabela(); return; }
  var act = t.getAttribute('data-act');
  if (act === 'add-pessoa'){ var n = novaPessoa(); $('[data-list="equipe"]').appendChild(n); n.querySelector('input').focus(); }
  else if (act === 'rm-pessoa'){ t.closest('[data-row]').remove(); renderCusto(); }
  else if (act === 'add-despesa'){ var d = novaDespesa(); $('[data-list="despesas"]').appendChild(d); d.querySelector('input').focus(); }
  else if (act === 'rm-desp'){ t.closest('[data-row]').remove(); renderCusto(); }
  else if (act === 'exemplo'){ aplicarEntrada(MANUAL); renderCusto(); var r = O('resultado-custo'); if (window.innerWidth < 1024) r.scrollIntoView({behavior: 'smooth', block: 'start'}); }
  else if (act === 'limpar'){ limparCusto(); renderCusto(); }
  else if (act === 'ver-resultado'){ O('resultado-custo').scrollIntoView({behavior: 'smooth', block: 'start'}); }
  else if (act === 'copiar-link'){ copiarLink(); }
});

/* ---- início ---- */
montarAdicionais(); montarExtras(); limparCusto();
window.ACCH = {proposta: proposta, tabela: cmdTabela, urgencia: cmdUrgencia, extras: cmdExtras, projeto6x1: cmdProjeto6x1,
  situacao: situacao, ErroEntrada: ErroEntrada, gerarLink: gerarLink, decodeD: decodeD, b64urlEnc: b64urlEnc, ultimo: null, versao: '1.0'};
aplicarParametros();
window.addEventListener('hashchange', aplicarParametros);
window.ACCH.pronto = true;
})();
