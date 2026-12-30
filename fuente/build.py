#!/usr/bin/env python3
"""Ceremonia de Traspaso de Mando de Rectoría UCSH · Período 2027–2030.
Toma la base de gráficos (build_base.py: paleta institucional, barra inferior, lower third, mosca, mensaje,
repetición) y define las pantallas propias del traspaso: Inicio, Momento, Programa, Traspaso, Pausa y Final."""
exec(open('build_base.py').read())

for k in ['RECT_Carrera', 'RECT_Nomina']:
    P.pop(k, None)

# lista del programa: cada fila es un momento {t: momento, o: persona, c: cargo}
LIVE_EXTRA = r'''
function rowsOf(d){var a=d.ag||{};return{L:a.items||[],c:a.cur||0}}
'''

# =========================================================== INICIO
P['RECT_Inicio'] = page('Traspaso de Mando UCSH · Inicio', r'''
.c{position:absolute;left:0;right:0;top:318px;text-align:center;display:flex;flex-direction:column;align-items:center}
.c .kick{animation:up .9s .1s ease both}
.k2{font-family:"Cormorant Garamond";font-weight:700;font-size:168px;line-height:.95;letter-spacing:1px;margin-top:10px;white-space:nowrap;animation:rise 1.2s .25s cubic-bezier(.16,1,.3,1) both}
.c .rule{margin-top:28px}
.per{display:flex;align-items:center;gap:22px;margin-top:24px;animation:up .9s .5s ease both}
.per span{font-size:30px;font-weight:500;letter-spacing:8px;text-transform:uppercase;color:var(--wh);margin-right:-8px}
.per b{font-size:34px;font-weight:700;color:var(--au);letter-spacing:3px}
.cdw{margin-top:40px;display:inline-flex;align-items:center;gap:24px;border:1px solid rgba(245,166,35,.55);border-radius:999px;padding:10px 12px 10px 36px;background:rgba(0,38,74,.55);animation:up .9s .65s ease both}
.cdw small{font-size:24px;font-weight:500;letter-spacing:4px;text-transform:uppercase;color:var(--mu)}
.cdw b{font-size:54px;font-weight:700;line-height:1;font-variant-numeric:tabular-nums;background:var(--au);color:var(--dk2);border-radius:999px;padding:8px 32px 10px}
.cdw b.soon{font-size:36px;padding:14px 32px}
''', '<div class="stage">' + BG + LG
 + '<div class="c"><div class="kick" data-ev="kicker_ini">Ceremonia de</div><div class="k2" data-fit="w" data-max="168" data-min="110">Traspaso de Mando</div>' + RULE
 + '<div class="per"><span data-ev="cargo_ev">Rectoría</span><b data-ev="periodo">Período 2027–2030</b></div>'
 + '<div class="cdw"><small id="cdl">Comenzamos en</small><b id="cd">Pronto</b></div></div>'
 + BAR + '</div>', r'''
var TGT=null;
window.onLive=function(d){if(d.ini){TGT=d.ini.target||null;if(d.ini.label)document.getElementById('cdl').textContent=d.ini.label}tick()};
function tick(){var b=document.getElementById('cd');var hora=(D.ev&&D.ev.hora)||'';
 if(!TGT){b.textContent=hora||'Pronto';b.classList.toggle('soon',!hora);return}
 var r=Math.max(0,Math.round((TGT-Date.now())/1000));b.classList.remove('soon');
 b.textContent=r>=3600?Math.floor(r/3600)+':'+String(Math.floor(r%3600/60)).padStart(2,'0')+':'+String(r%60).padStart(2,'0'):String(Math.floor(r/60)).padStart(2,'0')+':'+String(r%60).padStart(2,'0');
 if(r<=0){b.textContent='Comenzamos';b.classList.add('soon')}}
setInterval(tick,250);tick();''')

