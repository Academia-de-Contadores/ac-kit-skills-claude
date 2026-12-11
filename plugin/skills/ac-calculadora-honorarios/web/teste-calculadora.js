// Teste da Calculadora de Honorários. Uso: node teste-calculadora.js [--prints]
// Variáveis: AC_SKILL (pasta da skill ac-calculadora-honorarios), HTML (arquivo a testar).
const {chromium}=require('playwright');
const path=require('path'), fs=require('fs'), os=require('os'), cp=require('child_process');
const AQUI=__dirname;
const HTML=process.env.HTML||path.join(AQUI,'dist','calculadora-honorarios.html');
const SKILL=process.env.AC_SKILL||require('path').resolve(__dirname,'..');
const PY=path.join(SKILL,'scripts','precificar.py');
const URL='file://'+HTML;
const manual=JSON.parse(fs.readFileSync(path.join(SKILL,'evaluations/exemplos/manual-v2.json'),'utf8'));
let falhas=0;
function ck(nome,ok,valor){ console.log((ok?'PASSOU ':'FALHOU ')+nome+' -> '+valor); if(!ok) falhas++; }
const b64=o=>Buffer.from(JSON.stringify(o)).toString('base64url');
(async()=>{
 const b=await chromium.launch();
 const erros=[];
 async function abrir(q,w=390,h=844){
  const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:1});
  p.on('console',m=>{if(m.type()==='error')erros.push(m.text())}); p.on('pageerror',e=>erros.push('PAGEERR '+e.message));
  await p.goto(URL+q); await p.waitForFunction(()=>window.ACCH&&window.ACCH.pronto); return p;
 }
 const v=(p,id)=>p.evaluate(i=>{const e=document.querySelector('[data-id="'+i+'"]');return e?e.dataset.v:null},id);
 // 1. manual por d= (base64url) e por JSON URL-encoded
 let p=await abrir('?aba=custo&d='+b64(manual));
 let r=[await v(p,'custo-hora'),await v(p,'sugerido'),await v(p,'adicionais'),await v(p,'total')];
 ck('manual base64url custo hora/sugerido/adicional/total = 55.84/1240/260/1500',r.join('/')==='55.84/1240.00/260.00/1500.00',r.join('/'));
 ck('texto "55,84" visível',(await p.textContent('#ac-calc-honorarios')).includes('55,84'),'');
 await p.close();
 p=await abrir('?aba=custo&d='+encodeURIComponent(JSON.stringify(manual)));
 r=[await v(p,'custo-hora'),await v(p,'sugerido'),await v(p,'total')];
 ck('manual JSON URL-encoded',r.join('/')==='55.84/1240.00/1500.00',r.join('/'));
 await p.close();
 // hash
 p=await abrir('#aba=custo&d='+b64(manual));
 ck('manual via hash',(await v(p,'total'))==='1500.00',await v(p,'total'));
 // botão exemplo + veredito
 await p.click('[data-act=limpar]'); await p.click('[data-act=exemplo]');
 ck('botão exemplo total 1500',(await v(p,'total'))==='1500.00',await v(p,'total'));
 await p.fill('[data-f=atual]','1000');
 let sit=await p.getAttribute('[data-out=veredito]','data-situacao');
 ck('veredito 1000 vs 1240 = Abaixo (80%), dif mês -240, ano -2880',sit==='Abaixo'&&(await v(p,'dif-mes'))==='-240.00'&&(await v(p,'dif-ano'))==='-2880.00',sit+' '+await v(p,'dif-mes')+' '+await v(p,'dif-ano'));
 await p.fill('[data-f=atual]','1100'); sit=await p.getAttribute('[data-out=veredito]','data-situacao'); ck('1100 = Atenção (88,7%)',sit==='Atenção',sit);
 await p.fill('[data-f=atual]','1240'); sit=await p.getAttribute('[data-out=veredito]','data-situacao'); ck('1240 = Adequado',sit==='Adequado',sit);
 await p.fill('[data-f=margem]','85'); let txt=await p.textContent('[data-out=erro-motor]');
 ck('margem 85% + deduções 9% recusada',/impossível/.test(txt),txt);
 // link copiado reabre igual
 await p.fill('[data-f=margem]','25');
 const link=await p.evaluate(()=>{ACCH.gerarLink();return ACCH.gerarLink()});
 const p2=await abrir(link.slice(link.indexOf('?')));
 ck('link da simulação reabre com total 1500',(await v(p2,'total'))==='1500.00',await v(p2,'total'));
 await p2.close(); await p.close();
 // 2. tabela
 for(const [f,n,esp] of [[42000,3,'691.00'],[28000,6,'732.00'],[90000,2,'844.00|944.00']]){
  p=await abrir(`?aba=tabela&faturamento=${f}&funcionarios=${n}`);
  const x=await v(p,'t-honorario'); ck(`tabela ${f}/${n} = ${esp}`,x===esp,x); await p.close();
 }
 p=await abrir('?aba=tabela&faturamento=32000&funcionarios=2'); let s=await p.getAttribute('[data-id=t-situacao]','data-situacao'); ck('tabela 32000 = entre_faixas',s==='entre_faixas',s); await p.close();
 p=await abrir('?aba=tabela&faturamento=120000&funcionarios=2'); s=await p.getAttribute('[data-id=t-situacao]','data-situacao'); ck('tabela 120000 = fora_da_tabela',s==='fora_da_tabela',s); await p.close();
 // 3. urgência
 p=await abrir('?aba=urgencia&base=250'); r=await v(p,'u-2dias'); ck('urgência 250 nível 2 dias = 437.50',r==='437.50',r); await p.close();
 p=await abrir('?aba=urgencia&base=150'); ck('urgência base<197 mostra aviso',!!(await p.$('[data-id=u-aviso]')),''); await p.close();
 // 4. 6x1
 for(const [n,esp,q] of [[12,'850.00',''],[50,'2750.00','']]){ p=await abrir(`?aba=6x1&funcionarios=${n}&convencoes=1`); r=await v(p,'p-valor'); ck(`6x1 ${n} = ${esp}`,r===esp,r); await p.close(); }
 p=await abrir('?aba=6x1&funcionarios=12&convencoes=2&implantacao=1'); r=await v(p,'p-valor'); ck('6x1 12 func, 2 convenções, implantação = 1320',r==='1320.00',r); await p.close();
 // 5. extras
 p=await abrir('?aba=extras&servico=rescisao-extra&quantidade=2&urgente=1'); r=await v(p,'x-total'); ck('extras rescisão x2 urgente = 540',r==='540.00',r); await p.close();
 p=await abrir('?aba=extras&servico=fiscalizacao&quantidade=1'); ck('extras "a partir de" mostra aviso',!!(await p.$('[data-id=x-aviso]')),''); await p.close();
 // 6. layout
 for(const [w,h] of [[390,844],[1280,900]]){
  for(const q of ['?aba=custo&d='+b64(manual),'?aba=tabela&faturamento=90000&funcionarios=2','?aba=extras&servico=rescisao-extra,relatorio-folha&quantidade=2,1&urgente=1,0','?aba=urgencia&base=250','?aba=6x1&funcionarios=12&convencoes=2&implantacao=1']){
   p=await abrir(q,w,h); const sw=await p.evaluate(()=>[document.documentElement.scrollWidth,innerWidth]);
   ck(`scrollWidth==innerWidth ${w}px ${q.slice(0,16)}`,sw[0]===sw[1],sw.join('/')); await p.close();
  }
 }
 // 7. JS x Python (aleatório)
 const rnd=(a,c)=>a+Math.random()*(c-a), pick=a=>a[Math.floor(Math.random()*a.length)];
 p=await abrir(''); let dif=0,tot=0,recusas=0,cent=0;
 const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'acch-'));
 for(let i=0;i<150;i++){
  const eq=[...Array(1+Math.floor(Math.random()*4))].map((_,k)=>({nome:'p'+k,salario:Math.round(rnd(1500,9000)),encargos:pick([0,0.3,0.32,0.35]),beneficios:Math.round(rnd(0,800)),producao:Math.random()>0.2||k===0,horas_mes:pick([80,120,160,176,220])}));
  const e={custos:{equipe:eq,despesas_fixas:{a:Math.round(rnd(500,6000))},percentuais:{imposto:pick([0.04,0.06,0.1,0.16]),comissoes:pick([0,0.02]),inadimplencia:0.03,reserva:pick([0,0.05])},tempo_produtivo:pick([0.6,0.75,0.8])},
   margem:pick([0.1,0.15,0.25,0.3,0.55,0.7]),
   cliente:{regime:pick(['simples','presumido','real']),atividade:pick(['servicos','comercio','industria','misto']),complexidade:pick(['baixa','normal','alta']),fiscal:Math.random()>0.1,contabil:Math.random()>0.1,dp:Math.random()>0.3,notas_emitidas:Math.floor(rnd(0,300)),notas_recebidas:Math.floor(rnd(0,300)),contas:Math.floor(rnd(0,4)),funcionarios:Math.floor(rnd(0,20)),prolabore:Math.random()>0.3,adicionais:['bpo_financeiro','relatorio_gerencial','reuniao_resultados','planejamento_tributario','controle_ponto'].filter(()=>Math.random()>0.6)}};
  const f=path.join(tmp,'e.json'); fs.writeFileSync(f,JSON.stringify(e));
  const py=cp.spawnSync('python3',['-I',PY,'proposta','--entrada',f],{encoding:'utf8'});
  let js,err=null; try{ js=await p.evaluate(x=>JSON.parse(JSON.stringify(ACCH.proposta(x),(k,v)=>k.startsWith('_')?undefined:v)),e);}catch(x){err=String(x.message||x)}
  tot++;
  if(py.status!==0){ recusas++; if(!err){dif++;console.log('DIF: python recusou, JS não',py.stderr.trim());} continue; }
  if(err){dif++;console.log('DIF: JS recusou',err);continue;}
  const pj=JSON.parse(py.stdout), a=pj.propostas[0], c=js.propostas[0];
  const pares=[[pj.escritorio.custo_hora,js.escritorio.custo_hora],[pj.escritorio.custo_total_mensal,js.escritorio.custo_total_mensal],[pj.escritorio.ponto_equilibrio,js.escritorio.ponto_equilibrio],[a.horas_mes,c.horas_mes],[a.custo_das_horas,c.custo_das_horas],[a.preco_calculado,c.preco_calculado],[a.piso_regime,c.piso_regime],[a.honorario_sugerido,c.honorario_sugerido],[a.valor_adicionais,c.valor_adicionais],[a.total_proposta,c.total_proposta],[a.demonstrativo.lucro,c.demonstrativo.lucro],[a.demonstrativo.margem_real_pct,c.demonstrativo.margem_real_pct],[a.demonstrativo.valor_hora_vendida,c.demonstrativo.valor_hora_vendida],[String(a.aplicou_piso),String(c.aplicou_piso)]];
  for(const [x,y] of pares){ if(x!==y){ if(Math.abs(parseFloat(x)-parseFloat(y))<=0.011) cent++; else {dif++;console.log('DIF',x,y);} } }
 }
 ck(`JS x Python proposta: ${tot} casos aleatórios (${recusas} recusados por ambos), diferenças reais`,dif===0,dif+' (centavos de arredondamento: '+cent+')');
 // tabela/urgência/extras/6x1 contra Python
 let d2=0;
 for(const [f,n,rg] of [[42000,3,'simples'],[28000,6,'simples'],[90000,2,'simples'],[32000,1,'simples'],[120000,1,'simples'],[0,0,'simples'],[30000,1,'simples'],[50000,4,'simples'],[40000,2,'real']]){
  const py=JSON.parse(cp.execFileSync('python3',['-I',PY,'tabela','--faturamento',String(f),'--funcionarios',String(n),'--regime',rg],{encoding:'utf8'}));
  const js=await p.evaluate(a=>ACCH.tabela(...a),[f,n,rg]);
  if(py.situacao!==js.situacao||py.honorario_min!==js.honorario_min||py.honorario_max!==js.honorario_max){d2++;console.log('DIF tabela',f,n,py.situacao,js.situacao);}
 }
 for(const base of [100,197,250,333.33]){
  const py=JSON.parse(cp.execFileSync('python3',['-I',PY,'urgencia','--base',String(base)],{encoding:'utf8'}));
  const js=await p.evaluate(x=>ACCH.urgencia(x),base);
  if(JSON.stringify(py.tabela.map(t=>t.honorario))!==JSON.stringify(js.tabela.map(t=>t.honorario))||!!py.aviso!==!!js.aviso){d2++;console.log('DIF urgencia',base);}
 }
 for(const [n,c,i] of [[1,1,false],[5,1,false],[6,1,true],[12,2,false],[50,3,true]]){
  const args=['-I',PY,'projeto-6x1','--funcionarios',String(n),'--convencoes',String(c)]; if(i)args.push('--implantacao');
  const py=JSON.parse(cp.execFileSync('python3',args,{encoding:'utf8'}));
  const js=await p.evaluate(a=>ACCH.projeto6x1(...a),[n,c,i]);
  if(py.valor_sugerido!==js.valor_sugerido){d2++;console.log('DIF 6x1',n,c,i,py.valor_sugerido,js.valor_sugerido);}
 }
 for(const [sv,q,u] of [['rescisao-extra',2,true],['guia-atualizacao',3,false],['fiscalizacao',1,true],['holerite-2via',1,false]]){
  const args=['-I',PY,'extras','--servico',sv,'--quantidade',String(q)]; if(u)args.push('--urgente');
  const py=JSON.parse(cp.execFileSync('python3',args,{encoding:'utf8'}));
  const js=await p.evaluate(a=>ACCH.extras(...a),[sv,q,u]);
  if(py.total!==js.total||!!py.aviso!==!!js.aviso){d2++;console.log('DIF extras',sv,py.total,js.total);}
 }
 ck('JS x Python tabela/urgência/6x1/extras',d2===0,d2+' diferenças');
 await p.close();
 // 8. prints
 if(process.argv.includes('--prints')){
  const dir=path.join(AQUI,'prints'); fs.mkdirSync(dir,{recursive:true});
  for(const w of [390,1280]){
   const pg=await abrir('?aba=custo',w,w>600?900:844);
   await pg.click('[data-act=exemplo]'); await pg.waitForTimeout(600); await pg.evaluate(()=>window.scrollTo(0,0)); await pg.waitForTimeout(300);
   await pg.screenshot({path:path.join(dir,`custo-exemplo-${w}.png`),fullPage:true});
   await pg.close();
   const pt=await abrir('?aba=tabela&faturamento=42000&funcionarios=3',w,w>600?900:844); await pt.waitForTimeout(600);
   await pt.screenshot({path:path.join(dir,`tabela-${w}.png`),fullPage:true}); await pt.close();
  }
  console.log('prints salvos em',dir);
 }
 ck('sem erro no console',erros.length===0,erros.length?erros.slice(0,3).join(' | '):'0 erros');
 await b.close();
 console.log(falhas?`\n${falhas} FALHA(S)`:'\nTUDO PASSOU'); process.exit(falhas?1:0);
})();