# =========================================================== MOMENTO (el momento del programa que comienza)
P['RECT_Momento'] = page('Traspaso de Mando UCSH · Momento', r'''
.c{position:absolute;left:0;right:0;top:350px;text-align:center;display:flex;flex-direction:column;align-items:center}
.n{font-size:26px;font-weight:500;letter-spacing:5px;color:var(--mu);text-transform:uppercase;animation:up .8s ease both}
.n b{color:var(--au);font-weight:700}
.s{font-family:"Cormorant Garamond";font-weight:700;font-size:128px;line-height:1.02;max-width:1640px;height:280px;display:flex;align-items:center;justify-content:center;text-wrap:balance;margin-top:8px;animation:rise 1.1s .2s cubic-bezier(.16,1,.3,1) both}
.c .rule{margin-top:6px}
.z{margin-top:26px;animation:up .8s .5s ease both}
.z b{display:block;font-size:44px;font-weight:500}
.z span{display:block;font-size:28px;color:var(--au2);margin-top:6px;letter-spacing:1px}
''', '<div class="stage">' + BG + LG
 + '<div class="c"><div class="n" id="sn">Programa · Momento <b>1</b> de 10</div><div class="s" id="ss" data-fit="h" data-max="128" data-min="64">Momento del programa</div>' + RULE
 + '<div class="z" id="sz"><b id="zo">Nombre Apellido</b><span id="zc">Cargo</span></div></div>'
 + BAR + '</div>', LIVE_EXTRA + r'''
var K='';
window.onLive=function(d){var r=rowsOf(d),it=r.L[r.c]||{},k=JSON.stringify([it,r.c,r.L.length]);if(k===K)return;K=k;
 document.getElementById('ss').textContent=it.t||'Momento del programa';
 document.getElementById('sn').innerHTML=r.L.length?'Programa · Momento <b>'+(r.c+1)+'</b> de '+r.L.length:'Programa';
 document.getElementById('zo').textContent=it.o||'';document.getElementById('zc').textContent=it.c||'';
 document.getElementById('sz').classList.toggle('hide',!(it.o||it.c));
 document.querySelectorAll('.n,.s,.rule,.z').forEach(function(e){e.style.animation='none';void e.offsetWidth;e.style.animation=''})};''')

# =========================================================== PROGRAMA (orden de la ceremonia)
P['RECT_Programa'] = page('Traspaso de Mando UCSH · Programa', r'''
.logo{left:auto;right:96px;top:84px;width:190px;transform:none}
.hd{position:absolute;left:110px;top:92px;right:360px}
.hd .kick{margin-right:0}
.hd b{display:block;font-family:"Cormorant Garamond";font-weight:700;font-size:62px;line-height:1.05;margin-top:10px;white-space:nowrap;overflow:hidden}
.gr{position:absolute;left:110px;right:110px;top:292px;height:620px;display:grid;grid-auto-flow:column;grid-template-rows:repeat(var(--rows,10),minmax(0,1fr));grid-template-columns:repeat(var(--cols,1),minmax(0,1fr));column-gap:56px}
.it{display:flex;align-items:center;gap:22px;font-size:var(--fs,32px);border-bottom:1px solid rgba(255,255,255,.12);white-space:nowrap;overflow:hidden;animation:up .5s ease both;padding:0 18px;border-radius:4px}
.it i{flex:none;font-style:normal;font-weight:700;color:var(--au);width:1.7em;font-variant-numeric:tabular-nums}
.it span{flex:1;overflow:hidden;text-overflow:ellipsis}
.it small{flex:none;font-size:.66em;color:var(--mu);max-width:48%;overflow:hidden;text-overflow:ellipsis}
.it.done{color:var(--mu)}.it.done i{color:var(--mu)}
.it.cur{background:var(--au);color:var(--dk2);font-weight:700;border-bottom-color:transparent}
.it.cur i,.it.cur small{color:var(--dk2)}
''', '<div class="stage">' + BG + LG
 + '<div class="hd"><div class="kick">Programa</div><b data-ev="nombre_corto" data-fit="w" data-max="62" data-min="40">Traspaso de Mando · Rectoría 2027–2030</b></div><div class="gr" id="gr"></div>' + BAR + '</div>', LIVE_EXTRA + r'''
window.onLive=function(d){var r=rowsOf(d),L=r.L,c=r.c,n=L.length;
 var cols=n<=12?1:2,rows=Math.max(8,Math.ceil(n/cols)),fs=Math.max(20,Math.min(36,Math.floor(620/rows*.52)));
 var gr=document.getElementById('gr');gr.style.setProperty('--cols',cols);gr.style.setProperty('--rows',rows);gr.style.setProperty('--fs',fs+'px');
 var h=L.map(function(it,i){var who=[it.o,it.c].filter(Boolean).join(' · ');return '<div class="it'+(i===c?' cur':i<c?' done':'')+'" style="animation-delay:'+(Math.min(i,30)*.03)+'s"><i>'+String(i+1).padStart(2,'0')+'</i><span>'+esc(it.t||'')+'</span>'+(who?'<small>'+esc(who)+'</small>':'')+'</div>'}).join('');
 if(gr.dataset.k!==h){var fresh=!gr.dataset.k;gr.dataset.k=h;gr.innerHTML=h;if(!fresh)gr.querySelectorAll('.it').forEach(function(e){e.style.animation='none'})}};''')

# =========================================================== TRASPASO (rector saliente → rector entrante)
P['RECT_Traspaso'] = page('Traspaso de Mando UCSH · Traspaso', r'''
.c{position:absolute;left:0;right:0;top:300px;text-align:center;display:flex;flex-direction:column;align-items:center}
.c .kick{animation:up .9s ease both}
.ttl{font-family:"Cormorant Garamond";font-weight:700;font-size:92px;line-height:1;margin-top:10px;animation:rise 1.1s .1s cubic-bezier(.16,1,.3,1) both}
.duo{position:absolute;left:150px;right:150px;top:540px;display:grid;grid-template-columns:1fr 200px 1fr;align-items:center}
.p{display:flex;flex-direction:column;align-items:center;text-align:center;min-width:0}
.p small{font-size:24px;font-weight:700;letter-spacing:5px;text-transform:uppercase;color:var(--au);margin-right:-5px}
.p b{font-family:"Cormorant Garamond";font-weight:700;font-size:68px;line-height:1.04;margin-top:12px;max-width:100%;white-space:nowrap;overflow:hidden}
.p span{font-size:28px;color:var(--mu);margin-top:10px;letter-spacing:2px}
.p.out{animation:left 1s .45s cubic-bezier(.16,1,.3,1) both}
.p.in{animation:rin 1s .75s cubic-bezier(.16,1,.3,1) both}
.p.in b{color:var(--wh)}
.p.in span{color:var(--au2)}
@keyframes rin{from{opacity:0;transform:translateX(60px)}to{opacity:1;transform:none}}
.mid{display:flex;align-items:center;justify-content:center;position:relative;height:170px}
.mid::before{content:"";position:absolute;left:10px;right:10px;top:50%;height:1.5px;background:linear-gradient(90deg,transparent,var(--au),transparent);transform-origin:left;animation:grow 1s .6s cubic-bezier(.16,1,.3,1) both}
.seal{position:relative;width:118px;height:118px;border-radius:50%;border:1.5px solid var(--au);background:var(--dk2);display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 9px rgba(0,38,74,.9),0 0 0 10px rgba(245,166,35,.35),0 0 50px rgba(245,166,35,.25);animation:seal 1.1s .55s cubic-bezier(.16,1,.3,1) both}
.seal svg{width:58px;height:58px;stroke:var(--au);fill:none;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
@keyframes seal{from{opacity:0;transform:scale(.4) rotate(-90deg)}to{opacity:1;transform:none}}
.foot{position:absolute;left:0;right:0;top:806px;text-align:center;font-size:30px;color:var(--wh);animation:up .9s 1.1s ease both}
.foot b{color:var(--au);font-weight:500}
''', '<div class="stage">' + BG + LG
 + '<div class="c"><div class="kick" id="tk">Traspaso de Mando</div><div class="ttl" id="tt">Rectoría UCSH</div></div>'
 + '<div class="duo"><div class="p out"><small id="sl">Rector saliente</small><b id="sn" data-fit="w" data-max="68" data-min="40">Nombre Apellido</b><span id="sp">Período anterior</span></div>'
 + '<div class="mid"><div class="seal"><svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg></div></div>'
 + '<div class="p in"><small id="el">Rector entrante</small><b id="en" data-fit="w" data-max="68" data-min="40">Nombre Apellido</b><span id="ep">Período 2027–2030</span></div></div>'
 + '<div class="foot" id="ft">Universidad Católica <b>Silva Henríquez</b></div>'
 + BAR + '</div>', r'''
var K='';
window.onLive=function(d){var t=d.tr||{},k=JSON.stringify(t);if(k===K)return;K=k;
 var set=function(id,v,dv){document.getElementById(id).textContent=v||dv};
 set('tk',t.kicker,'Traspaso de Mando');set('tt',t.titulo,'Rectoría UCSH');
 set('sl',t.s_lbl,'Rector saliente');set('sn',t.s_nom,'Nombre Apellido');set('sp',t.s_per,'');
 set('el',t.e_lbl,'Rector entrante');set('en',t.e_nom,'Nombre Apellido');set('ep',t.e_per,'Período 2027–2030');
 document.querySelectorAll('.c>*,.p,.seal,.mid,.foot').forEach(function(e){e.style.animation='none';void e.offsetWidth;e.style.animation=''});fitAll()};''')

# =========================================================== PAUSA / FINAL: textos del traspaso
P['RECT_Final'] = P['RECT_Final'].replace('<div class="kick">Felicitaciones, titulados</div>', '<div class="kick" data-ev="periodo">Período 2027–2030</div>') \
                                 .replace('<div class="s" id="fs" data-ev="nombre">Ceremonia de Titulación 2026</div>', '<div class="s" id="fs" data-ev="nombre">Ceremonia de Traspaso de Mando · Rectoría UCSH</div>')
assert 'Titulación' not in P['RECT_Final'] and 'titulado' not in P['RECT_Final']

# =========================================================== OVERLAYS: textos por defecto
P['RECT_Overlay_LowerThird'] = P['RECT_Overlay_LowerThird'].replace('<div class="ds" id="ds">Distinción</div>', '<div class="ds" id="ds">Momento</div>') \
    .replace('<div class="cg" id="cg">Carrera</div>', '<div class="cg" id="cg">Cargo</div>') \
    .replace("cargo:'Pedagogía en Historia y Geografía',empresa:'Distinción máxima'", "cargo:'Rector entrante · Período 2027–2030',empresa:'Discurso'")
P['RECT_Overlay_Mosca'] = P['RECT_Overlay_Mosca'].replace('#TitulaciónUCSH', '#RectoríaUCSH')
P['RECT_Overlay_Tema'] = P['RECT_Overlay_Tema'].replace("Traspaso de Mando UCSH · Carrera en pantalla", "Traspaso de Mando UCSH · Momento en pantalla") \
    .replace('<div class="k" id="tk">Carrera</div><div class="t" id="tt">Nombre de la carrera</div>', '<div class="k" id="tk">Ahora</div><div class="t" id="tt">Momento del programa</div>') \
    .replace("t.kicker||'Carrera'", "t.kicker||'Ahora'")
P['RECT_Overlay_Mensaje'] = P['RECT_Overlay_Mensaje'].replace('<span id="zl">Felicitaciones</span>', '<span id="zl">UCSH</span>').replace("m.label||'Felicitaciones'", "m.label||'UCSH'")
P['RECT_Pausa'] = P['RECT_Pausa']

import re
for k, v in P.items():
    bad = re.findall(r'.{20}(?:[Tt]itulad|[Tt]itulaci|[Cc]arrera|Distinci).{20}', re.sub(r'base64,[A-Za-z0-9+/=]+', '', v))
    assert not bad, (k, bad[:3])

exec(open('build_out.py').read())
